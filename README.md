University Management System

Overview
A database-driven web application developed using Python, Flask and Oracle SQL for managing, retrieving and analysing university records through a centralized web interface. The project demonstrates relational database design, backend development, parameterized SQL queries, statistical analysis and web-based data visualization.

Features
• Student and faculty record search
• Case-insensitive name-based searching
• Department management
• Course information and credit analysis
• Examination result analysis
• Grade and minimum marks filtering
• Hostel capacity analysis
• Ascending and descending record sorting
• Statistical summaries and analytics
• Parameterized SQL queries using bind variables
• Database exception handling

Analytics
• Students: Total students and gender distribution
• Faculty: Average, maximum, minimum and total salary
• Departments: Total departments
• Courses: Total courses, average and maximum credits
• Results: Average marks, highest and lowest marks, grade distribution
• Hostels: Total hostels, combined and average capacity

Tech Stack
• Backend: Python, Flask
• Database: Oracle SQL
• Database Connectivity: python-oracledb (Thin Mode)
• Frontend: HTML, CSS
• Configuration: python-dotenv
• Version Control: Git and GitHub

Database Schema
The Oracle database consists of 10 tables:
• UNIVERSITY: University information
• DEPARTMENT: Academic departments
• FACULTY: Faculty information and salaries
• STUDENT: Student records
• COURSE: Course information and credits
• CLASSROOM: Classroom capacity
• EXAM: Examination schedules
• RESULT: Grades and marks
• LIBRARY: Book information
• HOSTEL: Hostel information and capacity
The schema uses automatically generated primary keys, data type constraints and sample records.

Project Structure
university-management-system/
static/
style.css
templates/
analytics.html
index.html
records.html
app.py
database.sql
requirements.txt
.env.example
.gitignore
README.md

Installation and Setup

1. Clone the repository
   git clone github.com
   cd university-management-system
2. Install dependencies
   pip install -r requirements.txt
3. Configure Oracle Database
   Install Oracle Database and create a dedicated project database user with the necessary permissions. Execute database.sql using SQL\*Plus or Oracle SQL Developer in script mode.
   Warning: The initialization script drops existing tables with the same project table names before recreating them. Execute it only in a dedicated project schema.
4. Configure environment variables
   Create a .env file using .env.example as a reference.
   DB_USER=your_username
   DB_PASSWORD=your_password
   DB_DSN=localhost:1521/XEPDB1
   Adjust the database service name, hostname and port according to your Oracle installation.
5. Run the application
   python app.py
   Open the application at: http://127.0.0.1:5000

Learning Outcomes
• Oracle SQL database design
• Database connectivity using Python
• Flask routing and template rendering
• SQL aggregation and statistical reporting
• Dynamic filtering and sorting
• Parameterized queries
• Secure credential configuration

Future Enhancements
• Record creation, modification and deletion through the web interface
• Foreign key relationships between database tables
• User authentication and role-based access
• Additional academic performance analytics

Author
Sarthak Debnath
B.Tech Computer Science and Engineering (Data Science)
VIT Chennai
