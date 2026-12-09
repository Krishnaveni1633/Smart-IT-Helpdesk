# 🎫 Smart IT Help Desk

A Python-based IT Support Ticket Management System built using Streamlit and SQLite.

This application helps manage IT support requests by allowing users to submit technical issues and support agents to track, update, and resolve tickets through an interactive dashboard.

## 🚀 Features

- **Ticket Submission:** Submit IT support requests with customer details, issue category, priority, and description.
- **Email Validation:** Validate customer email addresses before submitting tickets.
- **Agent Dashboard:** Monitor all submitted support tickets.
- **Ticket Management:** Update ticket status and delete tickets.
- **Search and Filtering:** Search tickets by ID, customer name, or email and filter by status and priority.
- **Dashboard Statistics:** View total, open, in-progress, and resolved tickets.
- **Knowledge Base:** Access troubleshooting steps for common IT problems.
- **Agent Authentication:** Login and logout functionality for support agents.

## 🛠️ Technologies Used

- Python
- Streamlit
- SQLite
- Pandas
- Regular Expressions (Regex)
- Git and GitHub
- Visual Studio Code

## 📁 Project Structure

```text
Smart-IT-Helpdesk/
│
├── app.py
├── database.py
├── requirements.txt
├── README.md
│
├── database/
│   └── helpdesk.db
│
├── screenshots/
│
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd Smart-IT-Helpdesk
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

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🔐 Demo Login Credentials

Username: `agent`

Password: `helpdesk123`

**Note:** These are demonstration credentials. The current authentication implementation is not intended for production use.

## 🗄️ Database

SQLite is used to store support ticket information, including:

- Ticket ID
- Customer name
- Email address
- Issue category
- Priority
- Problem description
- Ticket status

## 🎯 Project Objective

The objective of this project is to demonstrate a basic IT support workflow, including ticket creation, issue tracking, troubleshooting assistance, and ticket resolution.

## 👨‍💻 Developed By

Krishanveni P

Computer Science and Engineering