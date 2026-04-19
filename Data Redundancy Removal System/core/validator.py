from core.hashing import generate_data_hash
from database.db_operations import save_review_to_db

def process_incoming_data(payload):
    """
    Orchestrates the validation and database insertion process.
    """
    # Define what makes a piece of data unique in this context
    unique_keys = ['user_email', 'product_id']
    
    # 1. Generate the unique hash for the payload
    data_hash = generate_data_hash(payload, unique_keys)
    
    # 2. Attempt to save to the database
    is_success, db_message = save_review_to_db(payload, data_hash)
    
    # 3. Classify and return the result to the API
    if is_success:
        return {
            "status": "success", 
            "classification": "unique", 
            "message": db_message,
            "hash": data_hash
        }, 201 # 201 Created
    else:
        return {
            "status": "rejected", 
            "classification": "redundant", 
            "message": db_message,
            "hash": data_hash
        }, 409 # 409 Conflict