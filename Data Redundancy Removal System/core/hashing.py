import hashlib
import json

def generate_data_hash(data_payload, unique_keys):
    """
    Generates a SHA-256 hash based on specific keys in a dictionary.
    
    :param data_payload: The incoming JSON/dictionary data.
    :param unique_keys: A list of strings representing the keys that make the data unique.
    :return: A 64-character SHA-256 hex string.
    """
    # 1. Extract only the fields that define uniqueness
    core_data = {}
    for key in unique_keys:
        # If a key is missing, default to an empty string to prevent errors
        core_data[key] = data_payload.get(key, "")
    
    # 2. Convert the extracted data to a JSON string.
    # sort_keys=True ensures the order is always the same, preventing different hashes for the same data.
    data_string = json.dumps(core_data, sort_keys=True)
    
    # 3. Generate the SHA-256 hash
    hashed_result = hashlib.sha256(data_string.encode('utf-8')).hexdigest()
    
    return hashed_result

# --- Quick Test (You can run this file directly to see it work) ---
if __name__ == "__main__":
    sample_data_1 = {"email": "test@example.com", "sensor_id": "A1", "temp": 72, "time": "10:00"}
    sample_data_2 = {"email": "test@example.com", "sensor_id": "A1", "temp": 75, "time": "10:05"}
    
    # We only care about email and sensor_id for uniqueness
    keys_to_hash = ["email", "sensor_id"]
    
    hash1 = generate_data_hash(sample_data_1, keys_to_hash)
    hash2 = generate_data_hash(sample_data_2, keys_to_hash)
    
    print(f"Hash 1: {hash1}")
    print(f"Hash 2: {hash2}")
    print(f"Are they flagged as redundant? {hash1 == hash2}")