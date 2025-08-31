# utils.py

import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders

def save_to_file(content: str, destination_path: str, filename: str) -> str:
    """
    Saves the given content to a file in the specified destination folder.
    Returns the full path of the saved file.
    """
    if not os.path.exists(destination_path):
        os.makedirs(destination_path)
    
    file_path = os.path.join(destination_path, filename)
    
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    print(f"File successfully saved to: {file_path}")
    return file_path

def send_email_with_attachment(recipient_email: str, subject: str, body: str, file_path: str):
    """
    Sends an email with a file attachment using SMTP.
    
    **Configuration Note:**
    This requires setting up environment variables for your email provider.
    - EMAIL_HOST: (e.g., "smtp.gmail.com")
    - EMAIL_PORT: (e.g., 587)
    - EMAIL_USER: Your email address
    - EMAIL_PASS: Your email password or app-specific password
    
    For now, this function will print a simulation message.
    To enable it, uncomment the code and configure your .env file.
    """
    print(f"--- SIMULATING EMAIL ---")
    print(f"To: {recipient_email}")
    print(f"Subject: {subject}")
    print(f"Attachment: {os.path.basename(file_path)}")
    print(f"--- END SIMULATION ---")
    
    # --- UNCOMMENT TO ENABLE REAL EMAIL SENDING ---
    #
    # sender_email = os.getenv("EMAIL_USER")
    # sender_password = os.getenv("EMAIL_PASS")
    # smtp_server = os.getenv("EMAIL_HOST")
    # smtp_port = int(os.getenv("EMAIL_PORT", 587))

    # if not all([sender_email, sender_password, smtp_server]):
    #     print("Email credentials not configured. Skipping email.")
    #     return

    # msg = MIMEMultipart()
    # msg['From'] = sender_email
    # msg['To'] = recipient_email
    # msg['Subject'] = subject
    # msg.attach(MIMEText(body, 'plain'))

    # with open(file_path, "rb") as attachment:
    #     part = MIMEBase('application', 'octet-stream')
    #     part.set_payload(attachment.read())
    # encoders.encode_base64(part)
    # part.add_header('Content-Disposition', f"attachment; filename= {os.path.basename(file_path)}")
    # msg.attach(part)
    
    # try:
    #     with smtplib.SMTP(smtp_server, smtp_port) as server:
    #         server.starttls()
    #         server.login(sender_email, sender_password)
    #         server.send_message(msg)
    #         print("Email sent successfully!")
    # except Exception as e:
    #     print(f"Failed to send email: {e}")

