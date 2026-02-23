from flask import Flask, request, jsonify
from config import Config
from models import db
from flask_cors import CORS
from services import StudentService


app = Flask(__name__)
app.config.from_object(Config)
CORS(app, origins=["http://localhost:3000"])

db.init_app(app)

with app.app_context():
    db.create_all()

@app.route("/students", methods=["POST"])
def create_student():
    data = request.get_json()
    result = StudentService.create_student(
        data["name"], data["age"], data["email"]
    )
    return jsonify(result)

@app.route("/students", methods=["GET"])
def get_all_students():
    return jsonify(StudentService.get_all_students())

@app.route("/students/<int:id>", methods=["GET"])
def get_student(id):
    return jsonify(StudentService.get_student(id))

@app.route("/students/<int:id>", methods=["PUT"])
def update_student(id):
    data = request.get_json()
    return jsonify(StudentService.update_student(
        id,
        data.get("name"),
        data.get("age"),
        data.get("email")
    ))


@app.route("/students/<int:id>", methods=["DELETE"])
def delete_student(id):
    return jsonify(StudentService.delete_student(id))

if __name__ == "__main__":
    app.run(debug=True)