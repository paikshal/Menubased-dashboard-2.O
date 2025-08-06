import os
import requests
from twilio.rest import Client

def send_whatsapp_message_twilio(to_number, message):
    """
    Send WhatsApp message using Twilio (server-compatible)
    """
    try:
        account_sid = os.getenv('TWILIO_ACCOUNT_SID')
        auth_token = os.getenv('TWILIO_AUTH_TOKEN')
        twilio_number = os.getenv('TWILIO_PHONE_NUMBER')
        
        if not all([account_sid, auth_token, twilio_number]):
            return "Error: Twilio credentials not found"
        
        client = Client(account_sid, auth_token)
        
        # Send WhatsApp message via Twilio
        message = client.messages.create(
            from_=f'whatsapp:{twilio_number}',
            body=message,
            to=f'whatsapp:{to_number}'
        )
        
        return f"✅ WhatsApp message sent successfully! SID: {message.sid}"
    except Exception as e:
        return f"Error sending WhatsApp message: {str(e)}"

def send_whatsapp_instant(to_number, message):
    """
    Send instant WhatsApp message (server-compatible)
    """
    return send_whatsapp_message_twilio(to_number, message)

def send_whatsapp_message(whatsapp_number, message):
    """
    Send WhatsApp message (server-compatible)
    """
    return send_whatsapp_message_twilio(whatsapp_number, message) 