from flask import Blueprint, request, jsonify
from extensions import db
from models.student_model import Student
from flask import render_template
from flask_jwt_extended import jwt_required, get_jwt_identity



student_bp = Blueprint('student', __name__)

@student_bp.route('/')
def home():
    return render_template('index.html')
#ADD
@student_bp.route('/add', methods=['POST'])
@jwt_required()
def add_student():
    data = request.json

    user_id = int(get_jwt_identity())

    student = Student(
        name = data.get('name'),
        marks = data.get('marks'),
        user_id = user_id
    )

    db.session.add(student)
    db.session.commit()

    return jsonify({'message': 'Added'})

#GET
@student_bp.route('/students')
@jwt_required()
def get_students():
    students = Student.query.all()

    result = []
    for s in students:
        result.append({
            "id": s.id,
            "name": s.name,
            "marks": s.marks

        })

    return jsonify(result)


#UPDATE
@student_bp.route('/update/<int:id>', methods = ['PUT'])
@jwt_required()
def update_student(id):

    user_id = get_jwt_identity()
    student = Student.query.get(id)

    if not student:
        return jsonify({"error": "Not Found"}), 404

    data = request.json
    student.name = data.get('name')
    student.marks = data.get('marks')

    db.session.commit()

    return jsonify({"message": "Updated"})

#DELETE
@student_bp.route('/delete/<int:id>', methods = ['DELETE'])
@jwt_required()
def delete_student(id):
    user_id = int(get_jwt_identity())
    student = Student.query.get(id)

    if not student:
        return jsonify({"error": "Not Found"}), 404

    db.session.delete(student)
    db.session.commit()

    return jsonify({"message": "Deleted"})

