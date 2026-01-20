# AI Coding Agent Instructions: Smart Chat

## Project Overview
A minimal Flask-based chat application with a unique **context-reference feature**: users can reference previous chat sessions to inject their conversation history as system context into new sessions. This enables multi-session continuity without storing full conversation trees.

**Stack**: Python (Flask) backend + vanilla JavaScript frontend + JSON file-based storage + OpenAI API

## Architecture

### Backend (`server.py`)
- **Flask app** on `localhost:5000` with CORS enabled
- **Three main flows**:
  1. **POST /chat**: Accepts `{message, sessionId, referenceSessionId}`. Constructs system prompt with optional historical context, calls OpenAI GPT-4o-mini, saves to JSON DB
  2. **GET /sessions**: Returns list of all session IDs for sidebar population
  3. **Message history**: Limited to last 10 messages per request (cost optimization)

### Frontend (`index.html`)
- **Two-pane layout**: Sidebar (session history) + main chat area
- **Core logic**: Tracks `currentSessionId` (timestamp-based), sends `referenceSessionId` when user selects prior context
- **Auto-refresh**: Sessions reload after each message to reflect new entries

### Data Storage
- **chat_history.json**: Flat dictionary `{sessionId: [{role, content}, ...], ...}`
- **No schema validation**: Assumes clean role/content structure; garbage in = garbage out

## Key Patterns & Implementation Notes

### System Prompt Injection (The "Secret Sauce")
When `referenceSessionId` is provided and exists in DB:
```python
context_str = "\n".join([f"{msg['role']}: {msg['content']}" for msg in old_context])
system_instruction += f"\n\n[CONTEXT FROM PREVIOUS SESSION {ref_session_id}]:\n{context_str}\n[END CONTEXT]"
```
This appends full prior conversation as text to the system prompt—simple but effective for multi-session continuity.

### Session Management
- Session IDs are `"session_" + Date.now()` (timestamp-based, not UUIDs)
- No session deletion or expiry; DB grows indefinitely (MVP limitation)

### Cost Optimization
Messages sent to OpenAI are limited to last 10: `db[current_session_id][-10:]`. This prevents runaway context window costs while keeping some history.

## Development Workflows

### Running Locally
```bash
python server.py  # Starts Flask dev server on port 5000
```
Then open `index.html` in browser (or use `python -m http.server 8000` for a test server).

### API Key Setup
Replace placeholder in `server.py` line 11:
```python
client = OpenAI(api_key="your-actual-key-here")
```
**Security note**: Never commit real keys; use environment variables (`os.getenv('OPENAI_API_KEY')`) for production.

### Testing Flows
1. **Single session**: Send messages, verify they accumulate in sidebar
2. **Context reference**: Create two sessions, reference session-1 in session-2, check that prior messages appear in AI's system prompt
3. **Fetch sessions**: Verify `/sessions` returns all created IDs

## Critical Files & What They Do
- [server.py](server.py): Main backend; all API logic and DB access here
- [index.html](index.html): UI controller; handles session creation, message sending, context selection
- `chat_history.json`: Runtime database (created on first /chat call)

## Common Pitfalls & Extension Points

### Pitfalls
- **API key exposure**: Keys in source code (currently hardcoded)—fix by using env vars
- **No DB cleanup**: Sessions never expire; long-term use will grow JSON file indefinitely
- **No error handling**: Malformed requests or OpenAI timeouts crash silently

### Extensions
- Add session labels (user-provided names instead of timestamps)
- Implement session deletion/archival endpoints
- Switch from JSON to lightweight SQLite for scalability
- Add streaming responses (currently waits for full OpenAI response)
- Support multiple AI models selector in UI

## Conventions
- **Session ID format**: `"session_" + timestamp` (not UUIDs)
- **Message structure**: Always `{role: string, content: string}` in history
- **System prompt design**: Raw text injection via newlines; no structured metadata
- **Frontend messaging**: POST JSON, expect `{reply: string}` response

## Environment & Dependencies
```
Flask
Flask-CORS
OpenAI (Python client)
Vanilla JS (no frameworks)
```

No requirements.txt or package manager config—likely installed via `pip install`.
