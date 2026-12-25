
from flask import Flask, render_template, request, redirect, url_for, abort
from flask_pymongo import PyMongo
from bson.objectid import ObjectId
from pymongo.errors import PyMongoError
from dotenv import load_dotenv
import pymongo
import os

# Load environment variables
load_dotenv()

app = Flask(__name__)

# MongoDB configuration
app.config["MONGO_URI"] = os.getenv(
    "MONGO_URI",
    "mongodb://localhost:27017/studentdb"
)

# Flask secret key
app.secret_key = os.getenv("SECRET_KEY", "dev-only-secret")

# Initialize MongoDB
mongo = PyMongo(app)


# Home page - list students
@app.route("/")
def index():
    students = mongo.db.students.find()
    return render_template("index.html", students=students)


# Add student
@app.route("/add", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        course = request.form.get("course", "").strip()

        # Validate required fields
        if not name or not email or not course:
            abort(400, description="All student fields are required")

        mongo.db.students.insert_one({
            "name": name,
            "email": email,
            "course": course
        })

        return redirect(url_for("index"))

    return render_template("add_student.html")


# Update student
@app.route("/update/<student_id>", methods=["GET", "POST"])
def update_student(student_id):

    # Validate MongoDB ObjectId
    if not ObjectId.is_valid(student_id):
        abort(400, description="Invalid student ID")

    student = mongo.db.students.find_one({
        "_id": ObjectId(student_id)
    })

    # Check if student exists
    if student is None:
        abort(404, description="Student not found")

    if request.method == "POST":
        new_name = request.form.get("name", "").strip()
        new_email = request.form.get("email", "").strip()
        new_course = request.form.get("course", "").strip()

        # Validate required fields
        if not new_name or not new_email or not new_course:
            abort(400, description="All student fields are required")

        mongo.db.students.update_one(
            {"_id": ObjectId(student_id)},
            {
                "$set": {
                    "name": new_name,
                    "email": new_email,
                    "course": new_course
                }
            }
        )

        return redirect(url_for("index"))

    return render_template("update_student.html", student=student)


# Delete student
@app.route("/delete/<student_id>")
def delete_student(student_id):

    # Validate MongoDB ObjectId
    if not ObjectId.is_valid(student_id):
        abort(400, description="Invalid student ID")

    result = mongo.db.students.delete_one({
        "_id": ObjectId(student_id)
    })

    # Check if student exists
    if result.deleted_count == 0:
        abort(404, description="Student not found")

    return redirect(url_for("index"))


# Health endpoint - verify Flask and MongoDB connectivity
@app.route("/health", methods=["GET"])
def health():
    try:
        # Verify MongoDB connectivity with a bounded timeout
        with pymongo.timeout(3):
            mongo.cx.admin.command("ping")

        return {
            "status": "healthy",
            "database": "connected"
        }, 200

    except PyMongoError:
        app.logger.warning("MongoDB health check failed")

        return {
            "status": "unhealthy",
            "database": "disconnected"
        }, 503


# Start Flask application
if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=8000,
        debug=False
    )
