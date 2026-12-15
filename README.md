DevSecOps Lab
Project Overview

This project demonstrates a basic DevSecOps pipeline by integrating automated security scanning tools into a Python Flask application using GitHub Actions.

The goal is to identify security vulnerabilities in source code, dependencies, Docker configurations, and web applications.

Technologies Used

Python
Flask
SQLite
Docker
GitHub Actions
Security Tools


Tool	Purpose
Bandit	Python code security analysis
Gitleaks	Secret detection
Trivy	Dependency and container security scanning
OWASP ZAP	Web application security testing
Project Structure


text
devsecops-lab/
├── .github/
│   └── workflows/
│       ├── bandit.yml
│       ├── gitleaks.yml
│       ├── trivy.yml
│       └── zap.yml
├── app.py
├── Dockerfile
├── requirements.txt
└── README.md
Automated Security Pipeline

GitHub Actions automatically runs security scans when changes are pushed to the repository or a pull request is created.

Scan Results

The security workflows have been executed successfully.

Bandit: Completed
Gitleaks: Completed
Trivy: Completed
OWASP ZAP: Completed
Note: Successful workflow execution does not necessarily mean that the application is completely vulnerability-free.

Learning Objectives

Understanding DevSecOps principles
Integrating security tools into CI/CD pipelines
Automating security testing
Identifying application and dependency vulnerabilities
Author

DevSecOps Lab – Learning Project
