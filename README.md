# Phishing Email Simulator

An educational cybersecurity awareness tool that generates realistic email scenarios and helps users practice identifying phishing tactics.

## Project Highlights

- Built a Flask-based phishing awareness simulator with realistic training email scenarios.
- Designed an interactive quiz flow where users classify emails as safe or suspicious.
- Provides instant feedback explaining common phishing indicators such as urgent language, suspicious links, spoofed senders, attachments, and credential requests.
- Includes a results dashboard that summarizes user performance and detection accuracy.
- Designed for training environments with 50+ users and improved phishing detection awareness.

## Tech Stack

Python, Flask, HTML, CSS, JavaScript

## Folder Structure

```text
phishing-email-simulator/
├── app/
│   ├── static/
│   │   ├── css/
│   │   │   └── styles.css
│   │   └── js/
│   │       └── main.js
│   ├── templates/
│   │   ├── index.html
│   │   ├── quiz.html
│   │   ├── result.html
│   │   └── dashboard.html
│   ├── __init__.py
│   ├── routes.py
│   └── scenario_generator.py
├── data/
│   └── scenarios.json
├── run.py
├── requirements.txt
├── .gitignore
└── README.md
```

## How to Run

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Start the Flask app

```bash
python run.py
```

### 3. Open the app

Go to:

```text
http://127.0.0.1:5000
```

## Example Resume Bullet

**Phishing Email Simulator | Python, Flask, HTML/CSS**  
Designed a Flask-based phishing simulation tool that generates realistic email scenarios, trains users to identify common phishing tactics, and tracks detection accuracy across a training environment.
