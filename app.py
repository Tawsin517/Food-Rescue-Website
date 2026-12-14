import os
import json
import uuid
from datetime import datetime, timedelta
from functools import wraps

from flask import Flask, render_template, request, redirect, url_for, flash, session
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-this-secret-key-for-your-project")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
USERS_FILE = os.path.join(DATA_DIR, "users.json")
FOODS_FILE = os.path.join(DATA_DIR, "foods.json")
CLAIMS_FILE = os.path.join(DATA_DIR, "claims.json")


def ensure_data_files():
    os.makedirs(DATA_DIR, exist_ok=True)
    for path in [USERS_FILE, FOODS_FILE, CLAIMS_FILE]:
        if not os.path.exists(path):
            with open(path, "w", encoding="utf-8") as f:
                json.dump([], f, indent=4)


def read_json(path):
    ensure_data_files()
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return []


def write_json(path, data):
    ensure_data_files()
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)


def current_user():
    if "username" not in session:
        return None
    users = read_json(USERS_FILE)
    return next((u for u in users if u["username"] == session["username"]), None)


def login_required(role=None):
    def decorator(view):
        @wraps(view)
        def wrapped(*args, **kwargs):
            user = current_user()
            if not user:
                flash("Please log in first.", "warning")
                return redirect(url_for("login"))
            if role and user.get("role") != role:
                flash("You do not have permission to open that page.", "danger")
                return redirect(url_for("home"))
            return view(*args, **kwargs)
        return wrapped
    return decorator


def seed_admin():
    users = read_json(USERS_FILE)
    if not any(u.get("username") == "admin" for u in users):
        users.append({
            "id": str(uuid.uuid4()),
            "name": "Project Admin",
            "username": "admin",
            "password": generate_password_hash("admin123"),
            "role": "admin"
        })
        write_json(USERS_FILE, users)


def active_foods():
    now = datetime.now()
    return [
        food for food in read_json(FOODS_FILE)
        if int(food.get("quantity", 0)) > 0
        and datetime.strptime(food["expiry"], "%Y-%m-%dT%H:%M") > now
    ]


@app.route("/")
def home():
    foods = active_foods()
    return render_template("index.html", foods=foods[:6], food_count=len(foods))


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        username = request.form.get("username", "").strip().lower()
        password = request.form.get("password", "")
        role = request.form.get("role", "")

        if not name or not username or not password or role not in ["donor", "receiver"]:
            flash("Please complete every field and choose a valid role.", "danger")
            return redirect(url_for("register"))
        if len(password) < 6:
            flash("Password must contain at least 6 characters.", "warning")
            return redirect(url_for("register"))

        users = read_json(USERS_FILE)
        if any(u["username"] == username for u in users):
            flash("That username is already registered.", "danger")
            return redirect(url_for("register"))

        users.append({
            "id": str(uuid.uuid4()),
            "name": name,
            "username": username,
            "password": generate_password_hash(password),
            "role": role
        })
        write_json(USERS_FILE, users)
        flash("Registration successful. You can now log in.", "success")
        return redirect(url_for("login"))
    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip().lower()
        password = request.form.get("password", "")
        user = next((u for u in read_json(USERS_FILE) if u["username"] == username), None)

        if user and check_password_hash(user["password"], password):
            session.clear()
            session["username"] = user["username"]
            flash("Welcome back, " + user["name"] + "!", "success")
            return redirect(url_for("dashboard"))
        flash("Incorrect username or password.", "danger")
    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "info")
    return redirect(url_for("home"))


@app.route("/dashboard")
@login_required()
def dashboard():
    user = current_user()
    if user["role"] == "donor":
        return redirect(url_for("donor_dashboard"))
    if user["role"] == "receiver":
        return redirect(url_for("receiver_dashboard"))
    return redirect(url_for("admin_dashboard"))


@app.route("/donor")
@login_required("donor")
def donor_dashboard():
    user = current_user()
    foods = [f for f in read_json(FOODS_FILE) if f["donor"] == user["username"]]
    return render_template("donor_dashboard.html", foods=foods, now=datetime.now().strftime("%Y-%m-%dT%H:%M"))


@app.route("/food/add", methods=["POST"])
@login_required("donor")
def add_food():
    name = request.form.get("name", "").strip()
    category = request.form.get("category", "").strip()
    quantity_text = request.form.get("quantity", "").strip()
    location = request.form.get("location", "").strip()
    expiry = request.form.get("expiry", "").strip()

    try:
        quantity = int(quantity_text)
        expiry_date = datetime.strptime(expiry, "%Y-%m-%dT%H:%M")
        if quantity <= 0 or expiry_date <= datetime.now():
            raise ValueError
    except ValueError:
        flash("Enter a positive quantity and a future expiry date.", "danger")
        return redirect(url_for("donor_dashboard"))

    if not all([name, category, location]):
        flash("Please complete all food details.", "danger")
        return redirect(url_for("donor_dashboard"))

    foods = read_json(FOODS_FILE)
    foods.append({
        "id": str(uuid.uuid4()),
        "name": name,
        "category": category,
        "quantity": quantity,
        "location": location,
        "expiry": expiry,
        "donor": session["username"],
        "created_at": datetime.now().isoformat(timespec="minutes")
    })
    write_json(FOODS_FILE, foods)
    flash("Food donation added successfully.", "success")
    return redirect(url_for("donor_dashboard"))


@app.route("/food/<food_id>/delete", methods=["POST"])
@login_required("donor")
def delete_food(food_id):
    foods = read_json(FOODS_FILE)
    food = next((f for f in foods if f["id"] == food_id), None)
    if not food or food["donor"] != session["username"]:
        flash("Food item not found or you do not own it.", "danger")
    else:
        foods = [f for f in foods if f["id"] != food_id]
        write_json(FOODS_FILE, foods)
        flash("Food listing deleted.", "success")
    return redirect(url_for("donor_dashboard"))


@app.route("/receiver")
@login_required("receiver")
def receiver_dashboard():
    query = request.args.get("q", "").strip().lower()
    location = request.args.get("location", "").strip().lower()
    foods = active_foods()
    if query:
        foods = [f for f in foods if query in f["name"].lower() or query in f["category"].lower()]
    if location:
        foods = [f for f in foods if location in f["location"].lower()]
    claims = [c for c in read_json(CLAIMS_FILE) if c["receiver"] == session["username"]]
    return render_template("receiver_dashboard.html", foods=foods, claims=claims, q=request.args.get("q", ""), location=request.args.get("location", ""))


@app.route("/food/<food_id>/claim", methods=["POST"])
@login_required("receiver")
def claim_food(food_id):
    try:
        amount = int(request.form.get("quantity", "0"))
    except ValueError:
        amount = 0

    foods = read_json(FOODS_FILE)
    food = next((f for f in foods if f["id"] == food_id), None)
    if not food or food not in active_foods():
        flash("This food listing is no longer available.", "danger")
    elif amount <= 0 or amount > int(food["quantity"]):
        flash("Enter a valid quantity that is available.", "danger")
    else:
        food["quantity"] = int(food["quantity"]) - amount
        write_json(FOODS_FILE, foods)
        claims = read_json(CLAIMS_FILE)
        claims.append({
            "id": str(uuid.uuid4()),
            "food_id": food_id,
            "food_name": food["name"],
            "receiver": session["username"],
            "donor": food["donor"],
            "quantity": amount,
            "location": food["location"],
            "claimed_at": datetime.now().isoformat(timespec="minutes")
        })
        write_json(CLAIMS_FILE, claims)
        flash("Food claimed successfully. Please coordinate collection with the donor.", "success")
    return redirect(url_for("receiver_dashboard"))


@app.route("/admin")
@login_required("admin")
def admin_dashboard():
    users = read_json(USERS_FILE)
    foods = read_json(FOODS_FILE)
    claims = read_json(CLAIMS_FILE)
    return render_template("admin_dashboard.html", users=users, foods=foods, claims=claims,
                        donor_count=sum(u["role"] == "donor" for u in users),
                        receiver_count=sum(u["role"] == "receiver" for u in users),
                        total_claimed=sum(int(c["quantity"]) for c in claims))


@app.errorhandler(404)
def not_found(error):
    return render_template("404.html"), 404


ensure_data_files()
seed_admin()

if __name__ == "__main__":
    app.run(debug=True)


#python -m pip install -r requirements.txt
#python app.py
#http://127.0.0.1:5000/