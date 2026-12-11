
from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
CORS(app)

DATABASE = "skillswap.db"


def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


# CREATE DATABASE TABLES
with get_db() as conn:

    # USERS TABLE
    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    # SKILLS TABLE
    conn.execute("""
        CREATE TABLE IF NOT EXISTS skills (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            skill_name TEXT NOT NULL,
            description TEXT,
            category TEXT,
            level TEXT,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    columns = [row["name"] for row in
               conn.execute("PRAGMA table_info(skills)").fetchall()]

    if "level" not in columns:
        conn.execute("ALTER TABLE skills ADD COLUMN level TEXT")

    # EXCHANGE REQUESTS TABLE
    conn.execute("""
        CREATE TABLE IF NOT EXISTS exchange_requests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            skill_id INTEGER NOT NULL,
            requester_id INTEGER NOT NULL,
            owner_id INTEGER NOT NULL,
            status TEXT DEFAULT 'Pending',
            FOREIGN KEY (skill_id) REFERENCES skills(id),
            FOREIGN KEY (requester_id) REFERENCES users(id),
            FOREIGN KEY (owner_id) REFERENCES users(id)
        )
    """)

    # STUDENT PROFILES TABLE
    conn.execute("""
        CREATE TABLE IF NOT EXISTS profiles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER UNIQUE NOT NULL,
            department TEXT,
            section TEXT,
            bio TEXT,
            teach TEXT,
            learn TEXT,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)


# HOME
@app.route("/")
def home():
    return "SkillSwap Backend is running!"


# REGISTER
@app.route("/register", methods=["POST"])
def register():
    data = request.get_json() or {}

    name = data.get("name", "").strip()
    email = data.get("email", "").strip().lower()
    password = data.get("password", "")

    if not name or not email or not password:
        return jsonify({"message": "All fields are required"}), 400

    hashed_password = generate_password_hash(password)

    try:
        with get_db() as conn:
            conn.execute(
                "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
                (name, email, hashed_password)
            )

        return jsonify({"message": "Registration successful!"}), 201

    except sqlite3.IntegrityError:
        return jsonify({"message": "Email already registered"}), 409


# LOGIN
@app.route("/login", methods=["POST"])
def login():
    data = request.get_json() or {}

    email = data.get("email", "").strip().lower()
    password = data.get("password", "")

    with get_db() as conn:
        user = conn.execute(
            "SELECT * FROM users WHERE email = ?", (email,)
        ).fetchone()

    if user and check_password_hash(user["password"], password):
        return jsonify({
            "message": "Login successful!",
            "user": {
                "id": user["id"],
                "name": user["name"],
                "email": user["email"]
            }
        })

    return jsonify({"message": "Invalid email or password"}), 401


# ADD SKILL
@app.route("/skills", methods=["POST"])
def add_skill():
    data = request.get_json() or {}

    user_id = data.get("user_id")
    skill_name = data.get("skill_name", "").strip()
    description = data.get("description", "").strip()
    category = data.get("category", "").strip()
    level = data.get("level", "").strip()

    if not user_id or not skill_name:
        return jsonify({"message": "User ID and skill name are required"}), 400

    with get_db() as conn:
        user = conn.execute(
            "SELECT id FROM users WHERE id = ?", (user_id,)
        ).fetchone()

        if not user:
            return jsonify({"message": "Student not found"}), 404

        conn.execute("""
            INSERT INTO skills
            (user_id, skill_name, description, category, level)
            VALUES (?, ?, ?, ?, ?)
        """, (user_id, skill_name, description, category, level))

    return jsonify({"message": "Skill added successfully!"}), 201


# VIEW ALL SKILLS
@app.route("/skills", methods=["GET"])
def get_skills():
    with get_db() as conn:
        skills = conn.execute("""
            SELECT skills.id, skills.skill_name,
                   skills.description, skills.category,
                   skills.level, skills.user_id,
                   users.name AS student_name
            FROM skills
            JOIN users ON skills.user_id = users.id
            ORDER BY skills.id DESC
        """).fetchall()

    return jsonify([dict(skill) for skill in skills])

# DELETE MY SKILL
@app.route("/skills/<int:skill_id>", methods=["DELETE"])
def delete_skill(skill_id):

    data = request.get_json() or {}
    user_id = data.get("user_id")

    if not user_id:
        return jsonify({"message": "User ID is required"}), 400

    with get_db() as conn:

        result = conn.execute("""
            DELETE FROM skills
            WHERE id = ? AND user_id = ?
        """, (skill_id, user_id))

        if result.rowcount == 0:
            return jsonify({
                "message": "Skill not found or you cannot delete this skill"
            }), 404

    return jsonify({"message": "Skill deleted successfully!"}), 200



# SEND EXCHANGE REQUEST
@app.route("/requests", methods=["POST"])
def send_request():
    data = request.get_json() or {}

    skill_id = data.get("skill_id")
    requester_id = data.get("requester_id")

    if not skill_id or not requester_id:
        return jsonify({"message": "Required details are missing"}), 400

    with get_db() as conn:
        skill = conn.execute(
            "SELECT * FROM skills WHERE id = ?", (skill_id,)
        ).fetchone()

        if not skill:
            return jsonify({"message": "Skill not found"}), 404

        if skill["user_id"] == requester_id:
            return jsonify({"message": "You cannot request your own skill"}), 400

        existing = conn.execute("""
            SELECT id FROM exchange_requests
            WHERE skill_id = ? AND requester_id = ?
        """, (skill_id, requester_id)).fetchone()

        if existing:
            return jsonify({"message": "You already requested this skill"}), 409

        conn.execute("""
            INSERT INTO exchange_requests
            (skill_id, requester_id, owner_id)
            VALUES (?, ?, ?)
        """, (skill_id, requester_id, skill["user_id"]))

    return jsonify({"message": "Skill request sent successfully!"}), 201


# VIEW SENT AND RECEIVED REQUESTS
@app.route("/requests/<int:user_id>", methods=["GET"])
def get_requests(user_id):
    with get_db() as conn:

        sent = conn.execute("""
            SELECT exchange_requests.id,
                   exchange_requests.status,
                   skills.skill_name,
                   users.name AS owner_name
            FROM exchange_requests
            JOIN skills ON exchange_requests.skill_id = skills.id
            JOIN users ON exchange_requests.owner_id = users.id
            WHERE exchange_requests.requester_id = ?
            ORDER BY exchange_requests.id DESC
        """, (user_id,)).fetchall()

        received = conn.execute("""
            SELECT exchange_requests.id,
                   exchange_requests.status,
                   skills.skill_name,
                   users.name AS requester_name
            FROM exchange_requests
            JOIN skills ON exchange_requests.skill_id = skills.id
            JOIN users ON exchange_requests.requester_id = users.id
            WHERE exchange_requests.owner_id = ?
            ORDER BY exchange_requests.id DESC
        """, (user_id,)).fetchall()

    return jsonify({
        "sent": [dict(row) for row in sent],
        "received": [dict(row) for row in received]
    })


# ACCEPT OR REJECT REQUEST
@app.route("/requests/<int:request_id>", methods=["PATCH"])
def update_request(request_id):
    data = request.get_json() or {}

    owner_id = data.get("owner_id")
    status = data.get("status")

    if status not in ["Accepted", "Rejected"]:
        return jsonify({"message": "Invalid request status"}), 400

    with get_db() as conn:
        result = conn.execute("""
            UPDATE exchange_requests
            SET status = ?
            WHERE id = ? AND owner_id = ? AND status = 'Pending'
        """, (status, request_id, owner_id))

        if result.rowcount == 0:
            return jsonify({
                "message": "Request not found or already processed"
            }), 404

    return jsonify({"message": "Request " + status.lower() + " successfully!"})


# SAVE OR UPDATE STUDENT PROFILE
@app.route("/profile", methods=["POST"])
def save_profile():
    data = request.get_json() or {}

    user_id = data.get("user_id")
    full_name = data.get("fullName", "").strip()
    department = data.get("department", "").strip()
    section = data.get("section", "").strip()
    bio = data.get("bio", "").strip()
    teach = data.get("teach", "").strip()
    learn = data.get("learn", "").strip()

    if not user_id or not full_name:
        return jsonify({"message": "User ID and full name are required"}), 400

    with get_db() as conn:
        user = conn.execute(
            "SELECT id FROM users WHERE id = ?", (user_id,)
        ).fetchone()

        if not user:
            return jsonify({"message": "Student not found"}), 404

        conn.execute(
            "UPDATE users SET name = ? WHERE id = ?",
            (full_name, user_id)
        )

        conn.execute("""
            INSERT INTO profiles
            (user_id, department, section, bio, teach, learn)
            VALUES (?, ?, ?, ?, ?, ?)
            ON CONFLICT(user_id) DO UPDATE SET
                department = excluded.department,
                section = excluded.section,
                bio = excluded.bio,
                teach = excluded.teach,
                learn = excluded.learn
        """, (user_id, department, section, bio, teach, learn))

    return jsonify({"message": "Profile saved successfully!"})


# VIEW STUDENT PROFILE
@app.route("/profile/<int:user_id>", methods=["GET"])
def get_profile(user_id):
    with get_db() as conn:
        profile = conn.execute("""
            SELECT users.name AS fullName,
                   users.email,
                   profiles.department,
                   profiles.section,
                   profiles.bio,
                   profiles.teach,
                   profiles.learn
            FROM users
            LEFT JOIN profiles ON users.id = profiles.user_id
            WHERE users.id = ?
        """, (user_id,)).fetchone()

    if not profile:
        return jsonify({"message": "Student not found"}), 404

    return jsonify(dict(profile))


# RUN SERVER
if __name__ == "__main__":
    app.run(debug=True)
