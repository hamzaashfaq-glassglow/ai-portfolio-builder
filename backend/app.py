import re
import json
import requests
from flask import Flask, request, jsonify, Response, stream_with_context
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3:latest"


def build_prompt(data):
    return f"""You are a professional portfolio writer. Generate a portfolio for this person.

Name: {data.get("name", "")}
Skills: {data.get("skills", "")}
Projects: {data.get("projects", "")}
Experience: {data.get("experience", "")}
Career Goals: {data.get("goals", "")}

You MUST respond with ONLY a raw JSON object. No markdown. No code fences. No explanation. No text before or after. Start your response with {{ and end with }}.

The JSON must have exactly these fields:
{{
  "tagline": "one liner personal brand statement",
  "about": "3-4 sentence professional about me",
  "linkedin_summary": "recruiter-friendly LinkedIn about section",
  "skills": ["skill1", "skill2"],
  "projects": [
    {{
      "title": "project name",
      "description": "professional description",
      "impact": "what it achieved or demonstrated"
    }}
  ]
}}"""


def extract_json(text):
    text = text.strip()

    # Strip markdown fences
    text = re.sub(r"^```(?:json)?\s*", "", text)
    text = re.sub(r"\s*```$", "", text)
    text = text.strip()

    # Direct parse
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass

    # Find the outermost { ... } block
    match = re.search(r"\{[\s\S]*\}", text)
    if match:
        try:
            return json.loads(match.group())
        except json.JSONDecodeError:
            pass

    return None


@app.route("/generate", methods=["POST"])
def generate():
    body = request.get_json(force=True)

    for field in ["name", "skills", "projects", "experience", "goals"]:
        if not body.get(field, "").strip():
            return jsonify({"error": f"Field '{field}' is required."}), 400

    prompt = build_prompt(body)

    def stream():
        try:
            resp = requests.post(
                OLLAMA_URL,
                json={"model": MODEL, "prompt": prompt, "stream": True, "format": "json"},
                stream=True,
                timeout=180,
            )
        except requests.exceptions.ConnectionError:
            yield f"data: {json.dumps({'error': 'Ollama is not running. Start it with: ollama serve'})}\n\n"
            return
        except requests.exceptions.Timeout:
            yield f"data: {json.dumps({'error': 'Request timed out. Try again.'})}\n\n"
            return

        if resp.status_code != 200:
            try:
                detail = resp.json().get("error", resp.text[:200])
            except Exception:
                detail = resp.text[:200]
            yield f"data: {json.dumps({'error': f'Ollama error {resp.status_code}: {detail}'})}\n\n"
            return

        full_text = ""
        for line in resp.iter_lines():
            if not line:
                continue
            try:
                chunk = json.loads(line)
            except json.JSONDecodeError:
                continue

            token = chunk.get("response", "")
            full_text += token

            # Send token to frontend for live display
            yield f"data: {json.dumps({'token': token})}\n\n"

            if chunk.get("done"):
                portfolio = extract_json(full_text)
                if portfolio:
                    yield f"data: {json.dumps({'done': True, 'portfolio': portfolio})}\n\n"
                else:
                    print("RAW OLLAMA OUTPUT:\n", full_text[:500])
                    yield f"data: {json.dumps({'done': True, 'error': 'AI returned malformed JSON. Please try again.', 'raw': full_text[:300]})}\n\n"

    return Response(
        stream_with_context(stream()),
        mimetype="text/event-stream",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
    )


if __name__ == "__main__":
    app.run(debug=True, port=5000)
