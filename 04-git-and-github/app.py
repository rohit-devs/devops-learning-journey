"""Flask app for Git & GitHub assignment.

Routes:
    GET  /              -> To-Do form (Item Name, Item Description, Item ID)
    GET  /api           -> returns contents of data.json
    POST /submit_todoitem -> accepts itemName, itemDescription, itemID (form)
                             and stores them in MongoDB
"""
import json
import uuid
import hashlib
from datetime import datetime

from flask import Flask, render_template, request, jsonify
from pymongo import MongoClient

app = Flask(__name__)

# MongoDB connection (local instance)
client = MongoClient("mongodb://localhost:27017/")
db = client["todo_db"]
collection = db["todo_items"]


@app.route("/")
def home():
    """Serve the To-Do page."""
    return render_template("index.html")


@app.route("/api", methods=["GET"])
def api():
    """Return the JSON file used for this route."""
    with open("data.json", "r") as f:
        data = json.load(f)
    return jsonify(data)


@app.route("/submit_todoitem", methods=["POST"])
def submit_todoitem():
    """Accept itemName / itemDescription / itemID via POST and store in MongoDB."""
    item_name = request.form.get("itemName")
    item_description = request.form.get("itemDescription")
    item_id = request.form.get("itemID")

    if not item_name:
        return jsonify({"error": "itemName is required"}), 400

    item_uuid = str(uuid.uuid4())
    item_hash = hashlib.sha256(f"{item_name}{item_uuid}".encode()).hexdigest()

    document = {
        "itemName": item_name,
        "itemDescription": item_description,
        "itemID": item_id,
        "itemUUID": item_uuid,
        "itemHash": item_hash,
        "createdAt": datetime.utcnow().isoformat(),
    }
    result = collection.insert_one(document)
    return jsonify({
        "message": "To-Do item stored successfully",
        "insertedId": str(result.inserted_id),
        "item": document,
    }), 201


if __name__ == "__main__":
    app.run(debug=True, port=5000)
