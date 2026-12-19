"""Flask backend for Docker assignment.
Handles the form submission sent by the Express frontend
and stores the item in MongoDB.
"""

import hashlib
import os
import uuid
from datetime import datetime, timezone

from flask import Flask, jsonify, request
from flask_cors import CORS
from pymongo import MongoClient
from pymongo.errors import PyMongoError

app = Flask(__name__)
CORS(app)

MONGO_URI = os.getenv("MONGO_URI", "mongodb://mongo:27017/")
MONGO_DB = os.getenv("MONGO_DB", "todo_db")
MONGO_COLLECTION = os.getenv("MONGO_COLLECTION", "todo_items")

client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
db = client[MONGO_DB]
collection = db[MONGO_COLLECTION]


def _extract_payload() -> dict:
    """Read fields from either JSON body or form-encoded POST data."""
    data = request.get_json(silent=True)
    if isinstance(data, dict) and data:
        return {
            "itemName": data.get("itemName"),
            "itemDescription": data.get("itemDescription"),
            "itemID": data.get("itemID"),
        }
    return {
        "itemName": request.form.get("itemName"),
        "itemDescription": request.form.get("itemDescription"),
        "itemID": request.form.get("itemID"),
    }


@app.route("/health", methods=["GET"])
def health():
    try:
        client.admin.command("ping")
        return jsonify({"status": "ok", "mongodb": "connected"}), 200
    except PyMongoError as exc:
        return jsonify({"status": "degraded", "mongodb": str(exc)}), 503


@app.route("/submit_todoitem", methods=["POST"])
def submit_todoitem():
    payload = _extract_payload()
    item_name = payload["itemName"]
    item_description = payload["itemDescription"]
    item_id = payload["itemID"]

    if not item_name or not str(item_name).strip():
        return jsonify({"error": "itemName is required"}), 400

    item_name = str(item_name).strip()
    item_uuid = str(uuid.uuid4())
    item_hash = hashlib.sha256(f"{item_name}{item_uuid}".encode()).hexdigest()

    document = {
        "itemName": item_name,
        "itemDescription": item_description,
        "itemID": item_id,
        "itemUUID": item_uuid,
        "itemHash": item_hash,
        "createdAt": datetime.now(timezone.utc).isoformat(),
    }

    try:
        result = collection.insert_one(document)
    except PyMongoError as exc:
        return jsonify({"error": f"Failed to store item: {exc}"}), 500

    response_item = {k: v for k, v in document.items() if k != "_id"}
    response_item["id"] = str(result.inserted_id)

    return (
        jsonify(
            {
                "message": "To-Do item stored successfully",
                "insertedId": str(result.inserted_id),
                "item": response_item,
            }
        ),
        201,
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
