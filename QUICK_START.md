# ⚡ QUICK START - 5 Minutes

## 1️⃣ Get Gemini Key (2 mins)

```bash
# Go here in browser:
https://aistudio.google.com/app/apikeys

# Click: Create API Key
# Copy the key (starts with AIza...)
```

## 2️⃣ Add to `.env` (1 min)

Open `.env` file and replace:
```
GEMINI_API_KEY=AIzaSyB-YOUR-GEMINI-API-KEY-HERE
```

With your real key:
```
GEMINI_API_KEY=AIzaSyBf_k9N2x3z...YourActualKey...
```

Save file.

## 3️⃣ Start Servers (1 min)

**Terminal 1 - Backend:**
```bash
cd /Users/shubhamzende/Desktop/smart-chat
.venv/bin/python3 server.py
```

**Terminal 2 - Frontend:**
```bash
cd /Users/shubhamzende/Desktop/smart-chat
.venv/bin/python3 -m http.server 8000
```

## 4️⃣ Test (1 min)

1. Open: http://localhost:8000
2. Type: "Show me 3 bedroom homes"
3. Should work! ✅

---

## 📊 What's New

| Feature | Status |
|---------|--------|
| OpenAI Support | ✅ |
| Gemini Support | ✅ |
| Model Switcher | ✅ |
| Error Handling | ✅ |
| SQLite Database | ✅ |
| Logging | ✅ |
| Fallback System | ✅ |

---

## 🆘 Issues?

**Not working?**
```bash
# Check logs
tail -f chat_server.log

# Kill old processes
lsof -ti:5001,8000 | xargs kill -9

# Restart servers
```

**Still stuck?**
- Check Gemini key is correct
- Verify .env file saved
- Check internet connection

---

## 📚 Full Guides

- [USER_SETUP_GUIDE.md](USER_SETUP_GUIDE.md) - Complete step-by-step
- [IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md) - Technical details

---

## ✅ Done?

Let me know when it's working! Then I can:
- Add more AI providers (Claude, Ollama)
- Enable rate limiting
- Add user authentication
- Deploy to production

**You're 5 minutes away from completion!** 🚀
