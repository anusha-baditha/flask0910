import smtplib
from email.message import EmailMessage
def sendmail(to,body,subject):
    server=smtplib.SMTP_SSL('smtp.gmail.com',465)
    server.login('harshitha562003@gmail.com','aqdc rgok wxej msku')
    msg=EmailMessage()
    msg['FROM']='harshitha562003@gmail.com'
    msg['TO']=to
    msg['SUBJECT']=subject
    msg.set_content(body)
    server.send_message(msg)
    server.close()
