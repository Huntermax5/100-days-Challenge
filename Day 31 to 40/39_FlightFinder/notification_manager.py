import os
from twilio.rest import Client

class NotificationManager:

    def __init__(self):
        self.client = Client(os.environ['twillio_sid'], os.environ["twillio_token"])

    def send_whatsapp(self, message_body):
        message = self.client.messages.create(
            from_=f'whatsapp:{os.environ["twillio_phone"]}',
            body=message_body,
            to=f'whatsapp:{os.environ["my_phone"]}'
        )
        print(message.sid)