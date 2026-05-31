# AI Portfolio Builder

Generate a professional portfolio, about section, and LinkedIn summary in seconds using Llama 3 running locally via Ollama.

## Prerequisites

- [Ollama](https://ollama.com/) installed
- Python 3.9+
- Node.js 18+

## Setup

### 1. Install and start Ollama

```bash
ollama pull llama3
ollama serve        # keep this running in a terminal
```

### 2. Backend

```bash
cd backend
pip install -r requirements.txt
python app.py
```

The Flask API will be available at `http://localhost:5000`.

### 3. Frontend

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:3000` in your browser.

## Usage

1. Fill in your name, skills, projects, experience, and career goals.
2. Click **Generate Portfolio**.
3. View your generated hero section, about me, skill badges, project cards, and LinkedIn summary.
4. Copy your LinkedIn summary with one click.
5. Click **Regenerate** to start over with new inputs.

## Troubleshooting

| Error | Fix |
|-------|-----|
| "Ollama is not running" | Run `ollama serve` in a terminal |
| "Could not connect to the server" | Run `python app.py` in `backend/` |
| "AI returned malformed JSON" | Click Regenerate — Llama occasionally mis-formats; retry usually works |
| Port conflict | Change port in `backend/app.py` and `frontend/vite.config.js` |
