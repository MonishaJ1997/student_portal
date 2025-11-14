import os

class Config:
    SECRET_KEY = 'secret123'
    SQLALCHEMY_DATABASE_URI = 'sqlite:///database.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Email Config (Gmail SMTP)
    MAIL_SERVER = 'smtp.gmail.com'
    MAIL_PORT = 587
    MAIL_USE_TLS = True
    MAIL_USERNAME = os.getenv('jkmonisha97@gmail.com')  # your Gmail address
    MAIL_PASSWORD = os.getenv('desf oevw zmnk kjhx')  # app password (not normal password)
    MAIL_DEFAULT_SENDER = "jkmonisha97@gmail.com"
    # Twilio Config
    TWILIO_SID = os.getenv('TWILIO_SID')
    
    TWILIO_AUTH_TOKEN = os.getenv('TWILIO_AUTH_TOKEN')
    TWILIO_NUMBER = os.getenv('TWILIO_NUMBER')
