from asyncio import timeout
from smtplib import SMTP

from pygments.lexer import default

from config import Settings
from pathlib import Path


from email.message import EmailMessage


settings= Settings()

#server connection
def get_ethereal_smtp(host: str = 'smtp.ethereal.email', port: int = 587):
    ethereal_server=SMTP(host=settings.ETHEREAL_HOST, port=settings.ETHEREAL_PORT, timeout=5)


    try:
        username = settings.ETHEREAL_USERNAME
        password = settings.ETHEREAL_PASSWORD
        ethereal_server.starttls()  # encrypts
        ethereal_server.login(username, password)
        return ethereal_server

    except Exception as e:

        ethereal_server.quit()
        raise RuntimeError(f"Failed to connect to SMTP server: {e}")



def send_mfa_email(to_addrs, code):

    from_addr = settings.ETHEREAL_USERNAME
    msg = EmailMessage()
    msg.set_content(code)
    # me == the sender's email address
    # you == the recipient's email address
    msg["Subject"] = "MFA Verification Code"
    msg['From'] = from_addr
    msg['To'] = to_addrs
    try:
        with get_ethereal_smtp() as s:
            s.send_message(msg)

    except Exception as e:
        raise RuntimeError("Failed to connect to SMTP server.") from e


