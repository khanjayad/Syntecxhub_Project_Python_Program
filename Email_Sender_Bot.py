import smtplib
import ssl
import csv
from email.message import EmailMessage
import time
import logging
import os

# -----------------------------------------------------------
# Logging setup
# -----------------------------------------------------------
logging.basicConfig(
    filename="email_log.txt",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# -----------------------------------------------------------
# Send Email Function
# -----------------------------------------------------------
def send_email(recipient_email, subject, body, attachment_path=None):
    max_retries = 3
    delay = 3   # seconds between retries

    for attempt in range(1, max_retries + 1):
        try:
            msg = EmailMessage()
            msg["From"] = SENDER_EMAIL
            msg["To"] = recipient_email
            msg["Subject"] = subject
            msg.set_content(body)

            # Attachment (optional)
            if attachment_path and os.path.exists(attachment_path):
                with open(attachment_path, "rb") as f:
                    file_data = f.read()
                    filename = os.path.basename(attachment_path)
                msg.add_attachment(file_data, maintype="application", subtype="octet-stream", filename=filename)

            # SMTP Server
            context = ssl.create_default_context()
            with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as smtp:
                smtp.login(SENDER_EMAIL, APP_PASSWORD)
                smtp.send_message(msg)

            logging.info(f"SUCCESS - {recipient_email}")
            print(f"✔ Email sent to {recipient_email}")
            return True

        except Exception as e:
            logging.error(f"FAILED ({attempt}/{max_retries}) - {recipient_email} - {e}")
            print(f"❌ Failed to send to {recipient_email} (Attempt {attempt})")
            time.sleep(delay)

    print(f"🔴 Giving up on {recipient_email} after {max_retries} attempts.")
    return False


# -----------------------------------------------------------
# Settings (EDIT THESE ONLY)
# -----------------------------------------------------------
SENDER_EMAIL = "your_email@gmail.com"
APP_PASSWORD = "your_generated_gmail_app_password"
SUBJECT = "Monthly Report"
ATTACHMENT = "report.pdf"          # optional, set None if no file
CSV_FILE = "recipients.csv"        # recipient list CSV
MESSAGE_TEMPLATE = """
Hello {name},

Please find attached the monthly report.

Regards,
Your Team
"""  # {name} will be replaced dynamically

# -----------------------------------------------------------
# Main Execution
# -----------------------------------------------------------
def send_bulk_emails():
    with open(CSV_FILE, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            name = row["name"]
            email = row["email"]

            personalized_message = MESSAGE_TEMPLATE.format(name=name)

            send_email(
                recipient_email=email,
                subject=SUBJECT,
                body=personalized_message,
                attachment_path=ATTACHMENT
            )

    print("\n📌 Task completed — check email_log.txt for status.")


if __name__ == "__main__":
    send_bulk_emails()
