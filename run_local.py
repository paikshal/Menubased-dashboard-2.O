#!/usr/bin/env python3
"""
Local Runner for Menu Dashboard
Use with ngrok for public access
"""

import os
from dotenv import load_dotenv
from app_simple import app

# Load environment variables
load_dotenv()

if __name__ == "__main__":
    print("🚀 Starting Menu Dashboard locally...")
    print("=" * 50)
    
    # Check environment variables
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
        if not os.getenv(var):
            missing_vars.append(var)
    
    if missing_vars:
        print(f"❌ Missing environment variables: {missing_vars}")
        print("Please set them in .env file")
    else:
        print("✅ All environment variables set!")
    
    print("\n🌐 Starting server on http://localhost:5000")
    print("📱 Use ngrok to make it public: ngrok http 5000")
    print("=" * 50)
    
    # Run the app
    app.run(host='0.0.0.0', port=5000, debug=True) 