# 🗞 AI Newsletter Digest

A Python-based tool that reads your email newsletters and generates concise, AI-powered summaries — saved as a clean Markdown digest.

---

## 🚀 Features

* 📬 Fetch emails using Gmail API
* 🎯 Filter specific newsletters (e.g., ByteByteGo, Pragmatic Engineer)
* 🧠 Generate summaries using AI (Google Gemini)
* 📝 Save results into a structured `.md` file
* 🔍 Focus on high-quality technical content

---

## 🧩 Architecture

```text
Gmail API → Email Filtering → AI Summarization → Markdown Writer
```

### Components

* `gmail_client.py` → Fetch and filter emails
* `summarizer.py` → AI-based summarization
* `writer.py` → Save summaries to Markdown
* `main.py` → Orchestrates the workflow

---

## ⚙️ Setup

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd newsletter-digest
```

---

### 2. Install dependencies

```bash
pip3 install google-api-python-client google-auth-httplib2 google-auth-oauthlib
pip3 install google-generativeai
```

---

### 3. Setup Gmail API

1. Go to Google Cloud Console
2. Create a project
3. Enable Gmail API
4. Create OAuth credentials (Desktop App)
5. Download `credentials.json` into project root

---

### 4. Add yourself as a test user

In OAuth Consent Screen:

* Add your email under **Test Users**

---

### 5. Get Gemini API key

From: https://aistudio.google.com

Then set:

```bash
export GEMINI_API_KEY="your_api_key_here"
```

---

## ▶️ Running the Project

```bash
python3 main.py
```

On first run:

* Browser opens → login to Gmail
* `token.json` is created automatically

---

## 📄 Output

Generates a Markdown file:

```text
digest.md
```

### Example

```md
# 🗞 AI Newsletter Digest (2026-04-16)

## 📩 ByteByteGo
- Explains rate limiting using token bucket algorithm
- Discusses trade-offs between distributed systems approaches

---

## 📩 Pragmatic Engineer
- Covers AI tooling trends for developers
- Highlights productivity improvements with LLMs
```

---

## 🧠 How It Works

1. Fetch recent emails from Gmail
2. Filter by sender (e.g., ByteByteGo, Pragmatic Engineer)
3. Extract email content
4. Send content to Gemini AI
5. Generate structured summaries
6. Save results in Markdown

---

## ⚠️ Limitations

* HTML emails may contain noise (can be improved with cleaning)
* Depends on Gmail API access
* AI summaries depend on input quality

---

## 🔮 Future Improvements

* ✨ HTML cleaning for better summaries
* 📊 Weekly digest generation
* 🧠 Topic clustering & deduplication
* 🌐 Web UI (React frontend)
* 🤖 MCP / AI agent integration

---

## 💡 Why This Project?

This tool solves a real problem:

> Too many newsletters, too little time.

It converts long-form email content into:

* Quick insights
* Structured knowledge
* Easy-to-read summaries

---

## 🛠 Tech Stack

* Python
* Gmail API
* Google Gemini AI
* Markdown

---

## 🙌 Acknowledgements

* ByteByteGo
* The Pragmatic Engineer
* Google

---

## 📌 Author

Built as a personal productivity + learning tool 🚀
