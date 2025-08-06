#!/usr/bin/env python3
"""
Local Test Script for Call Function
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_environment_variables():
    """Test if all required environment variables are set"""
    print("🔍 Checking Environment Variables...")
    print("=" * 50)
    
    required_vars = [
        'GMAIL_APP_PASSWORD',
        'GMAIL_ADDRESS', 
        'TWILIO_ACCOUNT_SID',
        'TWILIO_AUTH_TOKEN',
        'TWILIO_PHONE_NUMBER',
        'WHATSAPP_NUMBER'
    ]
    
    missing_vars = []
    
    for var in required_vars:
        value = os.getenv(var)
        if value:
            print(f"✅ {var}: {value[:10]}..." if len(value) > 10 else f"✅ {var}: {value}")
        else:
            print(f"❌ {var}: NOT SET")
            missing_vars.append(var)
    
    print("\n" + "=" * 50)
    
    if missing_vars:
        print(f"❌ Missing {len(missing_vars)} environment variables:")
        for var in missing_vars:
            print(f"   - {var}")
        return False
    else:
        print("✅ All environment variables are set!")
        return True

def test_call_function():
    """Test the call function locally"""
    print("\n📞 Testing Call Function...")
    print("=" * 50)
    
    try:
        from sms_call_utils import make_call_twilio
        
        # Get environment variables
        account_sid = os.getenv('TWILIO_ACCOUNT_SID')
        auth_token = os.getenv('TWILIO_AUTH_TOKEN')
        twilio_number = os.getenv('TWILIO_PHONE_NUMBER')
        
        if not all([account_sid, auth_token, twilio_number]):
            print("❌ Twilio credentials not found!")
            return False
        
        # Test call (replace with your number)
        test_number = input("Enter test phone number (with country code): ")
        
        print(f"📞 Making test call to: {test_number}")
        result = make_call_twilio(account_sid, auth_token, twilio_number, test_number)
        
        print(f"✅ Call Result: {result}")
        return True
        
    except Exception as e:
        print(f"❌ Call Error: {str(e)}")
        return False

if __name__ == "__main__":
    print("🚀 Local Test Script for Menu Dashboard")
    print("=" * 50)
    
    # Test environment variables
    env_ok = test_environment_variables()
    
    if env_ok:
        # Test call function
        test_call_function()
    else:
        print("\n🔧 To fix missing environment variables:")
        print("1. Create a .env file in project root")
        print("2. Add your credentials:")
        print("   GMAIL_APP_PASSWORD=your_password")
        print("   GMAIL_ADDRESS=your_email@gmail.com")
        print("   TWILIO_ACCOUNT_SID=your_sid")
        print("   TWILIO_AUTH_TOKEN=your_token")
        print("   TWILIO_PHONE_NUMBER=your_twilio_number")
        print("   WHATSAPP_NUMBER=your_whatsapp_number") 