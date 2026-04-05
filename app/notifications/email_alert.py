import smtplib
from email.mime.text import MIMEText
from app.config import settings

def send_email(subject: str, body: str):
    if not settings.EMAIL_USER or not settings.ALERT_EMAIL:
        return False

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = settings.EMAIL_USER
    msg["To"] = settings.ALERT_EMAIL

    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(settings.EMAIL_USER, settings.EMAIL_PASSWORD)
        server.sendmail(settings.EMAIL_USER, [settings.ALERT_EMAIL], msg.as_string())

    return True