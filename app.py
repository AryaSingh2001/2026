from flask import Flask, render_template, request, redirect, url_for, flash
from pymongo import MongoClient
from bson.objectid import ObjectId
from flask_bcrypt import Bcrypt
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user

app = Flask(__name__)
app.secret_key = "your_secret_key"

bcrypt = Bcrypt(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"

# MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["studentDB"]
students_col = db["students"]
users_col = db["users"]

# User Class
class User(UserMixin):
    def __init__(self, user):
        self.id = str(user["_id"])
        self.username = user["username"]
        self.password = user["password"]

@login_manager.user_loader
def load_user(user_id):
    user = users_col.find_one({"_id": ObjectId(user_id)})
    if user:
        return User(user)
    return None

# ---------------------
# AUTH ROUTES
# ---------------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        user = users_col.find_one({"username": username})
        if user and bcrypt.check_password_hash(user["password"], password):
            login_user(User(user))
            return redirect("/")
        flash("Invalid username or password", "danger")
    return render_template("login.html")

@app.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect("/login")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = bcrypt.generate_password_hash(request.form["password"]).decode("utf-8")
        users_col.insert_one({"username": username, "password": password})
        flash("User created! Login now.", "success")
        return redirect("/login")
    return render_template("login.html", register=True)

# ---------------------
# STUDENT ROUTES
# ---------------------
@app.route("/")
@login_required
def index():
    # Search
    query = {}
    search = request.args.get("search")
    if search:
        query = {"$or": [
            {"name": {"$regex": search, "$options": "i"}},
            {"course": {"$regex": search, "$options": "i"}}
        ]}
    
    # Pagination
    page = int(request.args.get("page", 1))
    per_page = 5
    total = students_col.count_documents(query)
    students = list(students_col.find(query).skip((page-1)*per_page).limit(per_page))
    
    return render_template("index.html", students=students, page=page, per_page=per_page, total=total, search=search)

@app.route("/add", methods=["GET", "POST"])
@login_required
def add():
    if request.method == "POST":
        student = {
            "name": request.form["name"],
            "age": int(request.form["age"]),
            "course": request.form["course"]
        }
        students_col.insert_one(student)
        flash("Student added successfully!", "success")
        return redirect("/")
    return render_template("add.html")

@app.route("/edit/<id>", methods=["GET", "POST"])
@login_required
def edit(id):
    student = students_col.find_one({"_id": ObjectId(id)})
    if request.method == "POST":
        students_col.update_one(
            {"_id": ObjectId(id)},
            {"$set": {
                "name": request.form["name"],
                "age": int(request.form["age"]),
                "course": request.form["course"]
            }}
        )
        flash("Student updated successfully!", "success")
        return redirect("/")
    return render_template("edit.html", student=student)

@app.route("/delete/<id>")
@login_required
def delete(id):
    students_col.delete_one({"_id": ObjectId(id)})
    flash("Student deleted successfully!", "success")
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)