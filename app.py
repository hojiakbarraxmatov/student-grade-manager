from flask import Flask, redirect, render_template_string, request, url_for, jsonify

from grades import calculate_average, get_highest_grade, get_status, is_valid_grade, get_lowest_grade

app = Flask(__name__)

students = []
next_id = 1

TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Student Grade Manager</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; }
        table { border-collapse: collapse; margin-top: 20px; }
        th, td { border: 1px solid #999; padding: 6px 12px; text-align: left; }
        .error { color: red; }
        .passed { color: green; }
        .failed { color: red; }
    </style>
</head>
<body>
    <h1>Student Grade Manager</h1>

    {% if error %}
        <p class="error">{{ error }}</p>
    {% endif %}

    <form method="post" action="{{ url_for('add_student') }}">
        <input type="text" name="name" placeholder="Student name">
        <input type="text" name="grade" placeholder="Grade (0-100)">
        <button type="submit">Add</button>
    </form>

    <h2>Statistics</h2>
    <ul>
        <li>Registered students: {{ count }}</li>
        <li>Average grade: {{ "%.2f"|format(average) }}</li>
        <li>Highest grade: {{ highest }}</li>
        <li>Lowest grade: {{ lowest }}</li>
        <li>Top student: {{ top_student if top_student else "-" }}</li>
        <li>Passed: {{ passed }}</li>
        <li>Failed: {{ failed }}</li>
    </ul>

    <h2>Students</h2>
    {% if students %}
    <table>
        <tr><th>ID</th><th>Name</th><th>Grade</th><th>Status</th><th>Action</th></tr>
        {% for s in students %}
        <tr>
            <td>{{ s.id }}</td>
            <td>{{ s.name }}</td>
            <td>{{ s.grade }}</td>
            <td class="{{ s.status|lower }}">{{ s.status }}</td>
            <td>
                <form method="post" action="{{ url_for('delete_student', student_id=s.id) }}">
                    <button type="submit">Delete</button>
                </form>
            </td>
        </tr>
        {% endfor %}
    </table>
    {% else %}
    <p>No students registered yet.</p>
    {% endif %}
    <footer>
        <p>Deployed automatically with Jenkins CI/CD.</p>
    </footer>
</body>
</html>
"""


def count_students():
    return len(students)


def get_top_student():
    if not students:
        return None
    return max(students, key=lambda s: s["grade"])["name"]


def render_page(error=None):
    grades = [s["grade"] for s in students]
    rows = [dict(s, status=get_status(s["grade"])) for s in students]
    passed = sum(1 for g in grades if get_status(g) == "Passed")
    lowest = get_lowest_grade(grades)  # New line
    return render_template_string(
        TEMPLATE,
        students=rows,
        error=error,
        count=count_students(),
        average=calculate_average(grades),
        highest=get_highest_grade(grades),
        lowest=lowest,  # New line
        top_student=get_top_student(),
        passed=passed,
        failed=len(grades) - passed,
    )


@app.route("/", methods=["GET"])
def index():
    return render_page()


@app.route("/add", methods=["POST"])
def add_student():
    global next_id
    name = request.form.get("name", "").strip()
    grade_text = request.form.get("grade", "").strip()

    if not name:
        return render_page("Student name cannot be empty.")

    try:
        grade = int(grade_text)
    except ValueError:
        return render_page("Grade must be an integer.")

    if not is_valid_grade(grade):
        return render_page("Grade must be between 0 and 100.")

    students.append({"id": next_id, "name": name, "grade": grade})
    next_id += 1
    return redirect(url_for("index"))


@app.route("/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):
    students[:] = [s for s in students if s["id"] != student_id]
    return redirect(url_for("index"))


@app.route("/api/students", methods=["GET"])
def api_students():
    return jsonify(students)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
