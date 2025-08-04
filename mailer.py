import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def send_phishing_email(target_email, phishing_link):
    sender_email = "your_mail_id"       # CHANGE THIS
    sender_password = "your password"       # CHANGE THIS
    subject = "Important: Verify Your Account"

    message = MIMEMultipart()
    message["From"] = sender_email
    message["To"] = target_email
    message["Subject"] = subject

    body = f"""
    Hi,

    We've noticed some suspicious activity on your account.

    Please verify your account immediately by clicking the link below:

    {phishing_link}

    Failure to do so may result in account suspension.

    Regards,  
    Security Team
    """

    message.attach(MIMEText(body, "plain"))

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, sender_password)
        server.sendmail(sender_email, target_email, message.as_string())
        server.quit()
        print("[+] Email sent successfully!")
    except Exception as e:
        print(f"[-] Failed to send email: {e}")

if __name__ == "__main__":
    target = "darkraispam@gmail.com"           # ← replace with your test email
    link = "http://127.0.0.1:5000/"                # ← or use your ngrok link
    send_phishing_email(target, link)
