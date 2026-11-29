from django.core.mail import send_mail
from django.conf import settings

def send_email_to_client():
    subject = "This email is from Django server"
    message = "This is a test email sent from Django server"
    from_email = settings.DEFAULT_FROM_EMAIL
    recipient_list = ["YOUR_GMAIL_ADDRESS"] # Replace with the recipient's email address

    send_mail(subject, message, from_email, recipient_list)