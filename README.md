<div align="center">

# 🦷 Rashid Dental AI Assistant

### AI-Powered Dental Clinic Assistant using RAG, Gemini AI, FastAPI, React & PostgreSQL

<p align="center">

![React](https://img.shields.io/badge/React-19-61DAFB?style=for-the-badge&logo=react)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi)
![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python)
![Gemini](https://img.shields.io/badge/Gemini-AI-4285F4?style=for-the-badge&logo=google)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-336791?style=for-the-badge&logo=postgresql)
![RAG](https://img.shields.io/badge/RAG-Retrieval%20Augmented%20Generation-blueviolet?style=for-the-badge)
![JWT](https://img.shields.io/badge/JWT-Authentication-black?style=for-the-badge)
![Vite](https://img.shields.io/badge/Vite-Frontend-646CFF?style=for-the-badge&logo=vite)

</p>

An intelligent AI-powered dental clinic assistant that answers patient queries using **Retrieval-Augmented Generation (RAG)**, books appointments, maintains conversation history, and provides an admin dashboard for appointment management.

---

</div>

# 📌 Project Overview

Rashid Dental AI Assistant is a full-stack AI application developed to assist patients visiting a dental clinic.

Instead of relying on hardcoded chatbot responses, the system retrieves verified information from a structured knowledge base using **Retrieval-Augmented Generation (RAG)** and generates natural responses using **Google Gemini AI**.

The assistant can:

- Answer clinic-related questions
- Explain dental services
- Provide clinic timings
- Guide emergency cases
- Book appointments
- Store appointments in PostgreSQL
- Allow administrators to manage appointments securely

The project demonstrates modern AI engineering practices by combining Large Language Models, semantic search, vector databases, REST APIs, authentication, and a modern React frontend.

---

# ✨ Features

## 🤖 AI Assistant

- Retrieval-Augmented Generation (RAG)
- Google Gemini Integration
- Context-aware conversations
- Conversation memory
- Source-aware responses
- Multi-turn conversations
- Professional system prompts

---

## 📚 Knowledge Base

The chatbot retrieves verified information from Markdown documents.

Current knowledge base includes:

- Clinic Information
- Services
- Staff
- Pricing
- Appointments
- FAQ
- Emergency Information
- Safety Guidelines

---

## 📅 Appointment Booking

The assistant can collect:

- Patient Name
- Phone Number
- Preferred Date
- Preferred Time
- Appointment Reason

Appointments are automatically stored in PostgreSQL.

---

## 🔒 Security Features

- JWT Authentication
- Protected Admin APIs
- Prompt Injection Protection
- Input Validation
- Guardrails
- Diagnosis Prevention
- Emergency Detection
- Rate Limiting

---

## 📊 Admin Dashboard

Secure administrator portal featuring:

- Login Authentication
- Dashboard Statistics
- Appointment List
- Search Appointments
- Pending Appointment Tracking
- Responsive Dashboard UI

---

## 💻 Modern Frontend

Built using React and Vite with:

- Responsive Landing Page
- AI Chat Interface
- Professional Navbar
- Hero Section
- Feature Cards
- About Section
- Testimonials
- Admin Login
- Dashboard
- Mobile Responsive Layout

---

# 🏗 System Architecture

```text
                    ┌─────────────────────────┐
                    │      React Frontend     │
                    │  Chat • Admin • UI      │
                    └────────────┬────────────┘
                                 │
                                 │ REST API
                                 ▼
                    ┌─────────────────────────┐
                    │      FastAPI Backend    │
                    └────────────┬────────────┘
                                 │
             ┌───────────────────┼────────────────────┐
             │                   │                    │
             ▼                   ▼                    ▼
      Chat Pipeline        Booking Service      Admin APIs
             │                   │                    │
             ▼                   ▼                    ▼
      Session Manager      PostgreSQL DB      Dashboard APIs
             │
             ▼
      Retrieval Pipeline
             │
             ▼
      Vector Database
             │
             ▼
      Knowledge Base (.md)
             │
             ▼
        Google Gemini AI
             │
             ▼
       AI Generated Response
```

---

# 🛠 Technology Stack

## Frontend

- React 19
- Vite
- React Router
- Tailwind CSS
- JavaScript (ES6+)

---

## Backend

- FastAPI
- Python 3.11
- Uvicorn
- Pydantic
- SQLAlchemy

---

## Artificial Intelligence

- Google Gemini API
- Retrieval-Augmented Generation (RAG)
- Semantic Search
- Prompt Engineering
- Context Management

---

## Database

- PostgreSQL
- SQLAlchemy ORM

---

## Authentication

- JWT Tokens
- OAuth2 Password Flow

---

## Vector Retrieval

- Embeddings
- Vector Store
- Document Chunking
- Retriever Pipeline

---

# 🚀 Project Highlights

✅ AI Powered Chatbot

✅ Retrieval-Augmented Generation

✅ Google Gemini Integration

✅ PostgreSQL Database

✅ JWT Authentication

✅ Admin Dashboard

✅ Appointment Booking

✅ Conversation Memory

✅ Source Attribution

✅ Professional React UI

✅ FastAPI REST APIs

✅ Secure Backend
# 📁 Project Structure

```text
RASHID-DENTAL-AI/
│
├── app/
│   ├── api/
│   ├── core/
│   ├── database/
│   ├── models/
│   ├── prompts/
│   ├── rag/
│   ├── safety/
│   ├── schemas/
│   ├── security/
│   ├── services/
│   ├── utils/
│   └── main.py
│
├── architecture/
├── docs/
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── api/
│   │   ├── assets/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   ├── styles/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── main.jsx
│   │   └── index.css
│   ├── package.json
│   └── vite.config.js
│
├── knowledge_base/
│   ├── appointments.md
│   ├── clinic.md
│   ├── emergency.md
│   ├── faq.md
│   ├── pricing.md
│   ├── safety.md
│   ├── services.md
│   └── staff.md
│
├── screenshots/
├── tests/
├── vector_store/
│
├── .env
├── .env.example
├── requirements.txt
├── README.md
└── clinic.db
```

---

# ⚙ Installation

## 1️⃣ Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/Rashid-Dental-AI.git

cd Rashid-Dental-AI
```

---

## 2️⃣ Create Virtual Environment

Windows

```bash
python -m venv .venv
```

Activate

```bash
.venv\Scripts\activate
```

Mac/Linux

```bash
source .venv/bin/activate
```

---

## 3️⃣ Install Backend Dependencies

```bash
pip install -r requirements.txt
```

---

## 4️⃣ Install Frontend Dependencies

```bash
cd frontend

npm install
```

---

# 🔐 Environment Variables

Create a `.env` file inside the project root.

```env
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY

DATABASE_URL=postgresql://username:password@localhost:5432/rashid_dental_ai

JWT_SECRET_KEY=YOUR_SECRET_KEY

JWT_ALGORITHM=HS256

ACCESS_TOKEN_EXPIRE_MINUTES=60
```

---

# ▶ Running the Backend

Open Terminal 1

```bash
cd Rashid-Dental-AI

.venv\Scripts\activate

uvicorn app.main:app --reload
```

Backend runs at

```
http://127.0.0.1:8000
```

Swagger Documentation

```
http://127.0.0.1:8000/docs
```

Health Endpoint

```
http://127.0.0.1:8000/health
```

---

# ▶ Running the Frontend

Open Terminal 2

```bash
cd Rashid-Dental-AI/frontend

npm run dev
```

Frontend runs at

```
http://localhost:5173
```

---

# 🔄 Application Workflow

```text
User
 │
 ▼
React Frontend
 │
 ▼
FastAPI API
 │
 ▼
Chat Pipeline
 │
 ▼
Retriever
 │
 ▼
Vector Store
 │
 ▼
Knowledge Base
 │
 ▼
Gemini AI
 │
 ▼
AI Response
 │
 ▼
Frontend
```

---

# 📖 Knowledge Base

The chatbot retrieves verified information from Markdown files.

Current documents include:

- appointments.md
- clinic.md
- emergency.md
- faq.md
- pricing.md
- safety.md
- services.md
- staff.md

The Retrieval-Augmented Generation pipeline searches these documents and provides contextual responses along with the source documents used.

---

# 🔐 Authentication

The admin dashboard is protected using JWT Authentication.

Workflow:

```text
Admin Login

↓

Username & Password

↓

JWT Token Generated

↓

Token Stored

↓

Authorized API Requests

↓

Protected Dashboard
```

---

# 💾 Database

The project uses PostgreSQL for persistent storage.

Stored Information

- Patient Name
- Phone Number
- Appointment Date
- Appointment Time
- Appointment Reason
- Appointment Status

---

# 🧠 AI Pipeline

```text
User Question

↓

Session Memory

↓

Retriever

↓

Relevant Documents

↓

System Prompt

↓

Google Gemini

↓

AI Response

↓

Frontend Display
```

---

# 🛡 Safety Layer

The chatbot includes multiple safety mechanisms.

- Prompt Injection Detection

- Diagnosis Prevention

- Emergency Detection

- Input Validation

- Guardrails

- Safe Response Generation

---

# 📈 Dashboard Features

Administrator Dashboard provides:

- Total Appointments

- Pending Appointments

- Confirmed Appointments

- Completed Appointments

- Cancelled Appointments

- Appointment Search

- Appointment Table

- Secure Login
# 🔌 API Endpoints

## Authentication

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | `/auth/login` | Admin Login |

---

## AI Chat

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | `/chat` | Chat with AI Assistant |

---

## Appointment APIs

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | `/appointments/book` | Book Appointment |
| GET | `/admin/appointments` | Get All Appointments |

---

## Dashboard APIs

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/dashboard` | Dashboard Statistics |

---

## Health Check

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/health` | API Health Status |

---

# 📸 Screenshots

## 🏠 Home Page

### Landing Page

![Home Page](screenshots/home_page.png)

---

### AI Assistant Interface

![Home Page 2](screenshots/home_page2.png)

---

### Features & Footer

![Home Page 3](screenshots/home_page3.png)

---

## 🤖 AI Assistant

![AI Assistant](screenshots/ai_assistant.png)

---

## 🔐 Admin Login

![Admin Login](screenshots/admin_login.png)

---

# 🎯 Project Objectives

The main objectives of this project were:

- Build an intelligent AI-powered dental assistant
- Integrate Google Gemini API
- Implement Retrieval-Augmented Generation (RAG)
- Enable appointment booking through conversational AI
- Store appointment records in PostgreSQL
- Secure administrator access using JWT
- Develop a modern React frontend
- Create an interactive admin dashboard
- Ensure secure and reliable API communication

---

# 🚀 Future Improvements

The project can be extended with additional features such as:

- Voice-based AI Assistant
- Speech-to-Text Support
- Multi-language Conversations
- Doctor Availability Calendar
- Online Appointment Confirmation
- Email Notifications
- SMS Notifications
- WhatsApp Integration
- Google Maps Integration
- Payment Gateway
- Patient Medical History
- Dental Report Upload
- Admin Analytics Dashboard
- AI Treatment Recommendation (Information Only)
- Docker Deployment
- CI/CD Pipeline
- Cloud Deployment (AWS / Azure / GCP)

---

# 🧪 Testing

The application has been tested for:

- AI Chat Responses
- Appointment Booking
- JWT Authentication
- Dashboard Statistics
- PostgreSQL Database
- API Endpoints
- Conversation Memory
- Source Attribution
- Frontend Responsiveness

---

# 📚 Documentation

Additional documentation can be found in:

- `docs/`
- `architecture/`
- `knowledge_base/`

---

# 🤝 Contributing

Contributions are welcome!

If you'd like to improve this project:

1. Fork the repository
2. Create a feature branch

```bash
git checkout -b feature/new-feature
```

3. Commit your changes

```bash
git commit -m "Add new feature"
```

4. Push the branch

```bash
git push origin feature/new-feature
```

5. Open a Pull Request

---

# 📄 License

This project is licensed under the **MIT License**.

You are free to use, modify and distribute this project with proper attribution.

---

# 👩‍💻 Author

## Ayesha Imran

**Bachelor of Artificial Intelligence**

University of Faisalabad

### Connect with me

- GitHub: https://github.com/AyeshaImran-61
- LinkedIn: *(Add your LinkedIn profile here)*

---

# 🙏 Acknowledgements

Special thanks to the open-source community and the following technologies:

- Google Gemini AI
- FastAPI
- React
- Vite
- PostgreSQL
- SQLAlchemy
- Tailwind CSS
- Python
- JWT Authentication
- Retrieval-Augmented Generation (RAG)

---

<div align="center">

## ⭐ If you found this project helpful, please consider giving it a Star!

### Thank you for visiting this repository.

🦷 **Rashid Dental AI Assistant**  
*AI-Powered Dental Assistance with FastAPI, React, Gemini AI & RAG*

</div>