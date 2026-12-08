# Flask & MongoDB — Rohit Dattatray Mohotkar

DevOps Assignment — Task 3: a Flask application with a JSON API route and a
frontend form that stores submitted data in **MongoDB Atlas**, with proper
success and error handling.

## Features

- `GET /api/messages` — returns all stored messages as JSON (newest first)
- `POST /api/messages` — validates JSON input, saves to MongoDB Atlas, returns
  `201 Created` with the stored record
- `GET /` — frontend form that submits via `fetch()` and shows success/error banners
- `GET /api/health` — health check endpoint
- Proper error handling: `400` for invalid JSON / failed validation,
  `404` for unknown routes, `500`/`503` for database errors

## Project Structure

```
Flask_and_MongoDB_Rohit/
├── app.py              # Flask application + JSON API routes
├── templates/
│   └── index.html      # Frontend form page
├── static/
│   └── style.css       # Page styling
├── requirements.txt    # Python dependencies
├── .env.example        # Template for your MongoDB Atlas URI
├── screenshots/        # Terminal + browser screenshots
└── Documentation_Task3.docx
```

## Setup (Windows / PowerShell)

```powershell
# 1. Clone and enter the project
git clone https://github.com/rohit-devs/flask-mongodb-assignment.git
cd flask-mongodb-assignment

# 2. Create a virtual environment and install dependencies
python -m venv venv
venv\Scripts\Activate.ps1
pip install -r requirements.txt

# 3. Configure MongoDB Atlas
#    - Create a free cluster at https://cloud.mongodb.com
#    - Database Access → add a database user (username + password)
#    - Network Access → allow your IP (0.0.0.0/0 for testing)
#    - Clusters → Connect → Drivers → Python → copy the connection string
$env:MONGO_URI = "mongodb+srv://<username>:<password>@<cluster>.mongodb.net/flask_assignment?retryWrites=true&w=majority"
# (or copy .env.example to .env and edit it)

# 4. Run the app
python app.py
```

## Testing the API (run in a second PowerShell window)

```powershell
# Health check
curl.exe http://127.0.0.1:5000/api/health

# Submit data (success case → 201 Created)
curl.exe -X POST http://127.0.0.1:5000/api/messages `
  -H "Content-Type: application/json" `
  -d '{"name": "Rohit", "email": "rohit@example.com", "message": "Hello from Flask!"}'

# Validation error case → 400 Bad Request
curl.exe -X POST http://127.0.0.1:5000/api/messages `
  -H "Content-Type: application/json" `
  -d '{"name": "", "email": "bad-email"}'

# Read all stored messages
curl.exe http://127.0.0.1:5000/api/messages
```

Then open http://127.0.0.1:5000/ in a browser, fill the form, and watch the
success banner appear.

## GitHub Repository

https://github.com/rohit-devs/flask-mongodb-assignment

---
Rohit Dattatray Mohotkar — GitHub: https://github.com/rohit-devs
