import smtplib
import mimetypes
from email.message import EmailMessage

PASSWORD = "vcqcwmubdzmqncdi"
SENDER = "johcha77@gmail.com"
RECEIVER = "johcha77@gmail.com"


def send_email(image_path):
    print("Sending email...")
    email_message = EmailMessage()
    email_message["Subject"] = "New customer showed up!"
    email_message.set_content("Hey, we just saw a new customer!")

    with open(image_path, "rb") as file:
        content = file.read()

    mime, _ = mimetypes.guess_type(image_path)
    subtype = mime.split("/", 1)[1] if mime else "jpeg"
    email_message.add_attachment(content, maintype="image", subtype=subtype)

    gmail = smtplib.SMTP("smtp.gmail.com", 587)
    gmail.ehlo()
    gmail.starttls()
    gmail.login(SENDER, PASSWORD) 
    gmail.sendmail(SENDER, RECEIVER, email_message.as_string())
    gmail.quit()
    print("Email sent")

if __name__ == "__main__":
    send_email("images/19.png")