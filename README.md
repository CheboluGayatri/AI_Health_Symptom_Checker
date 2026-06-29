# 🩺 AI Health Symptom Checker

AI Health Symptom Checker is an intelligent healthcare web application developed using **Flask, Machine Learning, SQLite, HTML, CSS, and JavaScript**. The system predicts diseases based on symptoms and provides an AI-powered health assistant with a modern ChatGPT-style interface.

---

# 🚀 Features

## 🔐 Authentication System

* User Registration
* User Login
* Password Hashing
* Session Management
* Logout System
* Duplicate Email Validation

---

## 🤖 AI Health Assistant

* ChatGPT-inspired UI
* Real-time symptom discussion
* AI health recommendations
* Chat history storage
* New Chat support
* Voice input support
* Typing animation

---

## 🩺 Disease Prediction

* Symptom-based disease prediction
* Decision Tree Classifier
* Random Forest Classifier
* Automatic best model selection
* Confidence score generation

---

## 📊 Prediction History

* View previous predictions
* Search prediction records
* User-specific health history
* Timestamped reports

---

## 📄 PDF Reports

* Download medical reports
* Disease information
* Confidence score
* Diet recommendations
* Exercise suggestions
* Doctor recommendations

---

## 👤 User Profile

* Update profile
* View account information
* User-specific records

---

# 🏗 Technology Stack

## Backend

* Python
* Flask
* SQLite
* Pandas
* NumPy
* Scikit-Learn
* ReportLab

## Frontend

* HTML5
* CSS3
* JavaScript
* Bootstrap

## Machine Learning

* Decision Tree Classifier
* Random Forest Classifier

---

# 📁 Project Structure

```text
AI_Health_Symptom_Checker/

│
├── app.py
├── model_train.py
├── report_generator.py
├── symptom_checker.py
├── requirements.txt
├── README.md
├── Training.csv
├── Testing.csv
│
├── database/
│   └── users.db
│
├── models/
│   └── disease_model.pkl
│
├── reports/
│
├── templates/
│   ├── layout.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── chatbot.html
│   ├── history.html
│   ├── profile.html
│   ├── report.html
│   ├── 404.html
│   └── 500.html
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
└── uploads/
```

---

# ⚙ Installation

## Clone Repository

```bash
git clone https://github.com/yourusername/AI_Health_Symptom_Checker.git

cd AI_Health_Symptom_Checker
```

---

## Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶ Run Application

```bash
python app.py
```

Open:

```text
http://127.0.0.1:5000
```

---

# 🧠 Machine Learning Workflow

1. Load Training.csv and Testing.csv.
2. Remove unwanted columns.
3. Train Decision Tree.
4. Train Random Forest.
5. Compare accuracy.
6. Select best model.
7. Save model to:

```text
models/disease_model.pkl
```

---

# 📈 Modules

## Login Module

* User authentication
* Secure password verification

## Registration Module

* New account creation
* Email validation

## Dashboard

* Health assistant access
* Symptom prediction

## Chatbot

* AI health assistant
* Chat history

## Disease Prediction

* Symptom analysis
* Disease detection

## Profile

* Update user details

## Reports

* PDF generation

---

# 🔒 Security Features

* Password hashing
* Session authentication
* SQL injection protection
* Input validation
* Secure database access

---

# 🎤 Voice Support

* Browser speech recognition
* Microphone input
* Automatic text filling

---

# 📷 User Interface

* ChatGPT-inspired design
* Dark theme
* Responsive layout
* Modern dashboard
* Animated chatbot
* Glassmorphism effects

---

# 📊 Future Enhancements

* Deep Learning integration
* Hugging Face medical chatbot
* Appointment booking
* Doctor recommendations
* Email reports
* Mobile application
* Cloud deployment

---

# ⚠ Disclaimer

This application is developed for educational purposes only.

The disease predictions and health recommendations are not intended to replace professional medical advice, diagnosis, or treatment.

Always consult qualified healthcare professionals for medical concerns.

---

# 🎓 Academic Information

**Project Title:**
AI Health Symptom Checker

**Project Type:**
 Major Project

**Domain:**
Artificial Intelligence and Healthcare

---

# 👨‍💻 Developed By

**Gayatri Chebolu**

B.Tech – Computer Science and Artificial Intelligence(CAI)

Artificial Intelligence and Machine Learning Enthusiast

---

# ⭐ Support

If you like this project:

* Star the repository ⭐
* Fork the project 🍴
* Share with others 🚀

---

## Thank You

AI Health Symptom Checker helps users understand symptoms and encourages informed healthcare decisions through AI and Machine Learning.
