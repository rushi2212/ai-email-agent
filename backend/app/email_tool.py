import smtplib
import os
from email.message import EmailMessage


def send_email(to, subject, body):
    print(f"Attempting to send email to: {to}")
    print(f"Subject: {subject}")
    print(f"Body: {body[:50]}...")

    # Validate environment variables
    email_user = os.getenv("EMAIL_USER")
    email_pass = os.getenv("EMAIL_PASS")

    if not email_user or not email_pass:
        error_msg = "❌ EMAIL_USER or EMAIL_PASS not configured in .env file"
        print(error_msg)
        raise ValueError(error_msg)

    print(f"Using email: {email_user}")
    print(f"Password length: {len(email_pass)} characters")

    try:
        msg = EmailMessage()
        msg["From"] = email_user
        msg["To"] = to
        msg["Subject"] = subject
        msg.set_content(body)

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.set_debuglevel(0)  # Set to 1 for detailed SMTP debugging
            server.login(email_user, email_pass)
            server.send_message(msg)

        print(f"✓ Email sent successfully to {to}")
        return True

    except smtplib.SMTPAuthenticationError as e:
        print(f"❌ Authentication failed - Invalid Gmail App Password")
        raise Exception(
            "Gmail authentication failed. Please generate a new App Password at https://myaccount.google.com/apppasswords")

    except smtplib.SMTPException as e:
        print(f"❌ SMTP Error: {str(e)}")
        raise Exception(f"Email sending failed: {str(e)}")

    except Exception as e:
        print(f"❌ Error: {str(e)}")
        raise Exception(f"Failed to send email: {str(e)}")
