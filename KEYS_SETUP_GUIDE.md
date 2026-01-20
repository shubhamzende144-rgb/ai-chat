# 🔑 API KEYS SETUP GUIDE - STEP BY STEP

## Your Three Keys Explained

You have three keys from your dashboard:
1. **Secret Key** - Private authentication credential
2. **Subscribe Key** - Subscription/tier identifier  
3. **Publish Key** - Public key for shared operations

---

## 📍 STEP 1: Where Each Key Goes

### ✅ File: `.env` (Backend Configuration)
```env
SECRET_KEY=sec-c-NDczYjViMjQtYzI1ZS00Zjk2LWIwOGQtYmE1NWU1NTA4MWM1
SUBSCRIBE_KEY=sub-c-40850293-9576-421c-89d6-7bae8e80b833
PUBLISH_KEY=pub-c-b7d24f87-46fc-4f1f-be6f-92bdb7a5731b
```
**Status:** ✅ Already added!

---

## 📍 STEP 2: How Backend Uses Them

### File: `server.py` (Backend)
```python
# All three keys loaded from .env
secret_key = os.getenv('SECRET_KEY')
subscribe_key = os.getenv('SUBSCRIBE_KEY')
publish_key = os.getenv('PUBLISH_KEY')

# Backend stores all three
API_KEYS = {
    'secret': secret_key,        # ← Private - Backend operations only
    'subscribe': subscribe_key,  # ← Confidential - Backend operations only
    'publish': publish_key       # ← Public - Can share with frontend
}
```

**Endpoints:**
- `GET /config` → Returns ONLY publish_key (safe for frontend)
- `GET /keys-status` → Shows if all keys loaded (backend debug only)
- `POST /chat` → Uses secret_key for API calls

**Status:** ✅ Already configured!

---

## 📍 STEP 3: How Frontend Accesses Keys

### File: `script.js` (Frontend)
```javascript
// Frontend fetches PUBLIC key from backend
let PUBLISH_KEY = ''; // Fetched from /config endpoint

async function loadConfig() {
    const response = await fetch('http://localhost:5000/config');
    const config = await response.json();
    PUBLISH_KEY = config.publish_key; // Only gets public key
}

// NEVER stores these in frontend:
// - SECRET_KEY (private)
// - SUBSCRIBE_KEY (confidential)
```

**Status:** ✅ Already configured!

---

## 🚀 STEP 4: How to Run

### Terminal 1 - Start Backend
```bash
cd /Users/shubhamzende/Desktop/smart-chat
python server.py
```

**Expected Output:**
```
======================================================================
✅ ALL KEYS LOADED FROM .env
======================================================================
   🔴 SECRET_KEY:     Loaded (private - backend only)
   🟡 SUBSCRIBE_KEY:  Loaded (confidential - backend only)
   🟢 PUBLISH_KEY:    Loaded (public - can share with frontend)
======================================================================
 * Running on http://127.0.0.1:5000
```

### Terminal 2 - Start Frontend
```bash
python -m http.server 8000
```

**Expected Output:**
```
Serving HTTP on 0.0.0.0 port 8000
```

### Browser
```
http://localhost:8000
```

---

## 🔒 Security Summary

| Key | Location | Backend | Frontend | Safe? |
|-----|----------|---------|----------|-------|
| **Secret Key** | .env + server.py | ✅ Yes | ❌ No | 🔴 Private |
| **Subscribe Key** | .env + server.py | ✅ Yes | ❌ No | 🟡 Confidential |
| **Publish Key** | .env + server.py + sent to frontend via /config | ✅ Yes | ✅ Yes | 🟢 Public |

---

## ✅ Verification Checklist

- [ ] `.env` has all three keys filled in
- [ ] `server.py` loads all three keys on startup
- [ ] `python server.py` shows "ALL KEYS LOADED" message
- [ ] `http://localhost:5000/keys-status` shows all keys loaded
- [ ] `http://localhost:5000/config` returns only publish_key
- [ ] Frontend opens at `http://localhost:8000`
- [ ] Chat works and connects to backend

---

## 🧪 Test the Setup

### Test 1: Verify Backend Keys Loaded
```bash
curl http://localhost:5000/keys-status
```

**Expected Response:**
```json
{
  "secret_key_loaded": true,
  "subscribe_key_loaded": true,
  "publish_key_loaded": true,
  "status": "All keys ready"
}
```

### Test 2: Verify Frontend Can Access Public Key
```bash
curl http://localhost:5000/config
```

**Expected Response:**
```json
{
  "publish_key": "pub-c-b7d24f87-46fc-4f1f-be6f-92bdb7a5731b",
  "api_version": "1.0",
  "status": "connected"
}
```

### Test 3: Send a Chat Message
Go to `http://localhost:8000` and send a message. It should:
1. Send to backend `/chat` endpoint
2. Backend uses SECRET_KEY for authentication
3. Response comes back to frontend

---

## 📂 File Structure

```
smart-chat/
├── .env                    ← All three keys here ✅
├── server.py               ← Loads keys, uses them in backend ✅
├── script.js               ← Fetches only public key from /config ✅
├── index.html              ← Frontend UI
├── chat_history.json       ← Auto-created chat database
└── .gitignore              ← Protects .env from Git
```

---

## 🆘 Troubleshooting

### Error: "SECRET_KEY not found in .env file"
**Fix:** Make sure you added all three keys to `.env`
```env
SECRET_KEY=your_secret_key_here
SUBSCRIBE_KEY=your_subscribe_key_here
PUBLISH_KEY=your_publish_key_here
```

### Keys showing as loaded but chat doesn't work
**Fix:** Restart backend
```bash
# Stop current: Ctrl+C
# Start new:
python server.py
```

### Frontend says "cannot connect to backend"
**Fix:** Make sure both servers are running
- Terminal 1: `python server.py` (should show port 5000)
- Terminal 2: `python -m http.server 8000` (should show port 8000)

---

## 🎉 You're All Set!

All three keys are now:
- ✅ Stored securely in `.env`
- ✅ Loaded by backend
- ✅ Public key shared safely with frontend
- ✅ Private keys kept secret in backend

Start chatting! 🚀
