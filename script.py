import smtplib
import os
from email.mime.text import MIMEText # MIMEText is class that represents the text of the email
from email.mime.multipart import MIMEMultipart # MIMEMultipart is class that represent the email messege itself

def send_mail(workflow_name, repo_name):
    # email details
    sender_email = os.getenv('sender_email')
    sender_password = os.getenv('sender_password')
    receiver_email = os.getenv('receiver_email')

    # email messege
    subject = f"workflow{workflow_name} failed for repo {repo_name}"
    body = f"hi, the workflow {workflow_name} failed for the repo {repo_name}. please check the logs for more details."

    msg = MIMEMultipart()
    msg['from'] = sender_email
    msg['to'] = receiver_email
    msg['subject'] = subject

    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(send_mail,sender_password)
        text = msg.as_string()
        server.sendmail(sender_email,receiver_email,text)
        server.quit()

        print('email sent successfully')
    except Exception as e:
        print(f'error:{e}')

send_mail(os.getenv('workflow_name'),os.getenv('repo_name'))