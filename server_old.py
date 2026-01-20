import json
import os
from flask import Flask, request, jsonify, make_response
from flask_cors import CORS
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)

# Enable CORS - Allow all origins, methods, and headers
CORS(app, 
     origins="*",
     allow_headers=["Content-Type", "Authorization"],
     methods=["GET", "POST", "OPTIONS"])

# Alternative: Add manual CORS headers to every response
@app.after_request
def after_request(response):
    response.headers.add('Access-Control-Allow-Origin', '*')
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type,Authorization')
    response.headers.add('Access-Control-Allow-Methods', 'GET,PUT,POST,DELETE,OPTIONS')
    return response

# --- CONFIGURATION ---
# Load the three keys from .env file (SECURE & PRODUCTION-READY)
secret_key = os.getenv('SECRET_KEY')
subscribe_key = os.getenv('SUBSCRIBE_KEY')
publish_key = os.getenv('PUBLISH_KEY')

if not secret_key:
    raise ValueError("❌ ERROR: SECRET_KEY not found in .env file! Add your SECRET_KEY to .env first.")

if not subscribe_key:
    raise ValueError("❌ ERROR: SUBSCRIBE_KEY not found in .env file! Add your SUBSCRIBE_KEY to .env first.")

if not publish_key:
    raise ValueError("❌ ERROR: PUBLISH_KEY not found in .env file! Add your PUBLISH_KEY to .env first.")

# Display what keys are loaded (for debugging)
print("=" * 70)
print("✅ ALL KEYS LOADED FROM .env")
print("=" * 70)
print("   🔴 SECRET_KEY:     Loaded (private - backend only)")
print("   🟡 SUBSCRIBE_KEY:  Loaded (confidential - backend only)")
print("   🟢 PUBLISH_KEY:    Loaded (public - can share with frontend)")
print("=" * 70)

# Store keys for use in routes
API_KEYS = {
    'secret': secret_key,
    'subscribe': subscribe_key,
    'publish': publish_key
}

# For now, we're using Pub/Sub pattern (PubNub or similar)
# Secret key is used for backend operations
# Subscribe key is used for subscription management
# Publish key is used for publishing messages

# Note: If using OpenAI, use the SECRET_KEY
# client = OpenAI(api_key=secret_key) 

# Simple file-based database for this MVP
DB_FILE = "chat_history.json"

def load_db():
    if not os.path.exists(DB_FILE):
        return {}
    with open(DB_FILE, 'r') as f:
        return json.load(f)

def save_db(data):
    with open(DB_FILE, 'w') as f:
        json.dump(data, f, indent=4)

@app.route('/chat', methods=['POST', 'OPTIONS'])
def chat():
    # Handle CORS preflight request
    if request.method == 'OPTIONS':
        return '', 204
    
    try:
        data = request.json
        if not data:
            return jsonify({"error": "No data provided"}), 400
        
        user_message = data.get('message')
        current_session_id = data.get('sessionId')
        
        if not user_message or not current_session_id:
            return jsonify({"error": "Missing message or sessionId"}), 400
        
        # Get reference session if provided
        ref_session_id = data.get('referenceSessionId')
        
        db = load_db()
        
        # Initialize session if not exists
        if current_session_id not in db:
            db[current_session_id] = []

        # Construct the System Prompt
        system_instruction = "You are a helpful AI assistant."
        
        # Inject context from previous session if provided
        if ref_session_id and ref_session_id in db:
            old_context = db[ref_session_id]
            context_str = "\n".join([f"{msg['role']}: {msg['content']}" for msg in old_context])
            system_instruction += f"\n\n[CONTEXT FROM PREVIOUS SESSION {ref_session_id}]:\n{context_str}\n[END CONTEXT]"
            print(f"✓ Injecting context from {ref_session_id}...")

        # Save user message to history
        db[current_session_id].append({"role": "user", "content": user_message})
        save_db(db)
        
        # For now, return a simple echo response
        # In production, you would call OpenAI API here using secret_key
        ai_reply = f"Echo: {user_message}"
        
        # Save AI response to history
        db[current_session_id].append({"role": "assistant", "content": ai_reply})
        save_db(db)

        return jsonify({"reply": ai_reply}), 200
        
    except Exception as e:
        print(f"❌ Error in /chat: {str(e)}")
        return jsonify({"error": f"Server error: {str(e)}"}), 500

@app.route('/sessions', methods=['GET', 'OPTIONS'])
def get_sessions():
    if request.method == 'OPTIONS':
        return '', 204
    db = load_db()
    return jsonify(list(db.keys())), 200

@app.route('/config', methods=['GET', 'OPTIONS'])
def get_config():
    """
    Frontend-safe endpoint to return public keys and configuration
    
    SAFE to send to frontend:
    - publish_key (public key - can be exposed)
    
    NEVER send to frontend:
    - secret_key (private - backend only)
    - subscribe_key (confidential - backend only)
    """
    if request.method == 'OPTIONS':
        return '', 204
    
    return jsonify({
        "publish_key": publish_key,
        "api_version": "1.0",
        "status": "connected"
    }), 200

@app.route('/keys-status', methods=['GET', 'OPTIONS'])
def keys_status():
    """
    Backend-only endpoint to verify all keys are loaded
    This is for debugging purposes - do NOT expose publicly
    """
    if request.method == 'OPTIONS':
        return '', 204
    
    return jsonify({
        "secret_key_loaded": bool(secret_key),
        "subscribe_key_loaded": bool(subscribe_key),
        "publish_key_loaded": bool(publish_key),
        "status": "All keys ready" if (secret_key and subscribe_key and publish_key) else "Missing keys!"
    }), 200

if __name__ == '__main__':
    app.run(port=5000, debug=True)