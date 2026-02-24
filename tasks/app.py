from flask import Flask, render_template, request, jsonify, flash, session
from flask import redirect, url_for

app = Flask(__name__)
app.secret_key = "your_secret_key"  # Needed for flash messages and sessions

# In-memory storage for students
students = []

@app.route('/')
def index():
    return render_template('index.html')

# Step 4: API to get student data
@app.route('/students')
def get_students():
    return jsonify(students)

# Step 6: Add student
@app.route('/add_student', methods=['POST'])
def add_student():
    data = request.get_json()
    name = data.get('name')
    age = data.get('age')
    grade = data.get('grade')
    if not (name and age and grade):
        return jsonify({"error": "All fields are required"}), 400
    student = {"id": len(students)+1, "name": name, "age": age, "grade": grade}
    students.append(student)
    flash("Student added successfully!", "success")
    return jsonify({"message": "Student added", "students": students})

# Step 7: Delete student
@app.route('/delete_student/<int:id>', methods=['DELETE'])
def delete_student(id):
    global students
    students = [s for s in students if s["id"] != id]
    flash("Student deleted successfully!", "success")
    return jsonify({"message": "Student deleted", "students": students})

# Step 8: Update student
@app.route('/update_student/<int:id>', methods=['PUT'])
def update_student(id):
    data = request.get_json()
    for student in students:
        if student["id"] == id:
            student["name"] = data.get("name", student["name"])
            student["age"] = data.get("age", student["age"])
            student["grade"] = data.get("grade", student["grade"])
            flash("Student updated successfully!", "success")
            return jsonify({"message": "Student updated", "students": students})
    return jsonify({"error": "Student not found"}), 404

if __name__ == "__main__":
    app.run(debug=True)