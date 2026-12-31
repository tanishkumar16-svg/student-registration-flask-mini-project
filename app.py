from flask import Flask, render_template, request

app = Flask(__name__)

# Temporary in-memory storage for this beginner project.
students = []

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/students")
def student_list():
    return render_template("students.html", students=students)

@app.route("/register", methods=["POST"])
def register():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    course = request.form.get("course", "").strip()

    if not name or not email or not course:
        return render_template(
            "index.html",
            error="Please fill in all fields before submitting."
        )

    if "@" not in email or "." not in email.split("@")[-1]:
        return render_template(
            "index.html",
            error="Please enter a valid email address."
        )

    student = {"name": name, "email": email, "course": course}
    students.append(student)
    return render_template("result.html", student=student)

if __name__ == "__main__":
    app.run(debug=True)
