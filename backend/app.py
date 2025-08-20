from flask import Flask, jsonify, request
from flask_cors import CORS
import os
import json

# Import the job scraper function from your scraper
from scraper.remoteok_scraper import fetch_remoteok_jobs

app = Flask(__name__)
CORS(app)

# ✅ Home route
@app.route("/")
def home():
    return jsonify({"message": "AutoApply.AI backend running ✅"})

# ✅ Login route
@app.route("/login", methods=["POST"])
def login():
    creds = request.get_json()
    username = creds.get("username")
    password = creds.get("password")

    file_path = os.path.join(os.path.dirname(__file__), "data", "users.json")
    if os.path.exists(file_path):
        try:
            with open(file_path, "r") as f:
                users = json.load(f)
        except json.JSONDecodeError:
            users = {}
    else:
        users = {}

    if username in users and users[username] == password:
        return jsonify({"message": "Login successful!"}), 200
    else:
        return jsonify({"message": "Invalid credentials"}), 401

# ✅ Register route
@app.route("/register", methods=["POST"])
def register():
    creds = request.get_json()
    username = creds.get("username")
    password = creds.get("password")

    file_path = os.path.join(os.path.dirname(__file__), "data", "users.json")
    os.makedirs(os.path.dirname(file_path), exist_ok=True)

    if os.path.exists(file_path):
        try:
            with open(file_path, "r") as f:
                users = json.load(f)
        except json.JSONDecodeError:
            users = {}
    else:
        users = {}

    if username in users:
        return jsonify({"message": "Username already exists"}), 409

    users[username] = password

    with open(file_path, "w") as f:
        json.dump(users, f, indent=2)

    return jsonify({"message": "User registered successfully"}), 200

UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), 'data', 'resumes')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/upload-resume", methods=["POST"])
def upload_resume():
    name = request.form.get("name")
    file = request.files.get("resume")

    if not file:
        return jsonify({"message": "No resume uploaded"}), 400

    file_path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(file_path)

    return jsonify({"message": f"Resume saved for {name}!"}), 200


# ✅ Scrape jobs from RemoteOK
@app.route("/scrape/remoteok")
def scrape_remoteok():
    query = request.args.get("query", "python")
    data = fetch_remoteok_jobs(query)
    return jsonify(data)

# ✅ Save a job
@app.route("/save-job", methods=["POST"])
def save_job():
    job = request.get_json()

    file_path = os.path.join(os.path.dirname(__file__), "data", "saved_jobs.json")
    os.makedirs(os.path.dirname(file_path), exist_ok=True)

    if os.path.exists(file_path):
        try:
            with open(file_path, "r") as f:
                jobs = json.load(f)
        except json.JSONDecodeError:
            jobs = []
    else:
        jobs = []

    if any(j["title"] == job["title"] and j["company"] == job["company"] for j in jobs):
        return jsonify({"message": "Job already saved"}), 409

    jobs.append(job)

    with open(file_path, "w") as f:
        json.dump(jobs, f, indent=2)

    return jsonify({"message": "Job saved successfully"}), 200

# ✅ Start the app
if __name__ == "__main__":
    print("🔥 AutoApply.AI Flask backend running...")
    app.run(debug=True)
