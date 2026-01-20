"""
Enhanced Flask Server with Multi-Provider AI Support
Features: OpenAI + Google Gemini, Error Handling, SQLite Database, Logging
"""

import json
import os
import logging
import sqlite3
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
from datetime import datetime, timedelta
import traceback

# ============================================================================
# CONFIGURATION & LOGGING
# ============================================================================

load_dotenv()

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('chat_server.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)

# ============================================================================
# ENVIRONMENT VARIABLES
# ============================================================================

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
DEFAULT_MODEL = os.getenv('DEFAULT_MODEL', 'openai')
DB_FILE = 'chat_history.db'

# Other keys (for backward compatibility)
SECRET_KEY = os.getenv('SECRET_KEY')
SUBSCRIBE_KEY = os.getenv('SUBSCRIBE_KEY')
PUBLISH_KEY = os.getenv('PUBLISH_KEY')

logger.info("=" * 70)
logger.info("✅ ENHANCED SERVER STARTING")
logger.info("=" * 70)
logger.info(f"   OpenAI Key:     {'✓ Loaded' if OPENAI_API_KEY else '✗ Missing'}")
logger.info(f"   Gemini Key:     {'✓ Loaded' if GEMINI_API_KEY else '✗ Missing'}")
logger.info(f"   Default Model:  {DEFAULT_MODEL}")
logger.info(f"   Database:       {DB_FILE} (SQLite)")
logger.info("=" * 70)

# ============================================================================
# DATABASE INITIALIZATION (SQLite)
# ============================================================================

def init_db():
    """Initialize SQLite database"""
    try:
        conn = sqlite3.connect(DB_FILE)
        cursor = conn.cursor()
        
        # Create sessions table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS sessions (
                id TEXT PRIMARY KEY,
                created_at TIMESTAMP,
                updated_at TIMESTAMP,
                model TEXT DEFAULT 'openai'
            )
        ''')
        
        # Create messages table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT,
                role TEXT,
                content TEXT,
                timestamp TIMESTAMP,
                FOREIGN KEY(session_id) REFERENCES sessions(id)
            )
        ''')
        
        conn.commit()
        conn.close()
        logger.info("✓ SQLite database initialized")
        return True
    except Exception as e:
        logger.error(f"✗ Database init failed: {str(e)}")
        return False

# Initialize database on startup
init_db()

def get_db_connection():
    """Get SQLite database connection"""
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

def save_message(session_id, role, content, model='openai'):
    """Save message to SQLite database"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Ensure session exists
        cursor.execute('SELECT * FROM sessions WHERE id = ?', (session_id,))
        if not cursor.fetchone():
            cursor.execute(
                'INSERT INTO sessions (id, created_at, updated_at, model) VALUES (?, ?, ?, ?)',
                (session_id, datetime.now(), datetime.now(), model)
            )
        else:
            # Update timestamp
            cursor.execute(
                'UPDATE sessions SET updated_at = ? WHERE id = ?',
                (datetime.now(), session_id)
            )
        
        # Save message
        cursor.execute(
            'INSERT INTO messages (session_id, role, content, timestamp) VALUES (?, ?, ?, ?)',
            (session_id, role, content, datetime.now())
        )
        
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        logger.error(f"✗ Failed to save message: {str(e)}")
        return False

def get_session_history(session_id, limit=10):
    """Get session message history from SQLite"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute(
            'SELECT role, content FROM messages WHERE session_id = ? ORDER BY timestamp DESC LIMIT ?',
            (session_id, limit)
        )
        
        messages = [{'role': row[0], 'content': row[1]} for row in reversed(cursor.fetchall())]
        conn.close()
        return messages
    except Exception as e:
        logger.error(f"✗ Failed to get history: {str(e)}")
        return []

# ============================================================================
# AI PROVIDERS
# ============================================================================

def get_openai_response(user_message, session_history):
    """Get response from OpenAI"""
    try:
        from openai import OpenAI, RateLimitError, APIConnectionError, AuthenticationError
        
        if not OPENAI_API_KEY:
            return None, "OpenAI API key not configured"
        
        client = OpenAI(api_key=OPENAI_API_KEY)
        
        # Build messages
        messages = [
            {"role": "system", "content": "You are an expert Real Estate Agent AI. Help people find homes and answer real estate questions."}
        ]
        
        # Add history
        for msg in session_history[-5:]:  # Last 5 messages
            messages.append(msg)
        
        # Add current message
        messages.append({"role": "user", "content": user_message})
        
        # Call API
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            temperature=0.7,
            max_tokens=1000
        )
        
        logger.info("✓ OpenAI response successful")
        return response.choices[0].message.content, None
    
    except RateLimitError:
        logger.warning("OpenAI rate limit exceeded")
        return None, "Rate limit"
    except APIConnectionError:
        logger.warning("OpenAI connection error")
        return None, "Connection error"
    except AuthenticationError:
        logger.error("OpenAI authentication failed")
        return None, "Auth failed"
    except Exception as e:
        logger.error(f"OpenAI error: {str(e)}")
        return None, str(e)

def get_gemini_response(user_message, session_history):
    """Get response from Google Gemini"""
    try:
        import google.generativeai as genai
        
        if not GEMINI_API_KEY:
            return None, "Gemini API key not configured"
        
        genai.configure(api_key=GEMINI_API_KEY)
        model = genai.GenerativeModel('gemini-1.5-pro')
        
        # Build conversation
        system_prompt = "You are an expert Real Estate Agent AI. Help people find homes and answer real estate questions."
        
        # Format messages
        conversation = f"{system_prompt}\n\n"
        for msg in session_history[-5:]:  # Last 5 messages
            role = "Agent" if msg['role'] == 'assistant' else 'User'
            conversation += f"{role}: {msg['content']}\n"
        
        conversation += f"User: {user_message}\nAgent:"
        
        response = model.generate_content(conversation)
        
        logger.info("✓ Gemini response successful")
        return response.text, None
    
    except Exception as e:
        logger.error(f"Gemini error: {str(e)}")
        return None, str(e)

def get_ai_response(user_message, model='openai', session_history=None):
    """Get response from selected AI provider with fallback"""
    if session_history is None:
        session_history = []
    
    logger.info(f"Using model: {model}")
    
    # Try primary model
    if model == 'openai':
        response, error = get_openai_response(user_message, session_history)
        if response:
            return response, 'openai'
        
        # Fallback to Gemini
        logger.info("OpenAI failed, falling back to Gemini...")
        response, error = get_gemini_response(user_message, session_history)
        if response:
            return response, 'gemini'
    
    elif model == 'gemini':
        response, error = get_gemini_response(user_message, session_history)
        if response:
            return response, 'gemini'
        
        # Fallback to OpenAI
        logger.info("Gemini failed, falling back to OpenAI...")
        response, error = get_openai_response(user_message, session_history)
        if response:
            return response, 'openai'
    
    # Both failed - return helpful message
    logger.error(f"Both AI providers failed")
    return None, None

# ============================================================================
# ROUTES
# ============================================================================

@app.route('/', methods=['GET'])
def home():
    """Health check"""
    return jsonify({"status": "ok", "version": "2.0"}), 200

@app.route('/chat', methods=['POST', 'OPTIONS'])
def chat():
    """Main chat endpoint with multi-provider AI support"""
    if request.method == 'OPTIONS':
        return '', 204
    
    try:
        data = request.json
        if not data:
            return jsonify({"error": "No JSON data provided"}), 400
        
        user_message = data.get('message', '').strip()
        session_id = data.get('sessionId', '').strip()
        model = data.get('model', DEFAULT_MODEL).lower()
        
        # Validation
        if not user_message:
            return jsonify({"error": "Message cannot be empty"}), 400
        if not session_id:
            return jsonify({"error": "Session ID required"}), 400
        if model not in ['openai', 'gemini']:
            model = DEFAULT_MODEL  # Use default if invalid
        if len(user_message) > 5000:
            return jsonify({"error": "Message too long (max 5000 characters)"}), 400
        
        # Save user message
        save_message(session_id, 'user', user_message, model)
        
        # Get session history
        history = get_session_history(session_id, limit=10)
        
        # Get AI response with fallback
        ai_response, used_model = get_ai_response(user_message, model, history)
        
        if not ai_response:
            logger.error(f"Failed to get response from both AI providers")
            return jsonify({
                "error": "Failed to get AI response. Please try again later."
            }), 503
        
        # Save AI response
        save_message(session_id, 'assistant', ai_response, used_model)
        
        logger.info(f"✓ Chat complete - Session: {session_id}, Model: {used_model}")
        
        return jsonify({
            "reply": ai_response,
            "sessionId": session_id,
            "model_used": used_model,
            "timestamp": datetime.now().isoformat()
        }), 200
    
    except Exception as e:
        logger.error(f"❌ Chat error: {str(e)}\n{traceback.format_exc()}")
        return jsonify({"error": "Internal server error"}), 500

@app.route('/sessions', methods=['GET', 'OPTIONS'])
def get_sessions():
    """Get all sessions"""
    if request.method == 'OPTIONS':
        return '', 204
    
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT id, created_at, model FROM sessions ORDER BY updated_at DESC')
        sessions = [
            {'id': row[0], 'created_at': row[1], 'model': row[2]}
            for row in cursor.fetchall()
        ]
        
        conn.close()
        logger.info(f"✓ Returned {len(sessions)} sessions")
        return jsonify({"sessions": sessions, "count": len(sessions)}), 200
    
    except Exception as e:
        logger.error(f"Failed to get sessions: {str(e)}")
        return jsonify({"error": str(e)}), 500

@app.route('/config', methods=['GET', 'OPTIONS'])
def get_config():
    """Get server configuration"""
    if request.method == 'OPTIONS':
        return '', 204
    
    return jsonify({
        "available_models": ["openai", "gemini"],
        "default_model": DEFAULT_MODEL,
        "has_openai": bool(OPENAI_API_KEY),
        "has_gemini": bool(GEMINI_API_KEY),
        "database": "sqlite",
        "version": "2.0.0"
    }), 200

@app.route('/health', methods=['GET', 'OPTIONS'])
def health():
    """Health check"""
    if request.method == 'OPTIONS':
        return '', 204
    
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "openai": "✓" if OPENAI_API_KEY else "✗",
        "gemini": "✓" if GEMINI_API_KEY else "✗"
    }), 200

# ============================================================================
# ERROR HANDLERS
# ============================================================================

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({"error": "Endpoint not found"}), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    logger.error(f"Internal error: {str(error)}")
    return jsonify({"error": "Internal server error"}), 500

# ============================================================================
# STARTUP
# ============================================================================

if __name__ == '__main__':
    print("\n" + "="*70)
    print("🚀 ENHANCED AI CHAT SERVER v2.0")
    print("="*70)
    print(f"📍 Running on: http://127.0.0.1:5001")
    print(f"🤖 AI Models: OpenAI + Google Gemini")
    print(f"💾 Database: SQLite ({DB_FILE})")
    print(f"📊 Logs: chat_server.log")
    print("="*70 + "\n")
    
    app.run(
        host='0.0.0.0',
        port=5001,
        debug=True,
        use_reloader=True
    )
