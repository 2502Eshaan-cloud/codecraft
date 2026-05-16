# app.py
# Quick-start Flask REST API for managing "courses" stored in a JSON file.
# Endpoints:
#   POST   /api/courses
#   GET    /api/courses
#   GET    /api/courses/<id>
#   PUT    /api/courses/<id>
#   DELETE /api/courses/<id>

from flask import Flask, request, jsonify
from datetime import datetime
import json
import os

app = Flask(__name__)

# File-based storage
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, 'courses.json')

# Allowed statuses for a course
ALLOWED_STATUSES = {"Not Started", "In Progress", "Completed"}

def ensure_data_file():
    """
    Ensure the data file exists. If not, create it with an empty list.
    This makes the app robust on first run.
    """
    try:
        if not os.path.exists(DATA_FILE):
            # Create the file and write an empty list to initialize storage
            with open(DATA_FILE, 'w') as f:
                json.dump([], f, indent=2)
    except Exception as e:
        # If we fail to create the file, log the error (in real apps you might log to a file)
        print(f"Error ensuring data file: {e}")

def load_data():
    """
    Read and return the list of courses from the JSON file.
    Returns [] if the file doesn't exist or contains invalid JSON.
    """
    try:
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        # Shouldn't happen if ensure_data_file is called, but handle just in case
        return []
    except json.JSONDecodeError:
        # Invalid JSON; treat as empty storage
        return []
    except Exception as e:
        # Unexpected IO error
        raise IOError(f"Failed to read data: {e}")

def save_data(data):
    """
    Persist the list of courses back to the JSON file.
    """
    try:
        with open(DATA_FILE, 'w') as f:
            json.dump(data, f, indent=2)
    except Exception as e:
        raise IOError(f"Failed to write data: {e}")

def get_next_id(items):
    """
    Compute the next auto-incremented id based on existing items.
    """
    if not items:
        return 1
    max_id = max((item.get('id', 0) for item in items))
    return max_id + 1

def is_valid_date(date_str):
    """
    Validate that date_str is in YYYY-MM-DD format.
    """
    try:
        datetime.strptime(date_str, '%Y-%m-%d')
        return True
    except ValueError:
        return False

def validate_course_payload(payload, require_all=True):
    """
    Validate payload for creating/updating a course.
    - When require_all is True, all required fields must be present.
    - When False (e.g., for partial updates), only validate provided fields.
    Returns: (is_valid: bool, error_message: str)
    """
    required_fields = ['name', 'description', 'target_date', 'status']

    if require_all:
        missing = [f for f in required_fields if f not in payload]
        if missing:
            return False, f"Missing required fields: {', '.join(missing)}"

    # Validate status if provided
    if 'status' in payload:
        if payload['status'] not in ALLOWED_STATUSES:
            return False, f"Invalid status. Allowed values: {', '.join(ALLOWED_STATUSES)}"

    # Validate target_date format if provided
    if 'target_date' in payload:
        if not is_valid_date(payload['target_date']):
            return False, "target_date must be in format YYYY-MM-DD"

    return True, ""

# Ensure the data file exists on startup
ensure_data_file()

@app.route('/api/courses', methods=['POST'])
def create_course():
    """
    Create a new course.
    Expected JSON body:
    {
      "name": "Course Name",
      "description": "Some description",
      "target_date": "YYYY-MM-DD",
      "status": "Not Started"  # or "In Progress" or "Completed"
    }
    """
    try:
        payload = request.get_json(silent=True) or {}
        ok, msg = validate_course_payload(payload, require_all=True)
        if not ok:
            return jsonify({"error": msg}), 400

        data = load_data()

        new_id = get_next_id(data)

        course = {
            "id": new_id,
            "name": payload["name"],
            "description": payload["description"],
            "target_date": payload["target_date"],
            "status": payload["status"],
            "created_at": datetime.utcnow().isoformat() + "Z"  # UTC timestamp
        }

        data.append(course)
        save_data(data)

        return jsonify(course), 201
    except IOError as io_err:
        return jsonify({"error": str(io_err)}), 500
    except Exception as e:
        # Catch-all for unexpected errors
        return jsonify({"error": f"Internal server error: {e}"}), 500

@app.route('/api/courses', methods=['GET'])
def get_all_courses():
    """
    Retrieve all courses.
    Optional query parameter: ?status=Not%20Started (filters by status)
    """
    try:
        data = load_data()
        status_filter = request.args.get('status')
        if status_filter:
            data = [c for c in data if c.get('status') == status_filter]
        return jsonify(data), 200
    except IOError as io_err:
        return jsonify({"error": str(io_err)}), 500
    except Exception as e:
        return jsonify({"error": f"Internal server error: {e}"}), 500

@app.route('/api/courses/<int:course_id>', methods=['GET'])
def get_course(course_id):
    """
    Retrieve a single course by ID.
    """
    try:
        data = load_data()
        course = next((c for c in data if c.get('id') == course_id), None)
        if not course:
            return jsonify({"error": "Course not found"}), 404
        return jsonify(course), 200
    except IOError as io_err:
        return jsonify({"error": str(io_err)}), 500
    except Exception as e:
        return jsonify({"error": f"Internal server error: {e}"}), 500

@app.route('/api/courses/<int:course_id>', methods=['PUT'])
def update_course(course_id):
    """
    Update a course completely (PUT).
    Requires all fields to be present in the payload.
    """
    try:
        payload = request.get_json(silent=True) or {}
        ok, msg = validate_course_payload(payload, require_all=True)
        if not ok:
            return jsonify({"error": msg}), 400

        data = load_data()
        index = next((i for i, c in enumerate(data) if c.get('id') == course_id), None)
        if index is None:
            return jsonify({"error": "Course not found"}), 404

        existing = data[index]
        updated = {
            "id": course_id,
            "name": payload["name"],
            "description": payload["description"],
            "target_date": payload["target_date"],
            "status": payload["status"],
            "created_at": existing.get("created_at", datetime.utcnow().isoformat() + "Z")
        }

        data[index] = updated
        save_data(data)

        return jsonify(updated), 200
    except IOError as io_err:
        return jsonify({"error": str(io_err)}), 500
    except Exception as e:
        return jsonify({"error": f"Internal server error: {e}"}), 500

@app.route('/api/courses/<int:course_id>', methods=['DELETE'])
def delete_course(course_id):
    """
    Delete a course by ID.
    """
    try:
        data = load_data()
        index = next((i for i, c in enumerate(data) if c.get('id') == course_id), None)
        if index is None:
            return jsonify({"error": "Course not found"}), 404

        data.pop(index)
        save_data(data)
        return jsonify({"message": "Course deleted"}), 200
    except IOError as io_err:
        return jsonify({"error": str(io_err)}), 500
    except Exception as e:
        return jsonify({"error": f"Internal server error: {e}"}), 500

if __name__ == '__main__':
    # Run the app on localhost:5000
    app.run(debug=True)

