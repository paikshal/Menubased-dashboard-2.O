# 🚀 Menu Dashboard - Multi-Service Automation Platform

A comprehensive full-stack automation dashboard with a Python Flask backend and a React frontend. This platform integrates multiple services including SMS, WhatsApp, Gmail, Instagram, SSH commands, AI assistants (ChatGPT and Gemini), cloud automation (AWS), Docker deployment, and system monitoring - all accessible from a single unified interface.

---

## 📦 Project Structure

- **Backend:** Python Flask REST API (`app.py`, various utility modules)
- **Frontend:** React dashboard with Material-UI (`frontend/src/`)
- **Docker:** Containerization support (`flask-web-app/Dockerfile`, `docker-compose.yml`)
- **CI/CD:** GitHub Actions workflow for automated deployment to Render (`.github/workflows/deploy.yml`)
- **Tests:** Python test scripts for backend functions
- **Docs:** This README, plus deployment guides and fixes summary

---

## 🌟 Features

### Backend (Flask)
- **Communication Services:**
  - Send SMS and make calls via Twilio
  - Send WhatsApp messages (multiple methods)
  - Send emails via Gmail (single, bulk, HTML, templates)
  - Post photos to Instagram
- **System Operations:**
  - Execute remote SSH commands
  - Monitor system RAM usage and history
  - Run local terminal commands
- **AI Integration:**
  - ChatGPT integration for text generation and analysis
  - Gemini AI integration for text and image generation
- **Cloud Automation:**
  - AWS EC2 instance management
  - S3 bucket operations
  - CloudWatch monitoring
- **DevOps Tools:**
  - Docker container management
  - Flask application deployment
  - CI/CD pipeline integration

### Frontend (React)
- Secure authentication system (login/logout)
- Dark/Light theme toggle
- Responsive Material-UI design
- Component-based architecture
- Protected routes for authenticated users
- Real-time feedback for all operations

---

## 🚀 Quick Start

### 1. Clone the Repository
```bash
git clone https://github.com/paikshal/Menu_dashboard_python.git
cd Menu_dashboard_python
```

### 2. Backend Setup
```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
# For Linux/Mac: source .venv/bin/activate
pip install -r requirements.txt

# Create .env file from template
cp env_example.txt .env
# Edit .env with your credentials

python app.py
```

### 3. Frontend Setup
```bash
cd frontend
npm install
npm start
```

### 4. Docker Setup (Alternative)
```bash
# Using Docker Compose
docker-compose up

# OR using Dockerfile directly
cd flask-web-app
docker build -t menu-dashboard .
docker run -p 5000:5000 menu-dashboard
```

---

## 🔐 Environment Variables

### Communication Services
```
# Twilio (SMS & Call)
TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_PHONE_NUMBER=your_twilio_number

# WhatsApp
WHATSAPP_CHROME_PROFILE=your_profile_path

# Gmail
GMAIL_ADDRESS=your_email@gmail.com
GMAIL_APP_PASSWORD=your_app_password

# Instagram
INSTAGRAM_USERNAME=your_username
INSTAGRAM_PASSWORD=your_password
```

### AI Services
```
# OpenAI
OPENAI_API_KEY=your_openai_key

# Google Gemini
GEMINI_API_KEY=your_gemini_key
```

### Cloud Services
```
# AWS
AWS_ACCESS_KEY=your_access_key
AWS_SECRET_KEY=your_secret_key
AWS_REGION=your_preferred_region
```

### CI/CD
```
# Render
RENDER_SERVICE_ID=your_render_service_id
RENDER_API_KEY=your_render_api_key
```

---

## 📡 API Endpoints

### Communication Endpoints
- `POST /api/send_sms` - Send SMS via Twilio
- `POST /api/make_call` - Make phone call via Twilio
- `POST /api/send_whatsapp` - Send scheduled WhatsApp message
- `POST /api/send_whatsapp_instant` - Send instant WhatsApp message
- `POST /api/send_whatsapp_twilio` - Send WhatsApp via Twilio
- `POST /api/send_gmail` - Send regular email
- `POST /api/send_gmail_html` - Send HTML email
- `POST /api/send_gmail_bulk` - Send bulk emails via CSV
- `POST /api/send_gmail_template` - Send template emails
- `POST /api/post_instagram` - Post photo to Instagram

### System Operation Endpoints
- `POST /api/remote_command` - Execute single SSH command
- `POST /api/remote_commands` - Execute multiple SSH commands
- `GET /api/ram_info` - Get current RAM usage
- `GET /api/ram_history` - Get RAM usage history
- `GET /api/ram_alerts` - Get RAM usage alerts
- `POST /api/run_local_terminal` - Execute local terminal command

### AI Service Endpoints
- `POST /api/chatgpt` - Generate text with ChatGPT
- `POST /api/gemini` - Generate content with Gemini AI

### Cloud Automation Endpoints
- `GET /api/aws/ec2_instances` - List EC2 instances
- `POST /api/aws/start_instance` - Start EC2 instance
- `POST /api/aws/stop_instance` - Stop EC2 instance

### DevOps Endpoints
- `POST /api/devops/run_docker_flask` - Run Flask app in Docker
- `POST /api/devops/run_docker_menu` - Run Menu project in Docker
- `GET /api/devops/check_docker` - Check Docker installation
- `POST /api/devops/run_linear_regression` - Run ML model in Docker

---

## 🔄 CI/CD Pipeline

### GitHub Actions for Render Deployment
The project includes a GitHub Actions workflow (`.github/workflows/deploy.yml`) that automatically deploys the application to Render when changes are pushed to the main branch.

```yaml
name: Deploy to Render
on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
    - uses: johnbeynon/render-deploy-action@v1.0.0
      with:
        service-id: ${{ secrets.RENDER_SERVICE_ID }}
        api-key: ${{ secrets.RENDER_API_KEY }}
```

### Docker Deployment

#### Using Dockerfile
```bash
cd flask-web-app
docker build -t menu-dashboard .
docker run -p 5000:5000 menu-dashboard
```

#### Using Docker Compose
```bash
docker-compose up
```

---

## 📚 Additional Documentation

- See `FIXES_SUMMARY.md` for details on recent fixes and improvements
- Check `env_example.txt` and `env_template.txt` for environment variable templates
- Refer to individual utility modules for detailed function documentation

---

## 🧪 Testing

The project includes several test scripts to verify functionality:

```bash
# Test SMS functionality
python test_sms.py

# Test WhatsApp functionality
python test_whatsapp.py

# Test all functions
python test_all_functions.py

# Test Gmail functionality
python test_gmail.py
```

---

## 📄 License

This project uses services from Twilio, Gmail, Instagram, AWS, OpenAI, and Google Gemini, each with their own terms of service. Please ensure you comply with their respective usage policies.

---

## 👥 Contributors

- Paikshal Prajapati - Project Lead & Developer

---

## 📞 Support

For issues and feature requests, please open an issue on the GitHub repository.
