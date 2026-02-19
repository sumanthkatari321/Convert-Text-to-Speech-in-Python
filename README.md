# first ai application

A simple AI app built from scratch in Python.

## What this project includes
- `app.py`: command-line AI assistant.
- OpenAI integration if `OPENAI_API_KEY` is configured.
- Local fallback responses so it still runs without an API key.

## 1) Setup
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 2) Configure environment
```bash
cp .env.example .env
# edit .env and set OPENAI_API_KEY
```

## 3) Run
```bash
python app.py
```

## Push to GitHub as "first ai application"
If you want the GitHub repo name to be `first-ai-application`, create it on GitHub and run:

```bash
git remote add origin git@github.com:<your-username>/first-ai-application.git
git branch -M main
git push -u origin main
```

If using HTTPS:
```bash
git remote add origin https://github.com/<your-username>/first-ai-application.git
git branch -M main
git push -u origin main
```
