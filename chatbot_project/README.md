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