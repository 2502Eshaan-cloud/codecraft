CodeCraftHub
CodeCraftHub is a beginner-friendly, Python + Flask REST API application that helps developers track the courses they want to learn. All course data is stored locally in a JSON file (no database). This project is designed to teach REST API basics: create, read, update, and delete (CRUD) resources via HTTP endpoints.

Language: Python
Framework: Flask
Storage: Local JSON file (courses.json)
Endpoints: /api/courses and /api/courses/{id}
No authentication required (perfect for learning and experimentation)
1) Features
Create a new course (POST /api/courses)
Retrieve all courses (GET /api/courses)
Retrieve a single course by ID (GET /api/courses/{id})
Update a course completely (PUT /api/courses/{id})
Delete a course (DELETE /api/courses/{id})
Data model for each course:
id: auto-generated integer (starts at 1)
name: string (required)
description: string (required)
target_date: string in YYYY-MM-DD format (required)
status: one of "Not Started", "In Progress", "Completed" (required)
created_at: timestamp (auto-generated on creation)
Basic error handling:
Missing required fields
Course not found
Invalid status values
File read/write errors
Automatic creation of the courses.json storage file if it doesn't exist
2) Installation (step-by-step)
Prerequisites:

Python 3.x (tested with Python 3.8+)
Basic familiarity with the command line
Step-by-step:

Clone or download the project files to a working directory.
Create and activate a virtual environment (recommended):
macOS/Linux:
python3 -m venv venv
source venv/bin/activate
Windows:
python -m venv venv
venv\Scripts\activate
Install Flask (micro web framework used here):
pip install flask
Ensure the app.py file is in your project root (the code provided in earlier messages).
The app will create a JSON storage file named courses.json automatically when you run.
Optional: you can save dependencies in a requirements.txt:

Flask>=2.0
You can install with: pip install -r requirements.txt
3) How to run the application
Start the Flask app:
python app.py
Default port: 5000
Open in your browser or use curl to test the API:
http://localhost:5000/api/courses
Note: If you prefer a different port, you can modify the app.py to set a custom port in app.run(...).

4) API endpoints documentation (with examples)
Base path: http://localhost:5000/api

Endpoints and behaviors

POST /api/courses

Purpose: Add a new course
Required JSON payload: { "name": "Course Name", "description": "Course description", "target_date": "YYYY-MM-DD", "status": "Not Started" // one of: Not Started, In Progress, Completed }
Successful response (example): HTTP 201 { "id": 1, "name": "Intro to Flask", "description": "Learn building REST APIs with Flask", "target_date": "2026-12-31", "status": "Not Started", "created_at": "2026-06-01T12:00:00Z" }
GET /api/courses

Purpose: Get all courses
Optional query: ?status=Not%20Started to filter by status
Successful response (example): HTTP 200 [ { "id": 1, "name": "Intro to Flask", "description": "Learn building REST APIs with Flask", "target_date": "2026-12-31", "status": "Not Started", "created_at": "2026-06-01T12:00:00Z" } ]
GET /api/courses/{id}

Purpose: Get a specific course by ID
Example (id=1): HTTP 200 { "id": 1, "name": "Intro to Flask", "description": "Learn building REST APIs with Flask", "target_date": "2026-12-31", "status": "Not Started", "created_at": "2026-06-01T12:00:00Z" }
Error example (non-existent id): HTTP 404 { "error": "Course not found" }
PUT /api/courses/{id}

Purpose: Update a course completely (all fields required in payload)
Payload (example for id=1): { "name": "Intro to Flask (Updated)", "description": "Updated description for the course", "target_date": "2027-01-15", "status": "In Progress" }
Successful response: HTTP 200 { "id": 1, "name": "Intro to Flask (Updated)", "description": "Updated description for the course", "target_date": "2027-01-15", "status": "In Progress", "created_at": "2026-06-01T12:00:00Z" }
Error examples:
Non-existent id: HTTP 404 { "error": "Course not found" }
Invalid payload (missing fields): HTTP 400 { "error": "Missing required fields: description, target_date, status" }
DELETE /api/courses/{id}

Purpose: Delete a course by ID
Successful response: HTTP 200 { "message": "Course deleted" }
Error example: HTTP 404 { "error": "Course not found" }
Notes:

The status field must be one of: Not Started, In Progress, Completed.
target_date must be in the format YYYY-MM-DD.
created_at is automatically generated on creation (UTC timestamp).
5) Testing instructions (quick-start)
Copy-pasteable test commands you can run in your terminal.

Create a new course curl -s -X POST
-H "Content-Type: application/json"
-d '{"name":"Intro to Flask","description":"Learn building REST APIs with Flask","target_date":"2026-12-31","status":"Not Started"}'
http://localhost:5000/api/courses

Get all courses curl -s http://localhost:5000/api/courses | jq

Get a specific course (id=1) curl -s http://localhost:5000/api/courses/1 | jq

Update a course completely (id=1) curl -s -X PUT
-H "Content-Type: application/json"
-d '{"name":"Intro to Flask (Updated)","description":"Updated description for the course","target_date":"2027-01-15","status":"In Progress"}'
http://localhost:5000/api/courses/1

Delete a course (id=1) curl -s -X DELETE http://localhost:5000/api/courses/1

Tips:

If you have jq installed, pipe responses to jq for pretty JSON output: ... | jq
For the first run, courses.json will be created automatically by the app.
6) Troubleshooting common issues
Issue: Server won’t start or port already in use

Solution: Check for another running instance on port 5000. You can modify app.py to run on a different port, or stop the other process.
Issue: File read/write errors

Solution: Ensure the app has permission to read/write in the project directory. On restricted systems, run the app from a user account with write access.
Issue: Invalid date format

Solution: Use YYYY-MM-DD (e.g., 2026-12-31). Example error: target_date must be in format YYYY-MM-DD
Issue: Invalid status value

Solution: Status must be one of Not Started, In Progress, or Completed.
Issue: Missing required fields

Solution: Include all required fields in POST/PUT payloads:
name
description
target_date
status
Issue: Course not found when retrieving/updating/deleting

Solution: Verify the ID exists. Use GET /api/courses to list IDs.
Issue: Data divergence after frequent writes

Solution: This is a simple file-based store intended for learning. For concurrent environments, consider using a real database (e.g., SQLite) or implement basic file-locking strategies.
7) Project structure and explanation
Two common setups were discussed for this project. The documentation here assumes the single-file approach (app.py) for simplicity, which is great for beginners.

Single-file version (recommended for starters)

Code lives entirely in app.py
Pros: Quick to understand, easy to run, minimal files
Cons: Less modular; harder to grow into a larger project
Modular version (recommended when you want to grow)

Suggested folder layout (optional later): CodeCraftHub/ app/ init.py # creates and configures the Flask app routes.py # route handlers models.py # data models & validation helpers helpers.py # load/save JSON data data/ courses.json run.py # entry-point to start the server requirements.txt README.md
Pros: Easier to scale, better separation of concerns, simpler testing as you grow
Cons: More files to manage when you’re just starting
Repository structure example (for the single-file approach) CodeCraftHub/ app.py data/ courses.json # created automatically on first run tests/ # (optional) if you start adding tests later requirements.txt README.md

What each part does (for app.py)

Data handling:
ensure_data_file(): creates courses.json if it doesn’t exist
load_data(): reads and returns the list of courses
save_data(data): writes the list back to courses.json
get_next_id(items): computes the next auto-incremented ID
Validation helpers:
is_valid_date(): validates YYYY-MM-DD format
validate_course_payload(): checks required fields and validates status/date
API routes:
POST /api/courses
GET /api/courses
GET /api/courses/<id>
PUT /api/courses/<id>
DELETE /api/courses/<id>
8) Licensing and contribution
License: MIT (or your preferred license)
Contributions: This project is meant for learning. Feel free to suggest improvements, add tests, or refactor into a modular structure as you grow.
9) Final notes
CodeCraftHub is designed to be a friendly, hands-on introduction to REST APIs with Flask and a simple file-based data store. As you become more confident, you can expand the project by:

Adding more endpoints (e.g., export/import, partial updates with PATCH)
Introducing pagination or search filters
Switching to a lightweight database (e.g., SQLite) for real-world use
Writing automated tests with pytest or unittest
If you’d like, I can tailor this README to match your exact file names, structure (single-file vs modular), or add a quick setup script. Enjoy building your REST API skills with CodeCraftHub!

