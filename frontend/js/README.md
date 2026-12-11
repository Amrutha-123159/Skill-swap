# SkillSwap – Student Skill Exchange Platform

## 1. Project Overview

SkillSwap is a full-stack web application developed to encourage peer-to-peer learning among university students.

The platform allows students to share their skills, discover skills offered by other students, and exchange knowledge through learning requests.

Students can create accounts, manage their profiles, add skills, search for skills, and send or receive exchange requests.

## 2. Problem Statement

Many university students have different technical and non-technical skills but do not have a common platform to share their knowledge and learn from one another.

SkillSwap addresses this problem by providing a centralized platform where students can connect and exchange skills without depending on paid courses or external learning platforms.

## 3. Project Objectives

- To encourage peer-to-peer learning among students.
- To provide a platform for sharing different skills.
- To help students discover new learning opportunities.
- To connect students who want to teach and learn.
- To manage skill exchange requests efficiently.
- To maintain student profiles and skill information.

## 4. Main Features

### Student Registration
Students can create a new account using their name, email address, and password.

### Student Login
Registered students can log in using their email and password.

### Dashboard
Students can access the main features of SkillSwap through a dashboard.

### Add Skills
Students can add skills they are interested in teaching, including category, level, and description.

### View and Delete Skills
Students can view available skills and delete their own added skills.

### Search and Filter
Students can search for skills by name and filter them using category and skill level.

### Skill Exchange Requests
Students can send requests to other students to learn their skills.

### Accept and Reject Requests
Skill owners can view received requests and accept or reject them.

### Student Profile
Students can update their personal information, department, section, short bio, skills they can teach, and skills they want to learn.

### Logout and Login Protection
Students can log out of their accounts. Protected pages redirect users to the login page when no logged-in user is found.

## 5. Technologies Used

### Frontend
- HTML5
- CSS3
- JavaScript

### Backend
- Python
- Flask
- Flask-CORS

### Database
- SQLite

### Development Tools
- Visual Studio Code
- Python
- Web Browser
- VS Code Live Server

## 6. System Architecture

The application follows a simple three-layer architecture:

1. **Presentation Layer:** HTML, CSS, and JavaScript provide the user interface.
2. **Application Layer:** Python Flask handles requests and application logic.
3. **Database Layer:** SQLite stores student accounts, skills, profiles, and exchange requests.

The frontend communicates with the Flask backend using HTTP requests and JSON data.

## 7. Project Folder Structure

```text
SkillSwap/
│
├── README.md
│
├── frontend/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── reset-password.html
│   ├── profile.html
│   ├── skills.html
│   ├── search.html
│   ├── requests.html
│   │
│   ├── css/
│   │   └── style.css
│   │
│   └── js/
│       └── app.js
│
└── backend/
    ├── app.py
    └── skillswap.db
```

## 8. Database Design

The project uses SQLite to store application data.

### Users Table
Stores student account information.

- id
- name
- email
- password

### Skills Table
Stores skills added by students.

- id
- skill_name
- description
- category
- level
- user_id

### Exchange Requests Table
Stores requests sent by students.

- id
- skill_id
- requester_id
- status

### Profiles Table
Stores additional student profile information.

- id
- user_id
- department
- section
- bio
- teach
- learn

## 9. Installation and Execution

### Step 1: Install Python

Install Python on your computer and verify the installation:

```bash
python --version
```

### Step 2: Install Required Packages

Open the terminal and run:

```bash
pip install flask flask-cors
```

### Step 3: Start the Backend

Open the terminal inside the `backend` folder.

Run:

```bash
python app.py
```

The Flask backend will run at:

```text
http://127.0.0.1:5000
```

Keep the backend terminal running.

### Step 4: Start the Frontend

Open the `frontend` folder in Visual Studio Code.

Right-click `index.html` and select **Open with Live Server**.

The SkillSwap application will open in your browser.

## 10. Testing

The following functionalities were tested:

| Test Case | Expected Result |
|---|---|
| Student registration | Account created |
| Valid login | Dashboard opens |
| Invalid password | Error message displayed |
| Add skill | Skill saved |
| View skills | Available skills displayed |
| Delete own skill | Skill deleted |
| Search skill | Matching skills displayed |
| Filter skills | Matching category and level displayed |
| Send request | Request submitted |
| Accept request | Request status updated |
| Reject request | Request status updated |
| Update profile | Profile saved |
| Logout | User logged out |
| Access dashboard after logout | Redirected to login |

## 11. Advantages

- Encourages collaborative learning.
- Helps students share their knowledge.
- Provides easy access to different skills.
- Supports student interaction.
- Offers a simple and user-friendly interface.
- Uses a lightweight SQLite database.

## 12. Future Enhancements

- Real-time student chat.
- Student ratings and feedback.
- Email notifications.
- Admin dashboard.
- More advanced search options.
- Improved authentication and security.
- Online meeting and learning session scheduling.

## 13. Conclusion

SkillSwap provides a platform for university students to share their knowledge and learn new skills from one another.

The application combines frontend technologies, a Python Flask backend, and an SQLite database to provide features such as registration, login, skill management, search, exchange requests, and profile management.

This project demonstrates the practical implementation of full-stack web development and database management.

## 14. Developed By

**Name:** Oguboyina Amrutha Varshini

**Project Title:** SkillSwap – Student Skill Exchange Platform

**Project Category:** Full Stack Web-Based Application
