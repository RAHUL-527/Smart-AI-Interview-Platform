
<p align="center">
  <img src="https://img.shields.io/badge/Smart-AI%20Interview-blue?style=for-the-badge&logo=python&logoColor=white" alt="Project Logo" width="100%">
</p>

<h1 align="center">
SMART AI INTERVIEW PLATFORM FOR AUTOMATED CANDIDATE ASSESSMENT
</h1>

<p align="center">
  An AI-Based Candidate Assessment and Interview Evaluation System
</p>

<p align="center">

![Python](https://img.shields.io/badge/Python-3.10-blue?logo=python&logoColor=white) ![Flask](https://img.shields.io/badge/Flask-Web_Framework-black?logo=flask) ![MySQL](https://img.shields.io/badge/MySQL-Database-blue?logo=mysql) ![OpenCV](https://img.shields.io/badge/OpenCV-Computer_Vision-green?logo=opencv) ![MediaPipe](https://img.shields.io/badge/MediaPipe-Face_Tracking-orange) ![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-purple?logo=bootstrap) ![Status](https://img.shields.io/badge/Status-Active-success)

</p>

---

## 📚 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Technology Stack](#technology-stack)
- [System Architecture](#system-architecture)
- [Installation](#installation)
- [Supported Operations](#supported-operations)
- [Screenshots](#screenshots)
- [Performance Highlights](#performance-highlights)
- [Security Highlights](#security-highlights)
- [Roadmap](#roadmap)
- [Future Scope](#future-scope)
- [Project Structure](#project-structure)

---

<div id="overview">

## 📖 Overview

The **Smart AI Interview Platform** is a Python-based web application designed to evaluate candidates through an integrated assessment system combining resume analysis, aptitude testing, and AI-assisted interview monitoring.

Leveraging **Python 3.10**, **Flask**, **MySQL**, **OpenCV**, **MediaPipe**, **NumPy**, and **Bootstrap**, this system provides a centralized platform for candidate registration, authentication, resume skill extraction, aptitude evaluation, and interview performance analysis.

It allows candidates to upload resumes in PDF and DOCX formats, extract technical skills automatically, participate in aptitude assessments, and undergo webcam-based interview monitoring.

The resume parser extracts text from uploaded documents using PyPDF2 and python-docx. The skill extraction module identifies technical skills using predefined keyword matching.

The interview monitoring module uses OpenCV and MediaPipe for face detection and collects basic visual metrics. It also uses SoundDevice and NumPy to measure background audio levels.

Finally, aptitude and interview scores are combined to generate an overall candidate assessment report through a Flask-based web interface.

Key applications include **automated candidate assessment**, **resume screening**, **technical skill identification**, **aptitude evaluation**, and **interview performance monitoring**.

</div>

---

<div id="features">

## ✨ Features

- 🔐 User Registration and Login Authentication
- 👤 Individual Candidate Accounts
- 📄 Resume Upload in PDF and DOCX Formats
- 🔍 Automatic Resume Text Extraction
- 💻 Technical Skill Identification
- 📝 Randomized Aptitude Test Questions
- 📊 Automatic Aptitude Score Calculation
- 🎥 AI-Assisted Interview Monitoring
- 👁️ Face Detection Using MediaPipe
- 🎯 Basic Eye Contact Metric Collection
- 😊 Basic Confidence Metric Estimation
- 🔊 Background Noise Level Monitoring
- 🧮 Combined Interview and Aptitude Score Calculation
- 📈 Final Candidate Assessment Report
- 🗄️ MySQL Database Integration
- 🌐 Flask-Based Web Interface
- 🎨 Responsive Bootstrap User Interface

</div>

---

<div id="technology-stack">

## 🛠️ Technology Stack

| Technology | Purpose |
|-------------|---------------------------|
| Python 3.10 | Core Programming Language |
| Flask | Web Application Framework |
| MySQL | Database Management |
| Flask-MySQLdb | Flask and MySQL Integration |
| Flask-Login | User Authentication and Session Management |
| Werkzeug | Password Hashing and File Handling |
| OpenCV | Computer Vision and Webcam Access |
| MediaPipe | Face Detection and Landmark Processing |
| NumPy | Numerical Computation |
| SoundDevice | Audio Recording and Noise Measurement |
| PyPDF2 | PDF Resume Text Extraction |
| python-docx | DOCX Resume Text Extraction |
| Regular Expressions | Technical Skill Identification |
| HTML5 | Web Page Structure |
| CSS3 | Web Page Styling |
| Bootstrap 5 | Responsive User Interface |
| Jinja2 | Dynamic HTML Template Rendering |

</div>

---

<div id="system-architecture">

## ⚙️ System Architecture

```mermaid
graph TD
A[Candidate Registration] --> B[User Authentication]
B --> C[Candidate Dashboard]

C --> D[Resume Upload]
D --> E[PDF / DOCX Text Extraction]
E --> F[Technical Skill Extraction]
F --> G[Store Resume Data in MySQL]

C --> H[Aptitude Test]
H --> I[Random Question Selection]
I --> J[Answer Evaluation]
J --> K[Store Aptitude Score]

C --> L[AI Interview Monitoring]
L --> M[Webcam Access Using OpenCV]
M --> N[Face Detection Using MediaPipe]
N --> O[Eye Contact and Confidence Metrics]

L --> P[Audio Monitoring]
P --> Q[Noise Level Calculation]

O --> R[Interview Score Calculation]
Q --> R

K --> S[Final Score Calculation]
R --> S

S --> T[Store Final Assessment]
T --> U[Candidate Result Dashboard]
```

</div>

---

<div id="installation">

## 🚀 Installation

### Clone Repository

```bash
git clone https://github.com/rahul-527/Smart-AI-Interview-Platform.git
```

### Navigate to Project Directory

```bash
cd Smart-AI-Interview-Platform
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install Flask Flask-MySQLdb Flask-Login Werkzeug opencv-python mediapipe numpy sounddevice PyPDF2 python-docx
```

### Database Configuration

1. Start your MySQL server.
2. Open phpMyAdmin or MySQL Workbench.
3. Create a database named `smart_ai_interview`.
4. Import the SQL file from the `database` folder.
5. Open `config.py`.
6. Configure your MySQL host, username, password, and database name.

### Database Configuration Example

```python
MYSQL_HOST = 'localhost'
MYSQL_USER = 'root'
MYSQL_PASSWORD = ''
MYSQL_DB = 'smart_ai_interview'
```

### Run Application

```bash
python app.py
```

### Start Using the Application

1. Register a new candidate account.
2. Log in using your registered email and password.
3. Navigate to the candidate dashboard.
4. Upload your resume in PDF or DOCX format.
5. View the technical skills extracted from your resume.
6. Take the aptitude test and submit your answers.
7. Start AI interview monitoring using your webcam and microphone.
8. View your final assessment report containing aptitude and interview scores.

</div>

---

<div id="supported-operations">

## 🎮 Supported Operations

| Operation | Action / Functionality |
|---------------------------|------------------------------------------|
| User Registration | Creates a new candidate account |
| User Login | Authenticates registered candidates |
| Resume Upload | Accepts PDF and DOCX resumes |
| Text Extraction | Extracts content from uploaded resumes |
| Skill Extraction | Identifies technical skills using keyword matching |
| Aptitude Test | Displays randomly selected aptitude questions |
| Answer Evaluation | Compares submitted answers with correct answers |
| Face Detection | Detects faces using MediaPipe |
| Interview Monitoring | Collects visual and audio monitoring metrics |
| Eye Contact Analysis | Generates a basic eye contact metric |
| Confidence Estimation | Generates a basic face-detection-based confidence metric |
| Noise Monitoring | Measures microphone audio levels |
| Interview Score | Calculates a weighted interview score |
| Final Assessment | Combines aptitude and interview scores |
| Result Generation | Displays the candidate's assessment report |

</div>

---

<div id="screenshots">

## 📸 Screenshots

### Smart AI Interview Platform

### Login Page

![Login Page](screenshots/login.png)

### Candidate Dashboard

![Dashboard](screenshots/dashboard.png)

### Final Assessment Report

![Final Result](screenshots/final_result.png)

</div>

---

<div id="performance-highlights">

## ⚡ Performance Highlights

- Automated Resume Text Extraction
- Rule-Based Technical Skill Identification
- Randomized Aptitude Question Selection
- Automatic Answer Evaluation
- Real-Time Webcam-Based Face Detection
- Basic Visual Interview Metric Collection
- Microphone-Based Background Noise Measurement
- Weighted Interview Score Calculation
- Combined Candidate Assessment
- Centralized MySQL Data Management
- Responsive Flask Web Application
- Simple and User-Friendly Interface
- No Additional Hardware Required Beyond Webcam and Microphone

</div>

---

<div id="security-highlights">

## 🛡️ Security Highlights

- Password Hashing Using Werkzeug Security
- User Authentication Using Flask-Login
- Login-Protected Candidate Features
- Unique Filenames for Uploaded Resumes
- File Extension Validation
- Parameterized SQL Queries
- Individual Candidate Data Association
- Environment-Based Configuration Support
- Session-Based User Authentication

### Important Security Note

- Configure a strong and unique Flask SECRET_KEY before deployment.
- Avoid using default database credentials in production.
- Store database passwords in environment variables.
- Use HTTPS when deploying the application publicly.
- Validate uploaded files beyond their filename extensions.
- Apply appropriate access controls to uploaded resumes.
- Restrict access to sensitive candidate information.
- The current application uses basic face-detection-based metrics rather than a validated psychological or behavioral confidence assessment.
- Eye contact and confidence values are simplified estimates and should not be treated as definitive measures of candidate ability.
- Ensure candidates are informed about webcam and microphone monitoring before starting an interview.

</div>

---

<div id="roadmap">

## 🛣️ Roadmap

### Current Features

- [x] Candidate Registration
- [x] Candidate Login and Logout
- [x] Flask Web Application
- [x] MySQL Database Integration
- [x] Resume Upload
- [x] PDF Resume Text Extraction
- [x] DOCX Resume Text Extraction
- [x] Technical Skill Extraction
- [x] Randomized Aptitude Questions
- [x] Automatic Aptitude Score Calculation
- [x] OpenCV Webcam Monitoring
- [x] MediaPipe Face Detection
- [x] Audio Level Monitoring
- [x] Interview Score Calculation
- [x] Final Assessment Report

### Upcoming Features

- [ ] AI-Based Resume Ranking
- [ ] Advanced Resume Skill Extraction
- [ ] Improved Eye Gaze Tracking
- [ ] Advanced Facial Landmark Analysis
- [ ] Speech Recognition and Transcription
- [ ] Voice-Based Communication Analysis
- [ ] Interview Question Generation
- [ ] Automated Technical Interview
- [ ] Candidate Performance Analytics
- [ ] Assessment History and Progress Tracking
- [ ] Admin Dashboard
- [ ] PDF Report Generation
- [ ] Improved Error Handling
- [ ] Enhanced GUI Design
- [ ] Cloud-Based Deployment

</div>

---

<div id="future-scope">

## 🚀 Future Scope

The project can be extended into advanced recruitment and candidate evaluation applications such as:

- AI-Based Resume Screening Systems
- Automated Technical Interview Platforms
- Natural Language Processing-Based Interview Evaluation
- Speech Recognition and Voice Analysis
- Advanced Computer Vision Applications
- Real-Time Interview Feedback
- Intelligent Aptitude Assessment
- AI-Based Candidate Ranking
- Recruitment Analytics Dashboard
- Cloud-Based Candidate Management
- Automated Interview Scheduling
- Personalized Candidate Improvement Recommendations
- Advanced Performance Evaluation Systems
- Enterprise Recruitment Management Platforms

</div>

---

<div id="project-structure">

## 📂 Project Structure

```text
Smart-AI-Interview-Platform/
│
├── database/
│   └── smart_ai_interview.sql
│
├── modules/
│   ├── __init__.py
│   ├── resume_parser.py
│   └── skill_extractor.py
│
├── static/
│   └── uploads/
│
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── upload_resume.html
│   ├── aptitude_test.html
│   ├── aptitude_result.html
│   ├── interview_analysis.html
│   └── final_result.html
│
├── app.py
│
├── monitor.py
│
├── config.py
│
├── requirements.txt
│
└── README.md
```

</div>

---

<p align="center">
⭐ If you found this project useful, consider giving it a star!
</p>

<p align="center">
🤖 Evaluate Skills. Analyze Performance. Empower Recruitment.
</p>
