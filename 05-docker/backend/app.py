"""Flask backend for Docker assignment.
Handles the form submission sent by the Express frontend
and stores the item in MongoDB.
"""
import hashlib
import uuid
from datetime import datetime

from flask import Flask, request, jsonify
from flask_cors import CORS
from pymongo import MongoClient

app = Flask(__name__)
CORS(app)

client = MongoClient("mongodb://mongo:27017/")
db = client["todo_db"]
collection = db["todo_items"]


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})


@app.route("/submit_todoitem", methods=["POST"])
def submit_todoitem():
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
    app.run(host="0.0.0.0", port=5000)
