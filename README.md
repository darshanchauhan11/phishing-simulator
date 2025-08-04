# 🎣 Phishing Simulator

A Python-based phishing simulation tool built for ethical hacking and cybersecurity awareness training. This project is designed to demonstrate how phishing attacks are executed and how users can be trained to identify them — **for educational use only**.

---

## 🚀 Features

- Customizable fake login pages (HTML/CSS)
- Email spoofing with embedded phishing links
- URL redirection to capture credentials (locally)
- Flask-based backend for handling victim input
- Logging and IP tracking for simulation review
- Ethical & permission-based use only ✅

---

## 🛠️ Tech Stack

- **Python 3**
- **Flask**
- **HTML/CSS (Jinja templates)**
- **smtplib** for sending phishing simulation emails
- **ngrok** (optional) for public link exposure

---

## 📦 Installation

```bash
git clone https://github.com/darshanchauhan11/phishing-simulator.git
cd phishing-simulator
pip install -r requirements.txt
▶️ Running the Simulation
bash
Copy
Edit
python mailer.py     # Sends the phishing email with a link
python app.py        # Starts the Flask web server
The phishing page will be hosted locally at http://127.0.0.1:5000

To send externally, use a tool like ngrok:

bash
Copy
Edit
ngrok http 5000
📁 Project Structure
php
Copy
Edit
phishing-simulator/
├── mailer.py              # Email sender script
├── app.py                 # Flask server
├── requirements.txt
├── templates/
│   └── login.html         # Fake login page template
├── static/
│   └── style.css          # Optional CSS styling
└── logs/                  # Captured credentials (if enabled)
⚠️ Disclaimer
This tool is intended only for:

Ethical hacking demonstrations

Cybersecurity student projects

Awareness training with consent

Never use this on real targets without explicit permission.

👨‍💻 Author
Darshan Chauhan
GitHub
