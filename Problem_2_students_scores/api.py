
from flask import Flask, jsonify

app = Flask(__name__)

students = [
    {"id": 1, "name": "Rahul", "scores": [85, 90, 78, 88]},
    {"id": 2, "name": "Priya", "scores": [92, 95, 89, 94]},
    {"id": 3, "name": "Amit", "scores": [70, 75, 80, 72]},
    {"id": 4, "name": "Sneha", "scores": [88, 84, 91, 86]},
    {"id": 5, "name": "Karan", "scores": [65, 72, 68, 75]}
]


@app.route("/", methods=["GET"])
def home():
    return "Student Scores API is running!"


@app.route("/api/students", methods=["GET"])
def get_students():
    return jsonify(students)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=True)

