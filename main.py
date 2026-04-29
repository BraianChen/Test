def send_email(recipient, subject, body):
    return smtp.send(recipient, subject, body)