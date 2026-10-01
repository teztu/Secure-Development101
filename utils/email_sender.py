# Sending av e-post via Ethereal sin SMTP-server.
#
# Hvorfor heter filen ikke email.py? Da kan den skygge for standardbiblioteket "email",
# og "from email.message import EmailMessage" kan importere feil fil.
#
# smtplib og email følger med Python (standardbiblioteket). De installeres ikke med Poetry.
#
# HVA SKAL HER:
#   send_email(to: str, subject: str, body: str) -> None
#     1. msg = EmailMessage(); sett "Subject", "From" (SMTP_USERNAME) og "To"; msg.set_content(body)
#     2. with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
#            server.starttls()                  # krypterer forbindelsen før innlogging
#            server.login(SMTP_USERNAME, SMTP_PASSWORD)
#            server.send_message(msg)
#
#   send_mfa_email(to: str, code: str) -> None
#     Kaller send_email med en tekst som inneholder koden og hvor lenge den varer.
#
# SJEKK: Mailen skal dukke opp under "Open Mailbox" på ethereal.email.
