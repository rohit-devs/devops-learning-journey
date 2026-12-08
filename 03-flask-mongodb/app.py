"""
Flask & MongoDB — Task 3 Assignment
Rohit Dattatray Mohotkar

A Flask application with:
  - A JSON API route (GET + POST /api/messages)
  - A frontend form served at "/" that submits data via fetch()
  - MongoDB Atlas as the data store
  - Proper success and error handling
"""

import os
import datetime

from bson import ObjectId
from flask import Flask, jsonify, render_template, request
from pymongo import MongoClient
from pymongo.errors import PyMongoError

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------
MONGO_URI = os.environ.get(
    "MONGO_URI",
    # Replace with your own Atlas connection string:
    "mongodb+srv://<username>:<password>@<cluster-name>.mongodb.net/<dbname>"
    "?retryWrites=true&w=majority",
)
DB_NAME = os.environ.get("MONGO_DB_NAME", "flask_assignment")

app = Flask(__name__)

client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
db = client[DB_NAME]
messages_collection = db.messages


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def serialize(doc):
    """Convert a MongoDB document to a JSON-safe dict."""
    return {
        "id": str(doc["_id"]),
        "name": doc.get("name", ""),
        "email": doc.get("email", ""),
        "message": doc.get("message", ""),
        "created_at": doc.get("created_at").isoformat() + "Z",
    }


# ---------------------------------------------------------------------------
# Frontend: form page
# ---------------------------------------------------------------------------
@app.route("/")
def index():
    """Serve the HTML form."""
    return render_template("index.html")


# ---------------------------------------------------------------------------
# JSON API route
# ---------------------------------------------------------------------------
@app.route("/api/messages", methods=["GET", "POST"])
def messages():
    if request.method == "GET":
        # Return all stored messages, newest first.
        try:
            docs = list(messages_collection.find().sort("created_at", -1))
            return jsonify({
                "status": "success",
                "count": len(docs),
                "data": [serialize(d) for d in docs],
            }), 200
        except PyMongoError as exc:
            return jsonify({
                "status": "error",
                "message": f"Database error: {exc}",
            }), 500

    # POST: validate, insert into MongoDB, return the created record.
    body = request.get_json(silent=True)
    if body is None:
        return jsonify({
            "status": "error",
            "message": "Request body must be valid JSON.",
        }), 400

    name = str(body.get("name", "")).strip()
    email = str(body.get("email", "")).strip()
    message = str(body.get("message", "")).strip()

    errors = {}
    if not name:
        errors["name"] = "Name is required."
    if not email or "@" not in email:
        errors["email"] = "A valid email is required."
    if not message:
        errors["message"] = "Message is required."
    if errors:
        return jsonify({"status": "error", "message": "Validation failed.", "errors": errors}), 400

    doc = {
        "name": name,
        "email": email,
        "message": message,
        "created_at": datetime.datetime.now(datetime.timezone.utc),
    }
    try:
        result = messages_collection.insert_one(doc)
    except PyMongoError as exc:
        return jsonify({
            "status": "error",
            "message": f"Failed to save to database: {exc}",
        }), 500

    doc["_id"] = result.inserted_id
    return jsonify({"status": "success", "data": serialize(doc)}), 201


# ---------------------------------------------------------------------------
# Health check (useful for deployment)
# ---------------------------------------------------------------------------
@app.route("/api/health")
def health():
    try:
        client.admin.command("ping")
        return jsonify({"status": "success", "database": "connected"}), 200
    except PyMongoError:
        return jsonify({"status": "error", "database": "unreachable"}), 503


@app.errorhandler(404)
def not_found(_):
    return jsonify({"status": "error", "message": "Route not found."}), 404


if __name__ == "__main__":
    app.run(debug=True)
