# 📄 Smart Resume Analyzer

## 🚀 Overview

Smart Resume Analyzer is a Python-based web application that analyzes resumes against a job description. It extracts text from a PDF resume, identifies technical skills, compares them with the required skills from a job description, and calculates an ATS (Applicant Tracking System) score.

This project is built using **Python** and **Streamlit** and is suitable for beginners learning Python, file handling, and web application development.

---

## ✨ Features

* 📂 Upload Resume (PDF)
* 📄 Extract text from PDF
* 🔍 Detect technical skills
* 📝 Paste Job Description
* ✅ Compare resume skills with job requirements
* 📊 Calculate ATS Score
* 🎯 Display matched skills

---

## 🛠️ Technologies Used

* Python
* Streamlit
* PyPDF2

---

## 📁 Project Structure

```
Smart-Resume-Analyzer/
│
├── app.py
├── resume_parser.py
├── skill_match.py
├── compare.py
├── skills.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/Venumohan004/Smart-Resume-Analyzer.git
```

### 2. Open the project

```bash
cd Smart-Resume-Analyzer
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

Linux / macOS:

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python -m streamlit run app.py
```

---

## 📖 How to Use

1. Launch the application.
2. Upload a resume in PDF format.
3. Wait for the resume text to be extracted.
4. View the detected skills.
5. Paste a job description.
6. Click Analyze (or wait for the app to update automatically).
7. View the matched skills and ATS score.

---

## 📊 Example Output

```
Resume Uploaded Successfully!

Skills Found
✔ Python
✔ SQL
✔ Git
✔ HTML

Matched Skills
✔ Python
✔ SQL
✔ Git

ATS Score
75%
```

---

## 🔮 Future Improvements

* Detect missing skills
* Better ATS scoring algorithm
* Email and phone number extraction
* LinkedIn and GitHub profile detection
* Experience calculation
* Education extraction
* Download analysis report as PDF
* Interactive charts and graphs
* AI-powered resume improvement suggestions

---

## 🤝 Contributing

Contributions are welcome. Feel free to fork this repository, improve the project, and submit a pull request.

---

## 📜 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**P. Venumohan**

B.Tech – Computer Science and Engineering [Data Science]

Python | SQL | Data Analysis | Streamlit | GitHub
