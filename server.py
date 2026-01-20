import json
import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
from datetime import datetime
from ai_agent import get_ai_agent_response

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)

# ============================================================================
# CORS CONFIGURATION - Allow all cross-origin requests
# ============================================================================
CORS(app)

# ============================================================================
# LOAD CONFIGURATION FROM .env
# ============================================================================
secret_key = os.getenv('SECRET_KEY')
subscribe_key = os.getenv('SUBSCRIBE_KEY')
publish_key = os.getenv('PUBLISH_KEY')

if not secret_key:
    raise ValueError("❌ ERROR: SECRET_KEY not found in .env file!")
if not subscribe_key:
    raise ValueError("❌ ERROR: SUBSCRIBE_KEY not found in .env file!")
if not publish_key:
    raise ValueError("❌ ERROR: PUBLISH_KEY not found in .env file!")

# Display what keys are loaded
print("=" * 70)
print("✅ SERVER STARTING - ALL KEYS LOADED FROM .env")
print("=" * 70)
print("   🔴 SECRET_KEY:     ✓ Loaded")
print("   🟡 SUBSCRIBE_KEY:  ✓ Loaded")
print("   🟢 PUBLISH_KEY:    ✓ Loaded")
print("=" * 70)
print(f"⏰ Started at: {datetime.now()}")
print("=" * 70)

# ============================================================================
# DATABASE
# ============================================================================
DB_FILE = "chat_history.json"

def load_db():
    """Load chat history from JSON file"""
    if not os.path.exists(DB_FILE):
        return {}
    try:
        with open(DB_FILE, 'r') as f:
            return json.load(f)
    except:
        return {}

def save_db(data):
    """Save chat history to JSON file"""
    try:
        with open(DB_FILE, 'w') as f:
            json.dump(data, f, indent=4)
        return True
    except:
        return False

# ============================================================================
# ROUTES
# ============================================================================

@app.route('/', methods=['GET'])
def home():
    """Health check endpoint"""
    return jsonify({
        "status": "ok",
        "message": "Gemini Chat Backend is running",
        "version": "1.0"
    }), 200


@app.route('/chat', methods=['POST', 'OPTIONS'])
def chat():
    """
    Main chat endpoint
    Accepts: POST with JSON body containing message and sessionId
    Returns: JSON response with AI reply
    """
    # Handle CORS preflight
    if request.method == 'OPTIONS':
        return '', 204
    
    try:
        data = request.json
        if not data:
            return jsonify({"error": "No JSON data provided"}), 400
        
        user_message = data.get('message')
        session_id = data.get('sessionId')
        
        if not user_message:
            return jsonify({"error": "No message provided"}), 400
        if not session_id:
            return jsonify({"error": "No sessionId provided"}), 400
        
        # Load database
        db = load_db()
        
        # Initialize session if not exists
        if session_id not in db:
            db[session_id] = []
        
        # Save user message
        db[session_id].append({
            "role": "user",
            "content": user_message,
            "timestamp": datetime.now().isoformat()
        })
        save_db(db)
        
        # Generate response using AI Real Estate Agent (like ChatGPT)
        ai_reply = get_ai_agent_response(user_message)
        
        # Save AI response
        db[session_id].append({
            "role": "assistant",
            "content": ai_reply,
            "timestamp": datetime.now().isoformat()
        })
        save_db(db)
        
        print(f"✓ Chat message saved - Session: {session_id}, Message: {user_message[:50]}...")
        
        return jsonify({
            "reply": ai_reply,
            "sessionId": session_id,
            "timestamp": datetime.now().isoformat()
        }), 200
        
    except Exception as e:
        print(f"❌ Error in /chat: {str(e)}")
        return jsonify({"error": f"Server error: {str(e)}"}), 500


@app.route('/sessions', methods=['GET', 'OPTIONS'])
def get_sessions():
    """Get list of all session IDs"""
    if request.method == 'OPTIONS':
        return '', 204
    
    try:
        db = load_db()
        return jsonify({
            "sessions": list(db.keys()),
            "count": len(db)
        }), 200
    except Exception as e:
        print(f"❌ Error in /sessions: {str(e)}")
        return jsonify({"error": str(e)}), 500


@app.route('/config', methods=['GET', 'OPTIONS'])
def get_config():
    """
    Get public configuration
    SAFE to send to frontend: only returns public key
    NEVER returns: secret_key or subscribe_key
    """
    if request.method == 'OPTIONS':
        return '', 204
    
    try:
        return jsonify({
            "publish_key": publish_key,
            "api_version": "1.0",
            "status": "connected",
            "backend_url": "http://localhost:5000"
        }), 200
    except Exception as e:
        print(f"❌ Error in /config: {str(e)}")
        return jsonify({"error": str(e)}), 500


@app.route('/keys-status', methods=['GET', 'OPTIONS'])
def keys_status():
    """
    Verify all keys are loaded (Debug endpoint)
    Backend only - shows if keys are present
    """
    if request.method == 'OPTIONS':
        return '', 204
    
    try:
        return jsonify({
            "secret_key_loaded": bool(secret_key),
            "subscribe_key_loaded": bool(subscribe_key),
            "publish_key_loaded": bool(publish_key),
            "all_keys_ready": bool(secret_key and subscribe_key and publish_key),
            "status": "All keys ready ✓" if (secret_key and subscribe_key and publish_key) else "Missing keys!"
        }), 200
    except Exception as e:
        print(f"❌ Error in /keys-status: {str(e)}")
        return jsonify({"error": str(e)}), 500


# ============================================================================
# ERROR HANDLERS
# ============================================================================

@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Endpoint not found"}), 404

@app.errorhandler(500)
def server_error(error):
    return jsonify({"error": "Internal server error"}), 500


# ============================================================================
# RUN SERVER
# ============================================================================

if __name__ == '__main__':
    print("\n🚀 Starting Gemini Chat Backend Server...")
    print("📍 URL: http://127.0.0.1:5001")
    print("🔗 CORS: Enabled for all origins")
    print("\nPress CTRL+C to stop the server\n")
    
    app.run(
        host='0.0.0.0',
        port=5001,
        debug=True,
        use_reloader=True
    )
