"""
app.py : University Management System (Flask + Oracle, python-oracledb Thin mode)
Run with:  python app.py
"""

from flask import Flask, render_template, request
import oracledb
import os
from dotenv import load_dotenv

load_dotenv()

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_DSN = os.getenv("DB_DSN")    
# ============================================================

app = Flask(__name__)


def get_connection():
    """Open a connection to Oracle.
    python-oracledb uses 'Thin' mode by default, so no Oracle Client is needed."""
    return oracledb.connect(user=DB_USER, password=DB_PASSWORD, dsn=DB_DSN)


@app.route("/", methods=["GET", "POST"])
def index():
    # Default values used when the page is first opened
    search_type = "Students"
    search_text = ""
    searched = False
    columns = []
    rows = []
    metrics = []
    error = None

    if request.method == "POST":
        searched = True
        search_type = request.form.get("search_type", "Students")
        search_text = request.form.get("search_text", "").strip()

        # The % signs make it a "contains" search. A blank box matches everything.
        search_term = "%" + search_text + "%"

        
        if search_type == "Faculty":
            data_sql = """
                SELECT Fid AS "Faculty ID",
                       Fname AS "Name",
                       Designation AS "Designation",
                       TO_CHAR(Salary, 'FM999,999,990.00') AS "Salary (Rs)"
                FROM FACULTY
                WHERE UPPER(Fname) LIKE UPPER(:search_term)
                ORDER BY Salary DESC, Fname
            """
            stats_sql = """
                SELECT COUNT(*), AVG(Salary), MAX(Salary), MIN(Salary), SUM(Salary)
                FROM FACULTY
                WHERE UPPER(Fname) LIKE UPPER(:search_term)
            """
        else:
            search_type = "Students"
            data_sql = """
                SELECT Sid AS "Student ID",
                       Sname AS "Name",
                       TO_CHAR(DOB, 'DD-Mon-YYYY') AS "Date of Birth",
                       Gender AS "Gender",
                       Address AS "Address"
                FROM STUDENT
                WHERE UPPER(Sname) LIKE UPPER(:search_term)
                ORDER BY Sname
            """
            stats_sql = """
                SELECT COUNT(*),
                       SUM(CASE WHEN Gender = 'Male' THEN 1 ELSE 0 END),
                       SUM(CASE WHEN Gender = 'Female' THEN 1 ELSE 0 END)
                FROM STUDENT
                WHERE UPPER(Sname) LIKE UPPER(:search_term)
            """

        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:

                    # Query 1: the matching records for the table
                    cursor.execute(data_sql, {"search_term": search_term})
                    columns = [col[0] for col in cursor.description]
                    rows = cursor.fetchall()

                    # Query 2: aggregate statistics (COUNT, AVG, MAX, MIN, SUM)
                    cursor.execute(stats_sql, {"search_term": search_term})
                    stats = cursor.fetchone()

            # Turn the statistics into simple text lines for the page
            if search_type == "Faculty":
                total, avg_sal, max_sal, min_sal, sum_sal = stats
                metrics = [
                    ("Total Records Found", total),
                    ("Average Salary", "Rs {:,.2f}".format(avg_sal or 0)),
                    ("Highest Salary", "Rs {:,.2f}".format(max_sal or 0)),
                    ("Lowest Salary", "Rs {:,.2f}".format(min_sal or 0)),
                    ("Total Salary Expense", "Rs {:,.2f}".format(sum_sal or 0)),
                ]
            else:
                total, males, females = stats
                metrics = [
                    ("Total Records Found", total),
                    ("Male Students", males or 0),
                    ("Female Students", females or 0),
                ]

        except oracledb.Error as e:
            # Show the problem on the web page instead of crashing
            error = str(e)

    return render_template(
        "index.html",
        search_type=search_type,
        search_text=search_text,
        searched=searched,
        columns=columns,
        rows=rows,
        metrics=metrics,
        error=error,
    )

@app.route("/analytics")
def analytics():
    error = None
    total_students = 0
    total_faculty = 0
    gender_labels = []
    gender_counts = []
    avg_salary = 0
    max_salary = 0
    min_salary = 0
    total_salary = 0
    faculty_names = []
    faculty_salaries = []

    try:
        with get_connection() as connection:
            with connection.cursor() as cursor:

                cursor.execute("SELECT COUNT(*) FROM STUDENT")
                total_students = cursor.fetchone()[0]

                cursor.execute("SELECT COUNT(*) FROM FACULTY")
                total_faculty = cursor.fetchone()[0]

                cursor.execute("""
                    SELECT Gender, COUNT(*)
                    FROM STUDENT
                    GROUP BY Gender
                    ORDER BY Gender
                """)
                gender_data = cursor.fetchall()

                for gender, count in gender_data:
                    gender_labels.append(gender or "Unspecified")
                    gender_counts.append(count)

                cursor.execute("""
                    SELECT AVG(Salary), MAX(Salary),
                           MIN(Salary), SUM(Salary)
                    FROM FACULTY
                """)
                salary_stats = cursor.fetchone()

                avg_salary = float(salary_stats[0] or 0)
                max_salary = float(salary_stats[1] or 0)
                min_salary = float(salary_stats[2] or 0)
                total_salary = float(salary_stats[3] or 0)

                cursor.execute("""
                    SELECT Fname, Salary
                    FROM FACULTY
                    ORDER BY Salary DESC, Fname
                """)
                faculty_data = cursor.fetchall()

                for name, salary in faculty_data:
                    faculty_names.append(name)
                    faculty_salaries.append(float(salary or 0))

    except oracledb.Error as e:
        error = str(e)

    return render_template(
        "analytics.html",
        error=error,
        total_students=total_students,
        total_faculty=total_faculty,
        gender_labels=gender_labels,
        gender_counts=gender_counts,
        avg_salary=avg_salary,
        max_salary=max_salary,
        min_salary=min_salary,
        total_salary=total_salary,
        faculty_names=faculty_names,
        faculty_salaries=faculty_salaries
    )


@app.route("/records/<table_name>")
def view_records(table_name):
    table_configs = {
        "departments": {
            "title": "Department Management",
            "sql": """
                SELECT Dept_Id AS "Department ID",
                       Dept_Name AS "Department Name"
                FROM DEPARTMENT
            """,
            "search_column": "Dept_Name",
            "sort_options": {
                "name": "Dept_Name",
                "id": "Dept_Id"
            },
            "default_sort": "name"
        },
        "courses": {
            "title": "Course Management",
            "sql": """
                SELECT Course_Id AS "Course ID",
                       Course_Name AS "Course Name",
                       Credits AS "Credits"
                FROM COURSE
            """,
            "search_column": "Course_Name",
            "sort_options": {
                "name": "Course_Name",
                "credits": "Credits",
                "id": "Course_Id"
            },
            "default_sort": "name"
        },
        "results": {
            "title": "Result Analytics",
            "sql": """
                SELECT Result_Id AS "Result ID",
                       Grade AS "Grade",
                       Marks AS "Marks"
                FROM RESULT
            """,
            "search_column": None,
            "sort_options": {
                "marks": "Marks",
                "grade": "Grade",
                "id": "Result_Id"
            },
            "default_sort": "marks"
        },
        "hostels": {
            "title": "Hostel Management",
            "sql": """
                SELECT Hostel_Id AS "Hostel ID",
                       Hostel_Name AS "Hostel Name",
                       Capacity AS "Capacity"
                FROM HOSTEL
            """,
            "search_column": "Hostel_Name",
            "sort_options": {
                "name": "Hostel_Name",
                "capacity": "Capacity",
                "id": "Hostel_Id"
            },
            "default_sort": "capacity"
        }
    }

    if table_name not in table_configs:
        return "Page not found", 404

    config = table_configs[table_name]

    search_text = request.args.get("search", "").strip()
    sort_by = request.args.get("sort", config["default_sort"])
    sort_column = config["sort_options"].get(
        sort_by, config["sort_options"][config["default_sort"]]
    )
    direction = request.args.get("direction", "asc").lower()

    if direction not in ("asc", "desc"):
        direction = "asc"

    grade_filter = request.args.get("grade", "").strip()
    min_marks_text = request.args.get("min_marks", "").strip()

    error = None
    columns = []
    rows = []
    metrics = []
    chart_labels = []
    chart_values = []
    chart_title = ""
    chart_type = "bar"

    try:
        with get_connection() as connection:
            with connection.cursor() as cursor:

                # Build filters using bind variables.
                conditions = []
                params = {}

                if config["search_column"] and search_text:
                    conditions.append(
                        "UPPER(" + config["search_column"] +
                        ") LIKE UPPER(:search_term)"
                    )
                    params["search_term"] = "%" + search_text + "%"

                if table_name == "results":
                    if grade_filter:
                        conditions.append("Grade = :grade")
                        params["grade"] = grade_filter

                    if min_marks_text:
                        try:
                            min_marks = float(min_marks_text)
                            if not 0 <= min_marks <= 100:
                                raise ValueError
                            conditions.append("Marks >= :min_marks")
                            params["min_marks"] = min_marks
                        except ValueError:
                            error = "Minimum marks must be a number from 0 to 100."

                if error:
                    return render_template(
                        "records.html",
                        table_name=table_name,
                        title=config["title"],
                        columns=[],
                        rows=[],
                        metrics=[],
                        search_text=search_text,
                        sort_by=sort_by,
                        direction=direction,
                        grade_filter=grade_filter,
                        min_marks=min_marks_text,
                        chart_labels=[],
                        chart_values=[],
                        chart_title="",
                        chart_type="bar",
                        error=error
                    )

                where_clause = ""
                if conditions:
                    where_clause = " WHERE " + " AND ".join(conditions)

                order_direction = direction.upper()

                # Main table query: projection, filtering and sorting.
                data_sql = (
                    config["sql"]
                    + where_clause
                    + " ORDER BY " + sort_column + " " + order_direction
                )

                cursor.execute(data_sql, params)
                columns = [column[0] for column in cursor.description]
                rows = cursor.fetchall()

                # Summary metrics and charts use aggregate SQL queries.
                if table_name == "departments":
                    cursor.execute("SELECT COUNT(*) FROM DEPARTMENT")
                    total = cursor.fetchone()[0]
                    metrics = [("Total Departments", total)]

                elif table_name == "courses":
                    cursor.execute("""
                        SELECT COUNT(*), AVG(Credits), MAX(Credits)
                        FROM COURSE
                    """)
                    total, avg_credits, max_credits = cursor.fetchone()
                    metrics = [
                        ("Total Courses", total),
                        ("Average Credits", round(float(avg_credits or 0), 2)),
                        ("Highest Credit Value", max_credits or 0)
                    ]

                    cursor.execute("""
                        SELECT Course_Name, Credits
                        FROM COURSE
                        ORDER BY Credits DESC, Course_Name
                    """)
                    chart_data = cursor.fetchall()
                    chart_labels = [row[0] for row in chart_data]
                    chart_values = [float(row[1] or 0) for row in chart_data]
                    chart_title = "Credits by Course"

                elif table_name == "results":
                    cursor.execute("""
                        SELECT COUNT(*), AVG(Marks), MAX(Marks), MIN(Marks)
                        FROM RESULT
                    """)
                    total, average, highest, lowest = cursor.fetchone()
                    metrics = [
                        ("Total Results", total),
                        ("Average Marks", round(float(average or 0), 2)),
                        ("Highest Marks", highest or 0),
                        ("Lowest Marks", lowest or 0)
                    ]

                    cursor.execute("""
                        SELECT Grade, COUNT(*)
                        FROM RESULT
                        GROUP BY Grade
                        ORDER BY Grade
                    """)
                    chart_data = cursor.fetchall()
                    chart_labels = [
                        row[0] if row[0] is not None else "Unspecified"
                        for row in chart_data
                    ]
                    chart_values = [row[1] for row in chart_data]
                    chart_title = "Number of Results by Grade"
                    chart_type = "doughnut"

                elif table_name == "hostels":
                    cursor.execute("""
                        SELECT COUNT(*), SUM(Capacity), AVG(Capacity)
                        FROM HOSTEL
                    """)
                    total, total_capacity, avg_capacity = cursor.fetchone()
                    metrics = [
                        ("Total Hostels", total),
                        ("Combined Capacity", total_capacity or 0),
                        ("Average Capacity",
                         round(float(avg_capacity or 0), 2))
                    ]

                    cursor.execute("""
                        SELECT Hostel_Name, Capacity
                        FROM HOSTEL
                        ORDER BY Capacity DESC, Hostel_Name
                    """)
                    chart_data = cursor.fetchall()
                    chart_labels = [row[0] for row in chart_data]
                    chart_values = [float(row[1] or 0) for row in chart_data]
                    chart_title = "Capacity by Hostel"

    except oracledb.Error as e:
        error = str(e)

    return render_template(
        "records.html",
        table_name=table_name,
        title=config["title"],
        columns=columns,
        rows=rows,
        metrics=metrics,
        search_text=search_text,
        sort_by=sort_by,
        direction=direction,
        grade_filter=grade_filter,
        min_marks=min_marks_text,
        chart_labels=chart_labels,
        chart_values=chart_values,
        chart_title=chart_title,
        chart_type=chart_type,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=False)