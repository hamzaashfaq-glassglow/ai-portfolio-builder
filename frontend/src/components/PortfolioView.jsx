import { useState } from "react";

export default function PortfolioView({ portfolio, name, onRegenerate }) {
  const [copied, setCopied] = useState(false);

  async function handleCopy() {
    try {
      await navigator.clipboard.writeText(portfolio.linkedin_summary);
      setCopied(true);
      setTimeout(() => setCopied(false), 2000);
    } catch { /* clipboard unavailable */ }
  }

  const skills = Array.isArray(portfolio.skills)
    ? portfolio.skills
    : String(portfolio.skills ?? "").split(",").map((s) => s.trim()).filter(Boolean);

  const projects = Array.isArray(portfolio.projects) ? portfolio.projects : [];

  return (
    <div className="min-h-screen bg-slate-100 px-4 py-12">
      <div className="max-w-4xl mx-auto">

        {/* Top bar */}
        <div className="flex items-center justify-between mb-5">
          <div className="flex items-center gap-2">
            <div className="w-2 h-2 rounded-full bg-blue-600" />
            <span className="text-xs font-bold uppercase tracking-widest text-slate-500">
              AI Portfolio Builder
            </span>
          </div>
          <button
            onClick={onRegenerate}
            className="flex items-center gap-1.5 text-sm font-medium text-slate-600 hover:text-slate-900 bg-white border border-slate-300 hover:border-slate-400 rounded-lg px-3 py-1.5 transition shadow-sm"
          >
            <svg className="w-3.5 h-3.5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 4v5h5M20 20v-5h-5M4 9a9 9 0 0115.54-4.46M20 15a9 9 0 01-15.54 4.46" />
            </svg>
            Regenerate
          </button>
        </div>

        {/* Document */}
        <div className="flex rounded-2xl overflow-hidden shadow-lg border border-slate-200">

          {/* ── Left panel: navy sidebar ── */}
          <div className="w-2/5 bg-slate-900 text-white flex flex-col p-8">

            {/* Avatar */}
            <div className="w-16 h-16 rounded-2xl bg-blue-600 flex items-center justify-center text-3xl font-bold mb-5 shrink-0">
              {name.charAt(0).toUpperCase()}
            </div>

            {/* Name + tagline */}
            <h1 className="text-2xl font-bold leading-tight text-white">{name}</h1>
            <p className="mt-2 text-blue-400 text-sm font-medium leading-relaxed">
              {portfolio.tagline}
            </p>

            <div className="my-6 border-t border-slate-700" />

            {/* Skills */}
            <div>
              <h2 className="text-xs font-bold uppercase tracking-widest text-slate-400 mb-3">
                Skills
              </h2>
              <div className="flex flex-wrap gap-2">
                {skills.map((skill, i) => (
                  <span
                    key={i}
                    className="px-2.5 py-1 text-xs font-medium bg-slate-800 border border-slate-700 text-slate-300 rounded-md"
                  >
                    {skill}
                  </span>
                ))}
              </div>
            </div>

            <div className="flex-1" />

            {/* Footer note */}
            <p className="text-xs text-slate-600 mt-8">Generated with Llama 3</p>
          </div>

          {/* ── Right panel: white content ── */}
          <div className="w-3/5 bg-white flex flex-col divide-y divide-slate-100">

            {/* About */}
            <div className="px-8 py-7">
              <h2 className="text-xs font-bold uppercase tracking-widest text-blue-600 mb-3">
                About Me
              </h2>
              <p className="text-slate-700 text-sm leading-relaxed">{portfolio.about}</p>
            </div>

            {/* Projects */}
            {projects.length > 0 && (
              <div className="px-8 py-7">
                <h2 className="text-xs font-bold uppercase tracking-widest text-blue-600 mb-5">
                  Projects
                </h2>
                <div className="space-y-5">
                  {projects.map((project, i) => (
                    <div key={i} className="flex gap-3">
                      <div className="mt-1.5 w-1 rounded-full bg-blue-600 shrink-0 self-stretch" />
                      <div>
                        <h3 className="text-sm font-bold text-slate-900">{project.title}</h3>
                        <p className="text-sm text-slate-500 mt-1 leading-relaxed">
                          {project.description}
                        </p>
                        {project.impact && (
                          <p className="text-sm text-blue-600 font-medium mt-1.5">
                            {project.impact}
                          </p>
                        )}
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {/* LinkedIn Summary */}
            <div className="px-8 py-7">
              <div className="flex items-center justify-between mb-3">
                <h2 className="text-xs font-bold uppercase tracking-widest text-blue-600">
                  LinkedIn Summary
                </h2>
                <button
                  onClick={handleCopy}
                  className={`flex items-center gap-1.5 text-xs font-semibold px-3 py-1.5 rounded-lg border transition ${
                    copied
                      ? "bg-green-50 border-green-300 text-green-700"
                      : "bg-slate-50 border-slate-200 text-slate-600 hover:border-blue-300 hover:text-blue-600"
                  }`}
                >
                  {copied ? (
                    <>
                      <svg className="w-3.5 h-3.5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                      </svg>
                      Copied!
                    </>
                  ) : (
                    <>
                      <svg className="w-3.5 h-3.5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M8 16H6a2 2 0 01-2-2V6a2 2 0 012-2h8a2 2 0 012 2v2m-6 12h8a2 2 0 002-2v-8a2 2 0 00-2-2h-8a2 2 0 00-2 2v8a2 2 0 002 2z" />
                      </svg>
                      Copy
                    </>
                  )}
                </button>
              </div>
              <p className="text-sm text-slate-600 leading-relaxed whitespace-pre-line bg-slate-50 border border-slate-100 rounded-lg p-4">
                {portfolio.linkedin_summary}
              </p>
            </div>

          </div>
        </div>

        {/* Footer */}
        <div className="mt-6 text-center">
          <button
            onClick={onRegenerate}
            className="inline-flex items-center gap-2 px-6 py-2.5 rounded-xl bg-blue-600 hover:bg-blue-700 text-white text-sm font-semibold transition shadow-md"
          >
            Build Another Portfolio
          </button>
        </div>

      </div>
    </div>
  );
}
