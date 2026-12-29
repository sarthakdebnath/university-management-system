
SET DEFINE OFF

-- ---------- 0. Drop old tables so this script can be re-run ----------
BEGIN
    FOR t IN (SELECT table_name FROM user_tables
              WHERE table_name IN ('UNIVERSITY','DEPARTMENT','FACULTY','STUDENT',
                                   'COURSE','CLASSROOM','EXAM','RESULT',
                                   'LIBRARY','HOSTEL'))
    LOOP
        EXECUTE IMMEDIATE 'DROP TABLE ' || t.table_name || ' CASCADE CONSTRAINTS PURGE';
    END LOOP;
END;
/

-- ---------- 1. Create the 10 tables ----------
CREATE TABLE UNIVERSITY (
    Univ_Id   NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    Uname     VARCHAR2(100) NOT NULL,
    Location  VARCHAR2(100)
);

CREATE TABLE DEPARTMENT (
    Dept_Id    NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    Dept_Name  VARCHAR2(100) NOT NULL
);

CREATE TABLE FACULTY (
    Fid          NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    Fname        VARCHAR2(100) NOT NULL,
    Designation  VARCHAR2(50),
    Salary       NUMBER(10,2)
);

CREATE TABLE STUDENT (
    Sid      NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    Sname    VARCHAR2(100) NOT NULL,
    DOB      DATE,
    Gender   VARCHAR2(10) CHECK (Gender IN ('Male','Female','Other')),
    Address  VARCHAR2(200)
);

CREATE TABLE COURSE (
    Course_Id    NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    Course_Name  VARCHAR2(100) NOT NULL,
    Credits      NUMBER(2)
);

CREATE TABLE CLASSROOM (
    Room_No   NUMBER GENERATED ALWAYS AS IDENTITY (START WITH 101) PRIMARY KEY,
    Capacity  NUMBER(4)
);

CREATE TABLE EXAM (
    Exam_Id    NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    Exam_Name  VARCHAR2(100) NOT NULL,
    Exam_Date  DATE
);

CREATE TABLE RESULT (
    Result_Id  NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    Grade      VARCHAR2(2),
    Marks      NUMBER(5,2)
);

CREATE TABLE LIBRARY (
    Book_Id  NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    Title    VARCHAR2(150) NOT NULL,
    Author   VARCHAR2(100)
);

CREATE TABLE HOSTEL (
    Hostel_Id    NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    Hostel_Name  VARCHAR2(100) NOT NULL,
    Capacity     NUMBER(4)
);

-- ---------- 2. Sample data: STUDENT  ----------
INSERT INTO STUDENT (Sname, DOB, Gender, Address) VALUES ('Arjun Kumar', DATE '2003-05-14', 'Male', '12 Anna Nagar, Chennai');
INSERT INTO STUDENT (Sname, DOB, Gender, Address) VALUES ('Priya Sharma', DATE '2002-11-23', 'Female', '45 RS Puram, Coimbatore');
INSERT INTO STUDENT (Sname, DOB, Gender, Address) VALUES ('Rahul Verma', DATE '2003-01-09', 'Male', '8 KK Nagar, Madurai');
INSERT INTO STUDENT (Sname, DOB, Gender, Address) VALUES ('Sneha Reddy', DATE '2004-03-30', 'Female', '23 Banjara Hills, Hyderabad');
INSERT INTO STUDENT (Sname, DOB, Gender, Address) VALUES ('Karthik Raja', DATE '2002-07-18', 'Male', '67 Srirangam, Trichy');
INSERT INTO STUDENT (Sname, DOB, Gender, Address) VALUES ('Ananya Iyer', DATE '2003-09-05', 'Female', '5 Indiranagar, Bengaluru');
INSERT INTO STUDENT (Sname, DOB, Gender, Address) VALUES ('Mohammed Faizal', DATE '2002-12-12', 'Male', '31 Fairlands, Salem');
INSERT INTO STUDENT (Sname, DOB, Gender, Address) VALUES ('Divya Menon', DATE '2004-02-27', 'Female', '19 MG Road, Kochi');
INSERT INTO STUDENT (Sname, DOB, Gender, Address) VALUES ('Vikram Singh', DATE '2003-06-21', 'Male', '102 Karol Bagh, Delhi');
INSERT INTO STUDENT (Sname, DOB, Gender, Address) VALUES ('Meera Nair', DATE '2003-08-15', 'Female', '14 Pattom, Thiruvananthapuram');

-- ---------- 3. Sample data: FACULTY  ----------
INSERT INTO FACULTY (Fname, Designation, Salary) VALUES ('Dr. Suresh Babu', 'Professor', 150000);
INSERT INTO FACULTY (Fname, Designation, Salary) VALUES ('Dr. Lakshmi Narayanan', 'Professor', 145000);
INSERT INTO FACULTY (Fname, Designation, Salary) VALUES ('Dr. Anita Desai', 'Associate Professor', 110000);
INSERT INTO FACULTY (Fname, Designation, Salary) VALUES ('Dr. Ramesh Kumar', 'Associate Professor', 105000);
INSERT INTO FACULTY (Fname, Designation, Salary) VALUES ('Ms. Kavitha Rao', 'Assistant Professor', 75000);
INSERT INTO FACULTY (Fname, Designation, Salary) VALUES ('Mr. Arun Prakash', 'Assistant Professor', 72000);
INSERT INTO FACULTY (Fname, Designation, Salary) VALUES ('Dr. Fatima Khan', 'Assistant Professor', 78000);
INSERT INTO FACULTY (Fname, Designation, Salary) VALUES ('Mr. Sanjay Patel', 'Lecturer', 55000);

-- ---------- 4. Sample data: ----------
INSERT INTO UNIVERSITY (Uname, Location) VALUES ('Greenfield University', 'Chennai, Tamil Nadu');
INSERT INTO UNIVERSITY (Uname, Location) VALUES ('Riverside Institute of Technology', 'Coimbatore, Tamil Nadu');

INSERT INTO DEPARTMENT (Dept_Name) VALUES ('Computer Science');
INSERT INTO DEPARTMENT (Dept_Name) VALUES ('Electronics and Communication');
INSERT INTO DEPARTMENT (Dept_Name) VALUES ('Mechanical Engineering');
INSERT INTO DEPARTMENT (Dept_Name) VALUES ('Mathematics');

INSERT INTO COURSE (Course_Name, Credits) VALUES ('Database Management Systems', 4);
INSERT INTO COURSE (Course_Name, Credits) VALUES ('Data Structures', 4);
INSERT INTO COURSE (Course_Name, Credits) VALUES ('Operating Systems', 3);
INSERT INTO COURSE (Course_Name, Credits) VALUES ('Computer Networks', 3);
INSERT INTO COURSE (Course_Name, Credits) VALUES ('Engineering Mathematics', 4);

INSERT INTO CLASSROOM (Capacity) VALUES (60);
INSERT INTO CLASSROOM (Capacity) VALUES (60);
INSERT INTO CLASSROOM (Capacity) VALUES (40);
INSERT INTO CLASSROOM (Capacity) VALUES (30);

INSERT INTO EXAM (Exam_Name, Exam_Date) VALUES ('Internal Test 1', DATE '2026-09-01');
INSERT INTO EXAM (Exam_Name, Exam_Date) VALUES ('Mid Semester Exam', DATE '2026-10-15');
INSERT INTO EXAM (Exam_Name, Exam_Date) VALUES ('End Semester Exam', DATE '2026-12-10');

INSERT INTO RESULT (Grade, Marks) VALUES ('A+', 95);
INSERT INTO RESULT (Grade, Marks) VALUES ('A', 88);
INSERT INTO RESULT (Grade, Marks) VALUES ('B+', 81);
INSERT INTO RESULT (Grade, Marks) VALUES ('B', 74);
INSERT INTO RESULT (Grade, Marks) VALUES ('C', 62);

INSERT INTO LIBRARY (Title, Author) VALUES ('Database System Concepts', 'Silberschatz');
INSERT INTO LIBRARY (Title, Author) VALUES ('Introduction to Algorithms', 'Cormen');
INSERT INTO LIBRARY (Title, Author) VALUES ('Operating System Concepts', 'Galvin');
INSERT INTO LIBRARY (Title, Author) VALUES ('Computer Networks', 'Tanenbaum');

INSERT INTO HOSTEL (Hostel_Name, Capacity) VALUES ('Kaveri Boys Hostel', 200);
INSERT INTO HOSTEL (Hostel_Name, Capacity) VALUES ('Ganga Girls Hostel', 180);
INSERT INTO HOSTEL (Hostel_Name, Capacity) VALUES ('Yamuna Girls Hostel', 150);

-- ---------- 5. Save the data  ----------
COMMIT;

-- ---------- 6. Quick check ----------
SELECT COUNT(*) AS total_students FROM STUDENT;
SELECT COUNT(*) AS total_faculty FROM FACULTY;