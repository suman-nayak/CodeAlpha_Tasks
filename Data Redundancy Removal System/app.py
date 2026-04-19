import json
import random
from flask import Flask, render_template, request, jsonify
from thefuzz import fuzz

app = Flask(__name__)

# 1. Load intents
try:
    with open('data/intents.json', 'r') as file:
        intents_data = json.load(file)
except FileNotFoundError:
    print("Error: intents.json not found!")
    intents_data = {"intents": []}

# 2. The Ultimate AI Logic (Fuzzy Matching)
# 2. The Ultimate AI Logic (Fuzzy Matching + Tie Breaker)
def get_bot_response(user_message):
    best_match_intent = None
    max_score = 0
    best_pattern_length = 0  # Our new tie-breaker memory!
    
    for intent in intents_data.get('intents', []):
        for pattern in intent['patterns']:
            score = fuzz.token_set_ratio(user_message.lower(), pattern.lower())
            
            # If the score is higher, OR if it's a tie but the pattern is longer/more specific
            if score > max_score or (score == max_score and len(pattern) > best_pattern_length):
                max_score = score
                best_match_intent = intent
                best_pattern_length = len(pattern)
                
    if best_match_intent and max_score > 60:
        return random.choice(best_match_intent['responses'])
    
    return "I am sorry, I didn't quite catch that. Could you rephrase your question?"
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def chat():
    user_input = request.form["msg"]
    bot_reply = get_bot_response(user_input)
    return jsonify({"response": bot_reply})

if __name__ == "__main__":
    app.run(debug=True)