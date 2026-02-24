from flask import Flask, render_template, request, jsonify
from datetime import datetime

app = Flask(__name__)

attendance_records = []

@app.route('/')
def index():
    return render_template('index.html')

# Get all attendance records
@app.route('/records')
def get_records():
    return jsonify(attendance_records)

# Add attendance record
@app.route('/add_record', methods=['POST'])
def add_record():
    data = request.get_json()
    name = data.get('employee_name')
    check_in = data.get('check_in')
    check_out = data.get('check_out')

    if not name:
        return jsonify({"error": "Employee name is required"}), 400

    record = {
        "id": len(attendance_records)+1,
        "employee_name": name,
        "date": datetime.today().strftime("%Y-%m-%d"),
        "check_in": check_in or "",
        "check_out": check_out or ""
    }
    attendance_records.append(record)
    return jsonify({"message": "Attendance added", "records": attendance_records})

# Delete attendance record
@app.route('/delete_record/<int:id>', methods=['DELETE'])
def delete_record(id):
    global attendance_records
    attendance_records = [r for r in attendance_records if r["id"] != id]
    return jsonify({"message": "Attendance deleted", "records": attendance_records})

# Update attendance record
@app.route('/update_record/<int:id>', methods=['PUT'])
def update_record(id):
    data = request.get_json()
    for record in attendance_records:
        if record["id"] == id:
            record["employee_name"] = data.get("employee_name", record["employee_name"])
            record["check_in"] = data.get("check_in", record["check_in"])
            record["check_out"] = data.get("check_out", record["check_out"])
            return jsonify({"message": "Record updated", "records": attendance_records})
    return jsonify({"error": "Record not found"}), 404

if __name__ == "__main__":
    app.run(debug=True)