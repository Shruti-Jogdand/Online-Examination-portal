#  Online Examination Portal with Analytics Dashboard

##  Project Overview

The **Online Examination Portal** is a web-based application developed using **Python, Flask, SQLite, HTML, CSS, Bootstrap and Power BI**. It enables users to register, log in, take an online multiple-choice examination, and instantly view their performance.

The application stores examination results in a **SQLite database**, exports them to **CSV format**, and visualizes key performance metrics through a **Power BI Dashboard**. A dedicated **"View Analytics Dashboard"** button on the home page allows users to access the dashboard preview directly from the portal.

---

# Features

* User Registration
* Secure Login Authentication
* Multiple Choice Online Examination
* Automatic Score Calculation
* Percentage & Pass/Fail Status
* Result Storage in SQLite Database
* CSV Export of Results
* Interactive Power BI Dashboard
* View Analytics Dashboard from Home Page
* Responsive Bootstrap User Interface

---

# Technologies Used

## Frontend

* HTML5
* CSS3
* Bootstrap 5

## Backend

* Python
* Flask

## Database

* SQLite

## Data Visualization

* Power BI

---

# Project Structure

```text
Online Examination Portal/
│
├── app.py
├── questions.py
├── exam.db
├── create_results_table.py
├── export_results.py
├── results.csv
├── README.md
│
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── exam.html
│   └── result.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── images/
│       └── dashboard.jpg
│
└── Online_Examination_Dashboard.pbix
```

---

# Installation & Setup

## 1. Clone the Repository

```bash
git clone https://github.com/your-username/online-examination-portal.git
```

## 2. Open the Project Folder

```bash
cd online-examination-portal
```

## 3. Install Dependencies

```bash
pip install flask
```

(Optional)

```bash
pip install pandas
```

## 4. Run the Application

```bash
python app.py
```

---

# Access the Application

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

---

# Database Setup

Create the results table:

```bash
python create_results_table.py
```

Expected Output:

```text
Results Table Created
```

---

# Export Results to CSV

Run:

```bash
python export_results.py
```

Expected Output:

```text
CSV Exported Successfully
```

This generates:

```text
results.csv
```

which is used as the data source for the Power BI dashboard.

---

# Power BI Dashboard

The dashboard provides valuable insights into student performance.

### Dashboard Includes

* Total Exam Attempts
* Average Score
* Highest Score
* Lowest Score
* Pass vs Fail Analysis
* Score Distribution
* Percentage Analysis
* Overall Performance Insights

Users can access the dashboard preview directly through the **"View Analytics Dashboard"** button available on the application's home page.

---

#  Project Workflow

```text
User Registration
        │
        ▼
User Login
        │
        ▼
Attempt Online Examination
        │
        ▼
Submit Exam
        │
        ▼
Automatic Score Calculation
        │
        ▼
Store Results in SQLite Database
        │
        ▼
Export Results to CSV
        │
        ▼
Power BI Data Visualization
        │
        ▼
Analytics Dashboard
```

---

# Learning Outcomes

This project demonstrates practical experience with:

* Flask Routing
* Session Management
* SQLite Database Operations
* User Authentication
* CRUD Operations
* CSV Data Export
* Power BI Dashboard Development
* Data Visualization
* Bootstrap UI Development
* End-to-End Project Integration

---

# Future Enhancements

* Admin Dashboard
* Timer-Based Examinations
* Random Question Generation
* Password Encryption
* Student Performance History
* Leaderboard
* Real-Time Power BI Integration
* Online Cloud Deployment

---

# Author

**Shruti Jogdand**

Aspiring Data Analyst | Python | SQL | Power BI | Flask

---

# Project Summary

The Online Examination Portal combines **web development** and **data analytics** into a single project. It provides an end-to-end examination system with user authentication, automated evaluation, database management, CSV export and Power BI-based analytics, making it an excellent portfolio project for **Data Analyst, Python Developer, Business Intelligence and Full Stack Internship roles**.
