# 💙 Digital Diary Tracker – Personal Expense Management System

## 📌 Project Overview
The Digital Diary Tracker is a Python-based desktop application developed using *Tkinter* and *SQLite*.  
It helps users securely manage their daily income and expenses, view weekly and monthly summaries, analyze spending patterns, and export data for future reference.

This project was developed as part of an *internship mini-project* to gain hands-on experience in GUI development, database handling, and data visualization.

---

## 🎯 Objectives
- Provide a simple and attractive digital diary interface  
- Enable secure user login and registration  
- Allow daily income and expense tracking with notes  
- Display weekly and monthly summaries  
- Export financial data to CSV files  
- Maintain user data securely using a database  

---

## 🛠 Technologies Used
- *Programming Language:* Python 3  
- *GUI Framework:* Tkinter, ttk  
- *Database:* SQLite3  
- *Charts & Visualization:* Matplotlib  
- *Data Export:* CSV  
- *Date Handling:* datetime, calendar  

---

## 📂 Project Structure

Digital-Diary-Tracker/ │ ├── tracker.py          # Main application (UI & logic) ├── database.py         # Database operations ├── diary_tracker.db    # SQLite database (auto-created) ├── README.md           # Project documentation

---

## ✨ Features

### 🔐 Login & Signup
- Secure user authentication  
- New user registration  
- User-specific data storage  

### 🏠 Home Dashboard
- Daily Entry  
- Weekly Planner  
- Monthly Planner  
- Expense Tracker  

### 📝 Daily Entry
- Date (auto-filled)  
- Type (Income / Expense)  
- Category  
- Amount  
- Notes  

### 📅 Weekly Planner
- Read-only weekly summary (Mon–Sun)  
- Expenses grouped by day  

### 🗓 Monthly Planner
- Calendar-based monthly view  
- Day-wise expense display  

### 📊 Expense Tracker
- View all income and expenses  
- Edit and delete entries  
- Scrollable expense list  

### 📈 Charts & Visualization
- Weekly income vs expense pie chart  
- Monthly summary pie chart  
- Category-wise expense bar chart  
- Soft gray-themed charts (no bright red/green colors)

### 📤 CSV Export
- Export all records  
- Export by selected date range  

---

## 🗄 Database Design

### Users Table
| Column   | Type |
|--------|------|
| id | INTEGER (Primary Key) |
| username | TEXT |
| password | TEXT (hashed) |

### Entries Table
| Column | Type |
|------|------|
| id | INTEGER (Primary Key) |
| user_id | INTEGER (Foreign Key) |
| date | TEXT (YYYY-MM-DD) |
| type | TEXT |
| category | TEXT |
| amount | REAL |
| note | TEXT |

---

## ▶ How to Run the Project
1. Install Python 3.8 or above  
2. Install required library:

pip install matplotlib

3. Run the application:

python tracker.py

---

## 🎓 Learning Outcomes
- Python GUI development using Tkinter  
- SQLite database handling  
- CRUD operations  
- Data visualization with Matplotlib  
- Real-world project structure  

---

## 🚀 Future Enhancements
- Password encryption  
- Cloud database integration  
- Mobile application version  
- Advanced analytics and reports  

---

## 👩‍💻 Developed By
*Kaavya Karthick*  
Internship Project – Python Desktop Application

---

## 📌 Note
This is a desktop-based application developed for learning and internship purposes.
