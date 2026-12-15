DevSecOps Lab
About the Project

DevSecOps Lab is a Python Flask-based web application designed to demonstrate the integration of automated security testing into a CI/CD pipeline using GitHub Actions.

The project integrates multiple security tools to identify vulnerabilities, exposed secrets, and configuration issues.

Technologies Used

Python 3.11
Flask
SQLite
Docker
GitHub Actions
Security Tools


Tool	Purpose
Bandit	Python code security analysis
Trivy	Dependency and configuration scanning
Gitleaks	Secret detection
OWASP ZAP	Web application security testing
CI/CD Pipeline

GitHub Actions automatically runs security scans when code is pushed to the repository or a pull request is created.

The pipeline includes:

Static Application Security Testing (SAST)
Dependency vulnerability scanning
Secret detection
Dynamic Application Security Testing (DAST)
Project Structure


text
devsecops-lab/
├── .github/
│   └── workflows/
│       ├── bandit.yml
│       ├── trivy.yml
│       ├── gitleaks.yml
│       └── zap.yml
├── app.py
├── requirements.txt
├── Dockerfile
└── README.md
Security Results

All four security workflows have completed successfully in GitHub Actions.

Project Goal

The main goal of this project is to demonstrate how security testing can be integrated into the software development lifecycle through automated DevSecOps practices.
