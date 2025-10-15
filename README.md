# 🔥 Deckai Battle Log Scraper

A web application that scrapes battle log data from https://deckai.app/battle-log using the Firecrawl API.

## 📥 Download & Run on Your PC

### Step 1: Download This Project

**Option A: Download Files Manually**
1. Copy all files from this Replit to your PC
2. Create the following folder structure:
```
deckai-scraper/
├── app.py
├── templates/
│   └── index.html
├── .env
└── requirements.txt
```

**Option B: Use Git**
If you have Git installed, run in your terminal:
```bash
git clone <your-replit-git-url>
```

### Step 2: Install Python Dependencies

Make sure you have **Python 3.11 or higher** installed. Then run:

```bash
pip install flask firecrawl-py python-dotenv
```

Or use the requirements.txt file (create one if needed):
```bash
pip install -r requirements.txt
```

### Step 3: Configure Your Environment

Create a `.env` file in the project root with your secrets:

```
FIRECRAWL_API_KEY=your_firecrawl_api_key_here
DECKAI_SESSION_COOKIE=your_session_cookie_here
DEBUG=False
```

**Important:** Replace with your actual values:
- `FIRECRAWL_API_KEY` - Get from https://firecrawl.dev
- `DECKAI_SESSION_COOKIE` - Your `__Secure-next-auth.session-token` cookie value from deckai.app

### Step 4: Run the Application

```bash
python app.py
```

Then open your browser to: **http://localhost:5000**

## 🎯 Features

- ✅ One-click scraping of your battle log
- ✅ View results in Markdown, HTML, or JSON format
- ✅ Download exported data in multiple formats:
  - 📥 Markdown (.md) - Clean, readable format
  - 📥 HTML (.html) - Full page structure
  - 📥 JSON (.json) - All data including metadata
- ✅ Secure authentication using session cookies
- ✅ Beautiful, responsive UI with Tailwind CSS

## 📁 Project Files

- `app.py` - Main Flask application
- `templates/index.html` - Web interface
- `.env` - Your configuration (not included, create it yourself)
- `requirements.txt` - Python dependencies

## 🔐 Getting Your Session Cookie

1. Go to https://deckai.app and log in
2. Open browser DevTools (F12)
3. Go to Application/Storage → Cookies
4. Find `__Secure-next-auth.session-token`
5. Copy its value to your `.env` file

**Note:** Session cookies expire periodically, so you'll need to update this value when it stops working.

## 🐛 Troubleshooting

**"Module not found" errors:**
```bash
pip install flask firecrawl-py python-dotenv
```

**Port 5000 already in use:**
Edit `app.py` and change port number:
```python
app.run(host='0.0.0.0', port=8080, debug=DEBUG_MODE)
```

**Authentication fails:**
- Your session cookie may have expired
- Get a fresh cookie from deckai.app
- Update your `.env` file

## 📝 License

Free to use for personal projects!
