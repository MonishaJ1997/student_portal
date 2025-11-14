from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_mail import Mail
from config import Config
from models import db, Student, Admin
from utils import send_email, send_sms, mail   # using the same mail object created in utils


app = Flask(__name__)
app.config.from_object(Config)

# Mail Config
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'jkmonisha97@gmail.com'
app.config['MAIL_PASSWORD'] = 'desf oevw zmnk kjhx'
app.config['MAIL_DEFAULT_SENDER'] = ('XXX Institution', 'jkmonisha97@gmail.com')

mail.init_app(app)  # DO NOT RE-DECLARE mail
db.init_app(app)

# Create tables + default admin
with app.app_context():
    db.create_all()

    if not Admin.query.filter_by(username='admin').first():
        admin = Admin(username='admin', password='admin123')
        db.session.add(admin)
        db.session.commit()
        print("Default admin created: admin / admin123")


@app.route('/')
def index():
    return render_template('index.html')


# REGISTER
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        phone = request.form['phone']
        course = request.form['course']

        if Student.query.filter_by(email=email).first():
            flash("Email already registered!", "danger")
            return redirect(url_for('register'))

        student = Student(name=name, email=email, phone=phone, course=course)
        db.session.add(student)
        db.session.commit()

        flash("Registration submitted successfully", "success")
        return redirect(url_for('index'))

    return render_template('register.html')


# CHECK STATUS
@app.route('/status', methods=['GET', 'POST'])
def status():
    student = None
    searched = False

    if request.method == 'POST':
        email = request.form['email']
        student = Student.query.filter_by(email=email).first()
        searched = True

    return render_template('status.html', student=student, searched=searched)


# LOGIN
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        admin = Admin.query.filter_by(username=username).first()

        if admin and admin.password == password:
            session['admin'] = username
            flash("Login successful!", "success")
            return redirect(url_for('admin'))
        else:
            flash("Invalid username or password", "danger")

    return render_template('login.html')


@app.route('/logout')
def logout():
    session.pop('admin', None)
    flash("Logged out!", "info")
    return redirect(url_for('login'))


# ADMIN PANEL
@app.route('/admin')
def admin():
    if 'admin' not in session:
        return redirect(url_for('login'))

    students = Student.query.all()
    return render_template('admin.html', students=students)


# APPROVE
@app.route('/approve/<int:id>')
def approve(id):
    if 'admin' not in session:
        return redirect(url_for('login'))

    student = Student.query.get_or_404(id)
    student.status = "Approved"
    db.session.commit()

    send_email(app, "Admission Approved",
               [student.email],
               f"Dear {student.name}, your admission for {student.course} has been approved.")

    send_sms(student.phone, f"Hi {student.name}, your admission for {student.course} is Approved.")

    flash("Approved successfully!", "success")
    return redirect(url_for('admin'))


# REJECT
@app.route('/reject/<int:id>')
def reject(id):
    if 'admin' not in session:
        return redirect(url_for('login'))

    student = Student.query.get_or_404(id)
    student.status = "Rejected"
    db.session.commit()

    send_email(app, "Admission Rejected",
               [student.email],
               f"Dear {student.name}, your admission request has been rejected.")

    send_sms(student.phone, f"Hi {student.name}, your admission for {student.course} is Rejected.")

    flash("Rejected!", "danger")
    return redirect(url_for('admin'))


# DELETE
@app.route('/delete/<int:id>')
def delete_student(id):
    student = Student.query.get_or_404(id)
    db.session.delete(student)
    db.session.commit()
    flash("Student deleted!", "info")
    return redirect(url_for('admin'))


if __name__ == "__main__":
    app.run(debug=True)
