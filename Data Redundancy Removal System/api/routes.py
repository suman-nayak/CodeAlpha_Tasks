from flask import Blueprint, request, jsonify
from core.validator import process_incoming_data

# Create a Blueprint to keep our routes organized
api_bp = Blueprint('api', __name__)

@api_bp.route('/submit-data', methods=['POST'])
def submit_data():
    # Parse the incoming JSON payload
    payload = request.get_json()
    
    if not payload:
        return jsonify({"error": "No JSON payload provided"}), 400
        
    # Pass the payload to our validator brain
    response_data, status_code = process_incoming_data(payload)
    
    # Return the final classification to the client
    return jsonify(response_data), status_code