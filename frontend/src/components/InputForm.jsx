import { useState, useRef, useEffect } from "react";

const FIELD_CLASSES =
  "w-full bg-white border border-gray-300 rounded-lg px-4 py-3 text-gray-900 placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent transition resize-none text-sm";

function StreamingBox({ text }) {
  const bottomRef = useRef(null);
  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [text]);

  return (
    <div className="mt-4 bg-gray-50 border border-gray-200 rounded-lg p-4 font-mono text-xs text-green-700 h-44 overflow-y-auto leading-relaxed">
      <span className="text-gray-400 select-none">{"// generating portfolio...\n"}</span>
      <br />
      {text}
      <span className="inline-block w-2 h-3.5 bg-green-600 ml-0.5 animate-pulse align-middle" />
      <div ref={bottomRef} />
    </div>
  );
}

export default function InputForm({ initialValues, onGenerated }) {
  const [form, setForm] = useState({
    name: initialValues?.name ?? "",
    skills: initialValues?.skills ?? "",
    projects: initialValues?.projects ?? "",
    experience: initialValues?.experience ?? "",
    goals: initialValues?.goals ?? "",
  });
  const [loading, setLoading] = useState(false);
  const [streamText, setStreamText] = useState("");
  const [error, setError] = useState(null);

  function handleChange(e) {
    setForm((prev) => ({ ...prev, [e.target.name]: e.target.value }));
  }

  async function handleSubmit(e) {
    e.preventDefault();
    setError(null);
    setStreamText("");

    for (const [key, val] of Object.entries(form)) {
      if (!val.trim()) {
        setError(`Please fill in the "${key}" field.`);
        return;
      }
    }

    setLoading(true);
    try {
      const res = await fetch("/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(form),
      });

      const reader = res.body.getReader();
      const decoder = new TextDecoder();
      let buffer = "";

      while (true) {
        const { done, value } = await reader.read();
        if (done) break;

        buffer += decoder.decode(value, { stream: true });
        const lines = buffer.split("\n");
        buffer = lines.pop();

        for (const line of lines) {
          if (!line.startsWith("data: ")) continue;
          const raw = line.slice(6).trim();
          if (!raw) continue;
          let msg;
          try { msg = JSON.parse(raw); } catch { continue; }

          if (msg.token !== undefined) {
            setStreamText((prev) => prev + msg.token);
          } else if (msg.error) {
            setError(msg.error);
            setLoading(false);
            return;
          } else if (msg.done) {
            if (msg.error) setError(msg.error);
            else onGenerated(msg.portfolio, form);
            setLoading(false);
            return;
          }
        }
      }
    } catch {
      setError("Could not connect to the server. Make sure the backend is running on port 5000.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="min-h-screen flex flex-col items-center justify-center px-4 py-16">
      {/* Header */}
      <div className="mb-8 text-center">
        <div className="flex items-center justify-center gap-2 mb-4">
          <div className="w-2 h-2 rounded-full bg-blue-600" />
          <span className="text-xs font-bold uppercase tracking-widest text-slate-500">
            Powered by Llama 3 · Runs Locally
          </span>
        </div>
        <h1 className="text-4xl sm:text-5xl font-extrabold tracking-tight text-slate-900">
          AI Portfolio Builder
        </h1>
        <p className="mt-3 text-slate-500 text-base max-w-lg mx-auto">
          Fill in your details and get a professional portfolio, about section, and LinkedIn summary instantly.
        </p>
      </div>

      {/* Form card */}
      <form
        onSubmit={handleSubmit}
        className="w-full max-w-2xl bg-white border border-gray-200 rounded-2xl p-8 shadow-sm space-y-5"
      >
        <div>
          <label className="block text-sm font-semibold text-gray-700 mb-1.5">
            Full Name <span className="text-red-500">*</span>
          </label>
          <input type="text" name="name" value={form.name} onChange={handleChange}
            placeholder="e.g. Jane Smith" disabled={loading} className={FIELD_CLASSES} />
        </div>

        <div>
          <label className="block text-sm font-semibold text-gray-700 mb-1.5">
            Skills <span className="text-red-500">*</span>
            <span className="text-gray-400 font-normal ml-1">(comma separated)</span>
          </label>
          <input type="text" name="skills" value={form.skills} onChange={handleChange}
            placeholder="e.g. Python, React, Machine Learning, AWS" disabled={loading} className={FIELD_CLASSES} />
        </div>

        <div>
          <label className="block text-sm font-semibold text-gray-700 mb-1.5">
            Projects <span className="text-red-500">*</span>
            <span className="text-gray-400 font-normal ml-1">(one per line)</span>
          </label>
          <textarea name="projects" rows={4} value={form.projects} onChange={handleChange}
            placeholder={"e.g.\nE-commerce platform built with Next.js\nML model that predicts churn with 92% accuracy"}
            disabled={loading} className={FIELD_CLASSES} />
        </div>

        <div>
          <label className="block text-sm font-semibold text-gray-700 mb-1.5">
            Work Experience <span className="text-red-500">*</span>
          </label>
          <textarea name="experience" rows={4} value={form.experience} onChange={handleChange}
            placeholder="Describe your roles, responsibilities, and key achievements..."
            disabled={loading} className={FIELD_CLASSES} />
        </div>

        <div>
          <label className="block text-sm font-semibold text-gray-700 mb-1.5">
            Career Goals <span className="text-red-500">*</span>
          </label>
          <textarea name="goals" rows={3} value={form.goals} onChange={handleChange}
            placeholder="What roles are you targeting? What impact do you want to make?"
            disabled={loading} className={FIELD_CLASSES} />
        </div>

        {loading && <StreamingBox text={streamText} />}

        {error && (
          <div className="flex items-start gap-3 bg-red-50 border border-red-200 rounded-lg p-4">
            <svg className="w-4 h-4 text-red-500 mt-0.5 shrink-0" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
            </svg>
            <p className="text-red-600 text-sm">{error}</p>
          </div>
        )}

        <button
          type="submit"
          disabled={loading}
          className="w-full py-3 rounded-lg font-semibold text-sm bg-blue-600 hover:bg-blue-700 text-white disabled:opacity-50 disabled:cursor-not-allowed transition flex items-center justify-center gap-2"
        >
          {loading ? (
            <>
              <svg className="animate-spin h-4 w-4" fill="none" viewBox="0 0 24 24">
                <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" />
                <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8v8z" />
              </svg>
              Generating your portfolio...
            </>
          ) : (
            "Generate Portfolio"
          )}
        </button>
      </form>
    </div>
  );
}
