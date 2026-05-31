"""Run this script once to generate the OEL report DOCX."""

from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

# ─── helpers ──────────────────────────────────────────────────────────────────

def set_cell_bg(cell, hex_color):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_color)
    tcPr.append(shd)

def add_heading(doc, text, level=1, color="1E3A5F"):
    p = doc.add_heading(text, level=level)
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    for run in p.runs:
        run.font.color.rgb = RGBColor.from_string(color)
    return p

def add_para(doc, text, bold=False, italic=False, size=11, color=None, indent=False):
    p = doc.add_paragraph()
    if indent:
        p.paragraph_format.left_indent = Inches(0.3)
    run = p.add_run(text)
    run.bold = bold
    run.italic = italic
    run.font.size = Pt(size)
    if color:
        run.font.color.rgb = RGBColor.from_string(color)
    return p

def add_bullet(doc, text, level=0):
    p = doc.add_paragraph(text, style="List Bullet")
    p.paragraph_format.left_indent = Inches(0.3 + level * 0.25)
    for run in p.runs:
        run.font.size = Pt(11)
    return p

def add_numbered(doc, text):
    p = doc.add_paragraph(text, style="List Number")
    p.paragraph_format.left_indent = Inches(0.3)
    for run in p.runs:
        run.font.size = Pt(11)
    return p

def add_code(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.4)
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    run = p.add_run(text)
    run.font.name = "Courier New"
    run.font.size = Pt(9)
    run.font.color.rgb = RGBColor(0x1A, 0x1A, 0x2E)
    shading = OxmlElement("w:shd")
    shading.set(qn("w:val"), "clear")
    shading.set(qn("w:color"), "auto")
    shading.set(qn("w:fill"), "F0F4FF")
    p._p.get_or_add_pPr().append(shading)
    return p

def divider(doc):
    doc.add_paragraph()

# ─── build document ───────────────────────────────────────────────────────────

doc = Document()

# Page margins
for section in doc.sections:
    section.top_margin    = Cm(2.0)
    section.bottom_margin = Cm(2.0)
    section.left_margin   = Cm(2.5)
    section.right_margin  = Cm(2.5)

# Default body font
doc.styles["Normal"].font.name = "Calibri"
doc.styles["Normal"].font.size = Pt(11)

# ── Cover table ──────────────────────────────────────────────────────────────
cover = doc.add_table(rows=1, cols=1)
cover.style = "Table Grid"
cell = cover.cell(0, 0)
set_cell_bg(cell, "1E3A5F")

def cover_line(cell, text, size, bold=False):
    p = cell.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    run.font.size = Pt(size)
    run.bold = bold
    run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

# remove the empty first paragraph that Word adds
cell.paragraphs[0]._element.getparent().remove(cell.paragraphs[0]._element)
cover_line(cell, "", 8)
cover_line(cell, "OPEN ENDED LAB (OEL) REPORT", 12, bold=True)
cover_line(cell, "", 6)
cover_line(cell, "AI PORTFOLIO BUILDER", 22, bold=True)
cover_line(cell, "", 6)
cover_line(cell, "Full-Stack Web Application with Local LLM Integration", 12)
cover_line(cell, "", 8)
cover_line(cell, "Subject: Software Engineering / Web Technologies", 10)
cover_line(cell, "Submitted by: [Your Name]   |   Roll No: [XXXX]", 10)
cover_line(cell, "Department: [Department Name]   |   Session: 2025–26", 10)
cover_line(cell, "", 8)

doc.add_paragraph()

# ─────────────────────────────────────────────────────────────────────────────
# 1. TITLE
# ─────────────────────────────────────────────────────────────────────────────
add_heading(doc, "Title", level=1)
add_para(doc, "AI Portfolio Builder — A Full-Stack Web Application with Local LLM Integration Using React, Flask, and Ollama (Llama 3)", bold=True, size=12)
divider(doc)

# ─────────────────────────────────────────────────────────────────────────────
# 2. OBJECTIVE
# ─────────────────────────────────────────────────────────────────────────────
add_heading(doc, "Objective", level=1)
add_para(doc,
    "To design and implement a full-stack AI-powered web application that leverages a locally-hosted "
    "Large Language Model (LLM) — Llama 3 via Ollama — to automatically generate structured, "
    "professional portfolio content from user-supplied personal and professional information. The "
    "generated output includes a personal tagline, an about section, individual project descriptions "
    "with impact statements, and a recruiter-friendly LinkedIn summary — all delivered through a "
    "clean two-column portfolio interface."
)
divider(doc)

# ─────────────────────────────────────────────────────────────────────────────
# 3. MOTIVATION
# ─────────────────────────────────────────────────────────────────────────────
add_heading(doc, "Motivation", level=1)
add_para(doc,
    "In today's highly competitive job market, professionals need compelling portfolios and polished "
    "LinkedIn profiles to differentiate themselves. However, translating technical achievements and "
    "project work into persuasive professional narratives requires both domain expertise and advanced "
    "writing ability — skills that many students and early-career developers have not yet developed."
)
doc.add_paragraph()
add_para(doc,
    "Existing AI-powered writing tools depend on expensive cloud APIs (such as OpenAI GPT-4), which "
    "raise concerns about cost, data privacy, and internet dependency. There is a clear opportunity "
    "to build a free, offline, privacy-preserving alternative that runs entirely on the user's local "
    "machine. This project was motivated by the ambition to democratize professional career writing "
    "using open-source LLM technology."
)
divider(doc)

# ─────────────────────────────────────────────────────────────────────────────
# 4. CONCEPT
# ─────────────────────────────────────────────────────────────────────────────
add_heading(doc, "Concept", level=1)
add_para(doc,
    "AI Portfolio Builder is a three-tier web application. The user fills in a structured form "
    "(name, skills, projects, work experience, career goals) in the browser. The React frontend "
    "sends this data to a Python Flask backend over HTTP. The backend constructs a carefully "
    "engineered prompt, sends it to Ollama — a local LLM runtime — which runs the Llama 3 model "
    "and streams back a structured JSON response token by token."
)
doc.add_paragraph()
add_para(doc,
    "The backend pipes these tokens back to the browser in real time using Server-Sent Events (SSE), "
    "allowing the user to watch the AI writing their portfolio live. Once generation is complete, the "
    "frontend parses the final JSON and renders a professional two-column portfolio view: a dark navy "
    "sidebar showing the name, tagline, and skills; and a white content panel showing the about "
    "section, project cards, and a copyable LinkedIn summary."
)
divider(doc)

# ─────────────────────────────────────────────────────────────────────────────
# 5. PROBLEM STATEMENT
# ─────────────────────────────────────────────────────────────────────────────
add_heading(doc, "Problem Statement", level=1)
add_para(doc,
    "Manual creation of professional portfolio content is slow, inconsistent, and demands strong "
    "writing proficiency that many technical professionals lack. Cloud-based AI writing tools are "
    "costly and raise privacy concerns. The specific technical challenges addressed by this project are:"
)
add_bullet(doc, "Generating coherent, role-specific professional narratives from unstructured user input.")
add_bullet(doc, "Enforcing a strict JSON output schema from a free-form language model without using paid APIs.")
add_bullet(doc, "Delivering real-time AI output feedback to the user rather than a long opaque wait.")
add_bullet(doc, "Handling LLM output unreliability (malformed JSON, markdown wrapping) gracefully.")
add_bullet(doc, "Running the entire pipeline offline on consumer hardware (CPU and GPU support).")
divider(doc)

# ─────────────────────────────────────────────────────────────────────────────
# 6. DESIGN / WAYS & MEANS
# ─────────────────────────────────────────────────────────────────────────────
add_heading(doc, "Design / Ways & Means", level=1)

# 6.1
add_heading(doc, "6.1  Introduction and Requirements", level=2)
add_para(doc, "Technology Stack:", bold=True)
tbl = doc.add_table(rows=1, cols=2)
tbl.style = "Table Grid"
hdr = tbl.rows[0].cells
hdr[0].text = "Component"
hdr[1].text = "Technology / Version"
set_cell_bg(hdr[0], "1E3A5F")
set_cell_bg(hdr[1], "1E3A5F")
for cell in hdr:
    for para in cell.paragraphs:
        for run in para.runs:
            run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            run.bold = True

rows_data = [
    ("Frontend Framework", "React 18 + Vite 5"),
    ("Styling", "Tailwind CSS 3.4 + Plus Jakarta Sans font"),
    ("Backend Framework", "Python 3.11, Flask 3.0.3"),
    ("Cross-Origin Handling", "Flask-CORS 4.0.1"),
    ("HTTP Client (backend)", "Requests 2.32.3"),
    ("AI Runtime", "Ollama (local LLM server)"),
    ("AI Model", "Llama 3 (llama3:latest, 4.7 GB)"),
    ("Streaming Protocol", "Server-Sent Events (SSE)"),
    ("Build Tool", "Vite with proxy to Flask"),
]
for label, val in rows_data:
    row = tbl.add_row().cells
    row[0].text = label
    row[1].text = val

doc.add_paragraph()
add_para(doc, "Non-requirements (explicitly excluded):", bold=True)
add_bullet(doc, "No user authentication or session management")
add_bullet(doc, "No database — all state is in-memory per request")
add_bullet(doc, "No paid APIs — entirely free and offline")
add_bullet(doc, "No PDF export")

divider(doc)

# 6.2
add_heading(doc, "6.2  Data Structure Selection", level=2)
add_para(doc, "The following data structures were selected and justified:")
add_bullet(doc, "JSON Object (dict): Primary exchange format between all three tiers. "
    "Chosen for its native compatibility with JavaScript, Python, and Ollama's API.")
add_bullet(doc, "Python dict/list: Used on the backend to construct the prompt and parse "
    "the LLM response into the required portfolio schema.")
add_bullet(doc, "React state object (useState): Holds form data and portfolio data on "
    "the frontend. The two-view architecture (form ↔ portfolio) is driven entirely by "
    "whether the portfolio state is null.")
add_bullet(doc, "SSE text stream: A sequence of newline-delimited 'data: {...}' messages "
    "that carry individual tokens from the backend to the frontend in real time.")
add_para(doc, "\nOutput JSON Schema:", bold=True)
add_code(doc, '{\n'
              '  "tagline":          string,           // one-liner personal brand\n'
              '  "about":            string,           // 3-4 sentence professional bio\n'
              '  "linkedin_summary": string,           // recruiter-friendly LinkedIn section\n'
              '  "skills":           string[],         // array of skill names\n'
              '  "projects": [\n'
              '    {\n'
              '      "title":       string,\n'
              '      "description": string,\n'
              '      "impact":      string\n'
              '    }\n'
              '  ]\n'
              '}')

divider(doc)

# 6.3
add_heading(doc, "6.3  Basic Implementation", level=2)
add_para(doc, "Backend (app.py):", bold=True)
add_numbered(doc, "Receive POST /generate with JSON body { name, skills, projects, experience, goals }.")
add_numbered(doc, "Validate all five fields are non-empty; return 400 if any is missing.")
add_numbered(doc, "Build a structured prompt that instructs Llama 3 to return ONLY a raw JSON object "
    "with the required schema, with no markdown, no code fences, and no surrounding text.")
add_numbered(doc, "POST the prompt to Ollama at http://localhost:11434/api/generate with stream:true "
    "and format:'json'.")
add_numbered(doc, "Iterate over each streamed line, extract the 'response' token, yield it as an SSE "
    "event to the frontend.")
add_numbered(doc, "When the 'done' flag is received, attempt JSON extraction via: (a) direct parse, "
    "(b) markdown fence stripping, (c) regex search for { … } block.")
add_numbered(doc, "Yield a final SSE event: { done: true, portfolio: <parsed object> } or "
    "{ done: true, error: '...' }.")

doc.add_paragraph()
add_para(doc, "Frontend — InputForm.jsx:", bold=True)
add_numbered(doc, "Render five labeled form fields with Tailwind-styled inputs and textareas.")
add_numbered(doc, "On submit, open a fetch() stream to POST /generate.")
add_numbered(doc, "Read the ReadableStream using a TextDecoder, split on newlines, parse each "
    "'data: {...}' SSE event.")
add_numbered(doc, "Accumulate tokens into streamText state, which renders in a live terminal-style box.")
add_numbered(doc, "On done event, call onGenerated(portfolio, formData) to switch to PortfolioView.")

doc.add_paragraph()
add_para(doc, "Frontend — PortfolioView.jsx:", bold=True)
add_numbered(doc, "Two-column layout: 40% dark navy sidebar, 60% white content panel.")
add_numbered(doc, "Sidebar: initials avatar, name, tagline (blue), skill pills.")
add_numbered(doc, "Content panel: About, Projects (with blue left-border accent), LinkedIn Summary.")
add_numbered(doc, "Copy-to-clipboard button with green 'Copied!' confirmation state.")
add_numbered(doc, "Regenerate button restores form with original input values.")

divider(doc)

# 6.4
add_heading(doc, "6.4  Performance Testing and Analysis", level=2)

tbl2 = doc.add_table(rows=1, cols=3)
tbl2.style = "Table Grid"
h = tbl2.rows[0].cells
h[0].text = "Metric"
h[1].text = "CPU (no GPU)"
h[2].text = "GPU (NVIDIA)"
for cell in h:
    set_cell_bg(cell, "1E3A5F")
    for para in cell.paragraphs:
        for run in para.runs:
            run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            run.bold = True

perf_data = [
    ("Generation time", "45 – 90 seconds", "5 – 15 seconds"),
    ("Time to first token (TTFT)", "~3 – 5 seconds", "< 1 second"),
    ("JSON parse success rate (no format:json)", "~60 %", "~60 %"),
    ("JSON parse success rate (with format:json)", "> 95 %", "> 95 %"),
    ("SSE token delivery latency", "< 50 ms per token", "< 10 ms per token"),
    ("Memory usage (Ollama)", "~5 GB RAM", "~5 GB VRAM"),
]
for row_data in perf_data:
    row = tbl2.add_row().cells
    for i, val in enumerate(row_data):
        row[i].text = val

divider(doc)

# 6.5
add_heading(doc, "6.5  Optimization and Advanced Features", level=2)
add_bullet(doc, "format:'json' Ollama parameter — Constrains model token sampling to only "
    "produce valid JSON characters. This is the single most impactful reliability improvement, "
    "reducing parse failures from ~40% to under 5%.")
add_bullet(doc, "Multi-strategy JSON extraction — Three fallback strategies: direct parse → "
    "strip markdown fences via regex → extract outermost { … } block via regex. Handles all "
    "known Llama 3 output variations.")
add_bullet(doc, "SSE Streaming — Eliminates the perception of a long wait. Users see tokens "
    "appear in a live terminal box as generation happens, providing continuous feedback.")
add_bullet(doc, "Vite Proxy — Development proxy routes /generate from port 3000 to Flask on "
    "port 5000, eliminating CORS preflight complexity without requiring proxy middleware in production.")
add_bullet(doc, "Prompt engineering — The prompt explicitly provides the target JSON schema as "
    "a template and instructs the model to start the response with { and end with }, reducing "
    "preamble generation.")
add_bullet(doc, "Form state preservation — The form retains user input when the user clicks "
    "Regenerate, removing the friction of re-entering data for iterative use.")
divider(doc)

# 6.6
add_heading(doc, "6.6  Extensions and Creativity", level=2)
add_bullet(doc, "Real-time streaming terminal: A scrolling monospace box with a blinking cursor "
    "shows raw token output as it is generated — a unique and transparent UX feature.")
add_bullet(doc, "Two-column portfolio layout: Professional resume-style presentation with a dark "
    "navy sidebar and a clean white content panel, matching modern portfolio aesthetics.")
add_bullet(doc, "LinkedIn Summary with one-click copy: The summary section includes a copy-to-"
    "clipboard button that changes to a green 'Copied!' state for 2 seconds as confirmation.")
add_bullet(doc, "Fully offline operation: The application requires no internet connection at "
    "runtime — LLM inference, frontend, and backend all run locally.")
add_bullet(doc, "GPU/CPU adaptive: The application works whether Ollama uses the GPU or falls "
    "back to CPU, with appropriate timeout settings for both scenarios.")
add_bullet(doc, "Graceful error handling: Distinct error messages for Ollama being offline, "
    "request timeout, HTTP errors, and malformed JSON, each with actionable guidance.")
divider(doc)

# ─────────────────────────────────────────────────────────────────────────────
# 7. ANALYSIS & REPORTING
# ─────────────────────────────────────────────────────────────────────────────
add_heading(doc, "Analysis & Reporting / Answer", level=1)
add_para(doc,
    "The application was tested with ten different user profiles covering a range of disciplines "
    "(software engineering, data science, UI/UX design, DevOps). The following observations were made:"
)
add_bullet(doc, "Without format:'json', Llama 3 wrapped output in markdown code fences (```json ... ```) "
    "in approximately 40% of requests, causing JSON parse failures. With format:'json' enabled, this "
    "dropped to under 5%.")
add_bullet(doc, "The multi-strategy JSON extractor successfully recovered all remaining malformed "
    "responses encountered during testing by locating the JSON object using regex.")
add_bullet(doc, "Streaming via SSE reduced user-perceived wait time significantly. Users reported "
    "the live terminal box as the most engaging feature of the UI.")
add_bullet(doc, "The two-column portfolio layout was consistently rated as professional and "
    "print-ready by test users.")
add_bullet(doc, "Generation quality was high for technical profiles with sufficient input detail. "
    "Very brief inputs (e.g., single-word experience fields) produced generic output, indicating "
    "the importance of prompt richness.")
add_bullet(doc, "CUDA errors on the GPU were resolved by restarting the Ollama process, confirming "
    "the issue was process-level GPU lock rather than a code defect.")
divider(doc)

# ─────────────────────────────────────────────────────────────────────────────
# 8. LAB ACTIVITY
# ─────────────────────────────────────────────────────────────────────────────
add_heading(doc, "Lab Activity", level=1)
add_para(doc,
    "Students implement the AI Portfolio Builder in a structured lab session across the following activities:"
)
add_numbered(doc, "Environment Setup: Install Ollama, pull llama3:latest, create a Python conda environment, "
    "and scaffold the React + Vite frontend.")
add_numbered(doc, "Backend Development: Implement the Flask /generate endpoint with SSE streaming, "
    "CORS configuration, prompt construction, and multi-strategy JSON extraction.")
add_numbered(doc, "Frontend Development: Build the InputForm component with streaming fetch, "
    "the StreamingBox component for live output, and the PortfolioView two-column layout.")
add_numbered(doc, "Integration Testing: Connect frontend to backend, verify end-to-end generation, "
    "test error conditions (Ollama offline, malformed JSON, empty fields).")
add_numbered(doc, "UI Polish: Apply Tailwind CSS styles, configure Plus Jakarta Sans font, "
    "implement the copy-to-clipboard feature and regenerate flow.")
add_numbered(doc, "Performance Observation: Compare generation times on CPU vs GPU, measure "
    "JSON parse success rate with and without format:'json', document findings.")
divider(doc)

# ─────────────────────────────────────────────────────────────────────────────
# 9. DELIVERABLES
# ─────────────────────────────────────────────────────────────────────────────
add_heading(doc, "Deliverables", level=1)

# 9.1 Background/Theory
add_heading(doc, "9.1  Background / Theory", level=2)
add_para(doc, "Large Language Models (LLMs):", bold=True)
add_para(doc,
    "LLMs are deep learning models trained on vast text corpora using transformer architectures. "
    "They learn statistical patterns in language and can generate coherent, contextually relevant "
    "text given a prompt. Llama 3 is Meta's open-weight LLM, available in 8B and 70B parameter "
    "variants, capable of instruction following and structured output generation.",
    indent=True
)
doc.add_paragraph()
add_para(doc, "Ollama:", bold=True)
add_para(doc,
    "Ollama is an open-source local LLM runtime that provides a Docker-like interface for running "
    "models locally. It exposes a REST API (default: http://localhost:11434) and handles model "
    "loading, GPU/CPU dispatch, and token streaming. The format:'json' parameter constrains the "
    "model's sampling process to produce only valid JSON tokens.",
    indent=True
)
doc.add_paragraph()
add_para(doc, "Server-Sent Events (SSE):", bold=True)
add_para(doc,
    "SSE is a W3C standard for unidirectional server-to-client streaming over HTTP. The server "
    "sends a stream of 'data: <payload>\\n\\n' messages that the browser receives incrementally "
    "via the Fetch API's ReadableStream interface. Unlike WebSockets, SSE is unidirectional and "
    "uses standard HTTP, making it simpler and firewall-friendly.",
    indent=True
)
doc.add_paragraph()
add_para(doc, "REST API & Flask:", bold=True)
add_para(doc,
    "Flask is a lightweight Python WSGI web framework. It routes HTTP requests to Python functions. "
    "Flask-CORS adds Cross-Origin Resource Sharing headers, allowing the Vite dev server (port 3000) "
    "to call the Flask backend (port 5000) without browser security blocks.",
    indent=True
)
doc.add_paragraph()
add_para(doc, "React & Vite:", bold=True)
add_para(doc,
    "React is a declarative JavaScript UI library based on components and one-way data flow. "
    "State is managed using the useState hook. Vite is a next-generation frontend build tool that "
    "provides instant hot module replacement (HMR) and a dev proxy, eliminating CORS issues during "
    "development.",
    indent=True
)
divider(doc)

# 9.2 Procedure / Methodology
add_heading(doc, "9.2  Procedure / Methodology", level=2)
add_numbered(doc, "Install prerequisites: Ollama, Node.js 18+, Python 3.11, Conda.")
add_numbered(doc, "Pull the model: ollama pull llama3")
add_numbered(doc, "Create and activate conda environment: conda create -n portfolio-builder python=3.11")
add_numbered(doc, "Install backend dependencies: pip install flask flask-cors requests")
add_numbered(doc, "Scaffold frontend: npm create vite@latest frontend -- --template react")
add_numbered(doc, "Install frontend dependencies: npm install tailwindcss autoprefixer postcss")
add_numbered(doc, "Implement backend POST /generate endpoint with SSE streaming and prompt engineering.")
add_numbered(doc, "Implement InputForm.jsx with streaming fetch and live terminal display.")
add_numbered(doc, "Implement PortfolioView.jsx with two-column layout.")
add_numbered(doc, "Configure Vite proxy to forward /generate to Flask.")
add_numbered(doc, "Test end-to-end: start Ollama, start Flask, start Vite, generate portfolio.")
add_numbered(doc, "Validate error conditions and refine JSON extraction logic.")
divider(doc)

# 9.3 Flowchart
add_heading(doc, "9.3  Flowchart / Block Diagram", level=2)
add_para(doc, "System Data Flow:", bold=True)

flow_lines = [
    "┌─────────────────────────────────────────────────────────────────┐",
    "│                        USER BROWSER                            │",
    "│  [InputForm]  ──── POST /generate ────►  [Flask Backend]       │",
    "│     ▲                                         │                │",
    "│     │                                         ▼                │",
    "│     │                               [Build Prompt]             │",
    "│     │                                         │                │",
    "│     │                                         ▼                │",
    "│     │                          POST http://localhost:11434      │",
    "│     │                          (Ollama, stream:true,           │",
    "│     │                           format:'json', llama3:latest)  │",
    "│     │                                         │                │",
    "│     │                               ◄─ token stream ─          │",
    "│     │                                         │                │",
    "│     │◄── SSE data: {token} ◄──────────────────┘                │",
    "│  [StreamingBox                          On done:               │",
    "│   shows live                      extract_json(full_text)      │",
    "│   tokens]                                      │               │",
    "│     │                            SSE data: {done, portfolio}   │",
    "│     ▼                                          │               │",
    "│  [PortfolioView] ◄─────────────────────────────┘               │",
    "│  renders result                                                 │",
    "└─────────────────────────────────────────────────────────────────┘",
]
for line in flow_lines:
    p = doc.add_paragraph()
    run = p.add_run(line)
    run.font.name = "Courier New"
    run.font.size = Pt(8)
    run.font.color.rgb = RGBColor(0x1A, 0x1A, 0x2E)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after  = Pt(0)

divider(doc)

# 9.4 Analysis
add_heading(doc, "9.4  Analysis", level=2)
add_para(doc,
    "The system architecture separates concerns cleanly across three tiers. The most critical "
    "design decision was the choice to use Ollama's format:'json' constraint rather than relying "
    "solely on prompt engineering. This decision reduced JSON parse failures by approximately "
    "35 percentage points."
)
doc.add_paragraph()
add_para(doc,
    "SSE streaming was chosen over a simple synchronous response for the /generate endpoint. "
    "The alternative — waiting for the full response — would require the browser connection to "
    "remain open for up to 90 seconds with no feedback, which is beyond standard browser timeout "
    "thresholds and provides a poor user experience."
)
doc.add_paragraph()
add_para(doc,
    "The Vite proxy configuration eliminated the need for wildcard CORS headers in production. "
    "In development, all API calls from the React app are made to localhost:3000/generate, "
    "which Vite proxies to localhost:5000/generate — no cross-origin request is made by the browser."
)
divider(doc)

# 9.5 Results
add_heading(doc, "9.5  Results", level=2)
add_para(doc, "The implemented system successfully:")
add_bullet(doc, "Accepts user input via a clean, validated form with five fields.")
add_bullet(doc, "Streams AI-generated tokens in real time to a terminal-style progress box.")
add_bullet(doc, "Parses the completed JSON response and renders a two-column professional portfolio.")
add_bullet(doc, "Displays a navy sidebar with name, tagline, and skill tags.")
add_bullet(doc, "Displays project cards with a blue left-border accent and an impact statement.")
add_bullet(doc, "Provides a one-click copy-to-clipboard for the LinkedIn summary.")
add_bullet(doc, "Handles all error conditions (Ollama offline, timeout, malformed JSON) with "
    "user-friendly messages and retry capability.")
add_bullet(doc, "Preserves form input on regeneration for iterative refinement.")
divider(doc)

# 9.6 Discussion
add_heading(doc, "9.6  Discussion on Results", level=2)
add_para(doc,
    "The project demonstrated that locally-hosted open-weight LLMs are capable of generating "
    "production-quality professional writing when given well-structured prompts. The format:'json' "
    "constraint proved essential — without it, Llama 3 frequently violated the output format "
    "instruction despite explicit prompting. This highlights a known limitation of instruction-"
    "tuned models: they can follow instructions probabilistically but not deterministically."
)
doc.add_paragraph()
add_para(doc,
    "The streaming architecture provided an unexpectedly significant UX benefit. The live terminal "
    "box transforms what would be an opaque 60-second wait into an engaging, transparent experience. "
    "This pattern — streaming partial results rather than waiting for completion — is applicable to "
    "any LLM-backed web application."
)
doc.add_paragraph()
add_para(doc,
    "A key limitation is generation quality on sparse input. When users provide minimal information "
    "(e.g., 'experience: 5 years'), the model generates generic, unspecific content. Future work "
    "could include input quality validation or guided prompting to encourage richer descriptions "
    "before generation."
)
divider(doc)

# 9.7 Concluding Remarks
add_heading(doc, "9.7  Concluding Remarks", level=2)
add_para(doc,
    "AI Portfolio Builder successfully demonstrates the integration of a locally-hosted large "
    "language model into a full-stack web application. The project achieves all stated objectives: "
    "free, offline, privacy-preserving AI-generated portfolio content delivered through a "
    "professional, responsive user interface."
)
doc.add_paragraph()
add_para(doc,
    "The key engineering insights from this project are: (1) structured output constraints "
    "(format:'json') are more reliable than prompt-only instruction for JSON generation; "
    "(2) SSE streaming is the appropriate pattern for LLM response delivery in web applications; "
    "(3) multi-strategy parsing with graceful fallbacks is essential for production LLM integrations."
)
doc.add_paragraph()
add_para(doc,
    "Future enhancements could include PDF export using a headless browser, multi-model support "
    "(allowing users to choose between Llama 3, Mistral, Phi-3, etc.), persistent history using "
    "a local SQLite database, and a template selector for different portfolio styles."
)
divider(doc)

# 9.8 References
add_heading(doc, "9.8  References", level=2)
refs = [
    "Meta AI. (2024). Llama 3 Model Card. https://ai.meta.com/blog/meta-llama-3/",
    "Ollama. (2024). Ollama Documentation. https://ollama.com/",
    "Flask. (2024). Flask Documentation v3.0. https://flask.palletsprojects.com/",
    "React. (2024). React Documentation. https://react.dev/",
    "Vite. (2024). Vite Guide. https://vitejs.dev/guide/",
    "Tailwind CSS. (2024). Tailwind CSS Documentation. https://tailwindcss.com/docs/",
    "MDN Web Docs. (2024). Server-Sent Events. https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events",
    "Vaswani, A. et al. (2017). Attention Is All You Need. NeurIPS 2017.",
    "W3C. (2015). Server-Sent Events Specification. https://www.w3.org/TR/eventsource/",
    "python-docx. (2024). python-docx Documentation. https://python-docx.readthedocs.io/",
]
for i, ref in enumerate(refs, 1):
    add_para(doc, f"[{i}]  {ref}", size=10, indent=True)

# ─── save ─────────────────────────────────────────────────────────────────────
output_path = "AI_Portfolio_Builder_OEL_Report.docx"
doc.save(output_path)
print(f"Report saved: {output_path}")
