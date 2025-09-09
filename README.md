# 🚀 AI-Powered Resume Analyzer  

<p align="center">
  <a href="http://Pranavvp2002.pythonanywhere.com" target="_blank">
    <img src="https://placehold.co/800x300/3F51B5/FFFFFF?text=AI+Powered+Resume+Analyzer+Live+Demo" alt="AI Resume Analyzer Live Demo">
  </a>
</p>

<p align="center">
  <a href="https://github.com/pranavvp00/AI-Powered-Resume-Analyzer/stargazers">
    <img src="https://img.shields.io/github/stars/pranavvp00/AI-Powered-Resume-Analyzer?style=social" alt="GitHub Stars">
  </a>
  <a href="https://github.com/pranavvp00/AI-Powered-Resume-Analyzer/fork">
    <img src="https://img.shields.io/github/forks/pranavvp00/AI-Powered-Resume-Analyzer?style=social" alt="GitHub Forks">
  </a>
  <a href="https://opensource.org/licenses/MIT">
    <img src="https://img.shields.io/badge/License-MIT-blue.svg" alt="MIT License">
  </a>
</p>

---

## 📌 Project Overview  
The **AI-Powered Resume Analyzer** is a full-stack web application designed to **streamline the hiring process**.  
It allows job seekers and recruiters to:  

✅ Upload a **resume (PDF/DOCX)**  
✅ Paste a **job description**  
✅ Get a **real-time match score** with **skill analysis**  

🔗 **[Live Demo](http://Pranavvp2002.pythonanywhere.com)**  

---

## ✨ Features  
- 📄 **Resume Parsing** – Extracts text from PDF/DOCX files  
- 🧑‍💻 **Skill Matching** – Compares resume skills with job description keywords  
- ⚡ **Real-Time Analysis** – Generates instant match score + detailed skill breakdown  
- 🎨 **Responsive Dashboard** – Clean, simple, and user-friendly  

---




## 🛠️ Technologies Used  
- **Backend:** Python, Django  
- **Text Processing:** pdfplumber, python-docx  
- **Data Analysis:** Keyword-based skill matching  
- **Frontend:** HTML, CSS, Django Templates  

---

## 🚀 Getting Started  

### ✅ Prerequisites  
- Python 3.x  
- Virtual Environment (recommended)  

```bash
# Create & activate a virtual environment
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate

📥 Installation
# Clone repository
git clone https://github.com/pranavvp00/AI-Powered-Resume-Analyzer.git
cd AI-Powered-Resume-Analyzer

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py makemigrations resume_app
python manage.py migrate

# Start server
python manage.py runserver

📂 Project Structure
AI-Powered-Resume-Analyzer/
├── resume_analyzer_project/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── resume_app/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── templates/
│   │   └── resume_app/
│   │       ├── home.html
│   │       └── results.html
├── assets/
│   ├── homepage.png
│   ├── analysis_results.png
├── manage.py
└── requirements.txt
