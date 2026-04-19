<<<<<<< HEAD
# Data Redundancy Removal System

A robust backend pipeline designed to intercept incoming data payloads, normalize them, and verify their uniqueness before appending them to a database. This system ensures high database accuracy and prevents redundant data from consuming cloud storage resources.

## System Architecture
1. **API Layer:** Receives incoming JSON data payloads.
2. **Validation Engine:** Extracts specific "uniqueness" keys from the payload and generates a standardized SHA-256 cryptographic hash.
3. **Database Guardrail:** Attempts to commit the data. The database schema enforces a `UNIQUE` constraint on the hash column, physically blocking duplicate records and raising an `IntegrityError` which the backend catches and handles gracefully.

## Features Completed
- [x] **Redundancy Classification:** Identifies exactly identical data vs. "False Positives" (data that looks similar but has distinct composite keys).
- [x] **Validation Mechanism:** Hashes and checks new data against existing database entries in real-time.
- [x] **Cloud-Ready Prevention:** Uses SQLAlchemy ORM, making it a 1-line configuration change to deploy from local SQLite to a cloud PostgreSQL/MySQL database.
- [x] **Database Accuracy:** Guarantees 100% unique row insertions.

## File Structure
- `api/routes.py`: Contains the POST endpoint.
- `core/hashing.py`: SHA-256 hash generation logic.
- `core/validator.py`: Orchestrates the classification rules.
- `database/models.py`: Defines the strict table schema.
- `database/db_operations.py`: Handles safe database commits and rollbacks.
- `test_api.py`: Automated testing script to prove redundancy filtering.

## How to Run Locally
1. Activate your virtual environment and install dependencies:
   `pip install -r requirements.txt`
2. Start the Flask server:
   `python app.py`
3. In a separate terminal, run the automated test suite to see the filter in action:
   `python test_api.py`
4. Visually verify the saved records:
   `python view_db.py`
=======
# AI Customer Support Chatbot 🤖

## Overview
Developed as part of my **CodeAlpha Internship (Task 4)**, this project is a modern, AI-powered customer support chatbot integrated into a web interface. It is designed for commercial use to handle business inquiries instantly using Natural Language Processing.

## Key Features
* **Fuzzy Matching AI:** Built using `thefuzz` library to handle user typos (e.g., "shping" instead of "shipping") and complex sentence structures.
* **Modern UI/UX:** Features a sleek dark-mode interface with a black-blue gradient background, mobile-responsive design, and professional "Typing..." animations.
* **Business Logic:** Uses an `intents.json` file to store and manage predefined commercial input patterns and responses.
* **Flask Backend:** A lightweight Python server that manages communication between the user and the AI logic.

## Project Structure
- `app.py`: The main Python backend and AI logic.
- `data/intents.json`: The training data for business responses.
- `templates/index.html`: The web interface layout.
- `static/css/style.css`: Modern styling and animations.
- `static/js/script.js`: Frontend logic and "Typing..." delays.

## Tech Stack
- **Languages:** Python, HTML5, CSS3, JavaScript
- **Framework:** Flask
- **Libraries:** thefuzz, nltk

## How to Setup and Run
1. **Clone the repository:**
   ```bash
   git clone [https://github.com/suman-nayak/CodeAlpha_Tasks.git](https://github.com/suman-nayak/CodeAlpha_Tasks.git)
>>>>>>> e5efea6bc3400764399cf638e823c50259aedfa5
