import { useState } from 'react';
import axios from 'axios';
import ScoreCard from './components/ScoreCard';
import ProgressBar from './components/ProgressBar';

const API_URL = 'http://127.0.0.1:8000';

export default function App() {
  // ── mode: 'single' | 'rank' ──
  const [mode, setMode] = useState('single');

  // ── shared state ──
  const [jd, setJd] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  // ── single-analysis state ──
  const [file, setFile] = useState(null);
  const [result, setResult] = useState(null);
  const [downloadingReport, setDownloadingReport] = useState(false);

  // ── multi-upload / ranking state ──
  const [files, setFiles] = useState([]);
  const [rankings, setRankings] = useState(null);

  // ════════════════════════════════════════
  //  Handlers
  // ════════════════════════════════════════

  const handleFileChange = (e) => {
    const selected = e.target.files[0];
    if (selected) { setFile(selected); setError(''); }
  };

  const handleMultiFileChange = (e) => {
    const selected = Array.from(e.target.files);
    if (selected.length) { setFiles(selected); setError(''); }
  };

  const removeFile = (index) => {
    setFiles((prev) => prev.filter((_, i) => i !== index));
  };

  const switchMode = (m) => {
    setMode(m);
    setResult(null);
    setRankings(null);
    setError('');
  };

  // ── single analyze ──
  const handleAnalyze = async () => {
    if (!file) return setError('Please upload a resume file.');
    if (!jd.trim()) return setError('Please enter a job description.');

    setLoading(true); setError(''); setResult(null);

    const formData = new FormData();
    formData.append('resume_file', file);
    formData.append('job_description', jd);

    try {
      const { data } = await axios.post(`${API_URL}/analyze`, formData, {
        headers: { 'Content-Type': 'multipart/form-data' },
      });
      setResult(data);
    } catch (err) {
      console.error(err);
      setError(err.response?.data?.detail || 'Analysis failed. Is the backend running?');
    } finally { setLoading(false); }
  };

  // ── multi rank ──
  const handleRank = async () => {
    if (files.length < 2) return setError('Please upload at least 2 resumes to rank.');
    if (!jd.trim()) return setError('Please enter a job description.');

    setLoading(true); setError(''); setRankings(null);

    const formData = new FormData();
    files.forEach((f) => formData.append('resume_files', f));
    formData.append('job_description', jd);

    try {
      const { data } = await axios.post(`${API_URL}/rank`, formData, {
        headers: { 'Content-Type': 'multipart/form-data' },
      });
      setRankings(data.rankings || []);
    } catch (err) {
      console.error(err);
      setError(err.response?.data?.detail || 'Ranking failed. Is the backend running?');
    } finally { setLoading(false); }
  };

  // ── download report ──
  const handleDownloadReport = async () => {
    if (!result) return;
    setDownloadingReport(true);
    try {
      const response = await axios.post(`${API_URL}/download-report`, result, {
        responseType: 'blob',
      });
      const blob = new Blob([response.data], { type: 'application/pdf' });
      const url = window.URL.createObjectURL(blob);
      const link = document.createElement('a');
      link.href = url;
      link.setAttribute('download', 'ATS_Report.pdf');
      document.body.appendChild(link);
      link.click();
      link.remove();
      window.URL.revokeObjectURL(url);
    } catch (err) {
      console.error(err);
      setError('Failed to generate PDF report.');
    } finally { setDownloadingReport(false); }
  };

  // ── derived data (single mode) ──
  const scores = result?.scores || {};
  const details = result?.details || {};
  const sectionScores = details.sections || {};
  const missingSkills = details.skills?.missing_skills || [];
  const matchingSkills = details.skills?.matching_skills || [];
  const roleFit = details.role_fit || {};
  const experience = details.experience || {};

  // ── helpers ──
  const medalEmoji = (i) => i === 0 ? '🥇' : i === 1 ? '🥈' : i === 2 ? '🥉' : `#${i + 1}`;
  const scoreColor = (v) => v >= 75 ? 'text-emerald-400' : v >= 50 ? 'text-amber-400' : 'text-rose-400';

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-950 via-indigo-950 to-slate-950 relative overflow-hidden">
      {/* Background blurs */}
      <div className="absolute top-0 left-1/2 -translate-x-1/2 w-[800px] h-[800px] bg-purple-600/10 rounded-full blur-3xl pointer-events-none" />
      <div className="absolute bottom-0 right-0 w-[600px] h-[600px] bg-blue-600/10 rounded-full blur-3xl pointer-events-none" />

      <div className="relative max-w-6xl mx-auto px-4 py-10 sm:px-6 lg:px-8">

        {/* ═══════════ HERO ═══════════ */}
        <header className="text-center mb-14">
          <div className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-indigo-500/10 border border-indigo-500/20 text-indigo-300 text-xs font-semibold tracking-wider uppercase mb-6">
            <span className="relative flex h-2 w-2"><span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-indigo-400 opacity-75"></span><span className="relative inline-flex rounded-full h-2 w-2 bg-indigo-400"></span></span>
            AI‑Powered
          </div>
          <h1 className="text-4xl sm:text-5xl lg:text-6xl font-extrabold tracking-tight bg-gradient-to-r from-blue-400 via-purple-400 to-pink-400 bg-clip-text text-transparent mb-4">
            AI ATS Resume Analyzer
          </h1>
          <p className="text-lg text-slate-400 max-w-xl mx-auto">
            Smart resume screening using NLP, semantic analysis, and machine learning.
          </p>
        </header>

        {/* ═══════════ MODE TOGGLE ═══════════ */}
        <div className="flex justify-center mb-10">
          <div className="inline-flex rounded-xl bg-slate-800/60 border border-slate-700 p-1">
            <button
              onClick={() => switchMode('single')}
              className={`px-6 py-2.5 rounded-lg text-sm font-semibold transition-all duration-200 ${mode === 'single' ? 'bg-indigo-600 text-white shadow-lg shadow-indigo-500/25' : 'text-slate-400 hover:text-white'}`}
            >
              Single Analysis
            </button>
            <button
              onClick={() => switchMode('rank')}
              className={`px-6 py-2.5 rounded-lg text-sm font-semibold transition-all duration-200 ${mode === 'rank' ? 'bg-indigo-600 text-white shadow-lg shadow-indigo-500/25' : 'text-slate-400 hover:text-white'}`}
            >
              Multi-Resume Ranking
            </button>
          </div>
        </div>

        {/* ═══════════ UPLOAD CARD ═══════════ */}
        <section className="glass-card p-6 sm:p-10 mb-14 max-w-3xl mx-auto">
          <h2 className="text-xl font-bold mb-6 flex items-center gap-2">
            <svg xmlns="http://www.w3.org/2000/svg" className="h-6 w-6 text-indigo-400" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12" /></svg>
            {mode === 'single' ? 'Upload & Analyze' : 'Upload Multiple Resumes'}
          </h2>

          {/* ── Single file input ── */}
          {mode === 'single' && (
            <label className="block mb-6 cursor-pointer">
              <div className="border-2 border-dashed border-slate-600 rounded-xl p-8 text-center hover:border-indigo-500/60 transition-colors group">
                <input type="file" accept=".pdf,.docx" onChange={handleFileChange} className="hidden" />
                <svg xmlns="http://www.w3.org/2000/svg" className="h-10 w-10 mx-auto mb-2 text-slate-500 group-hover:text-indigo-400 transition-colors" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1.5} d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" /></svg>
                <p className="font-medium text-slate-300">{file ? file.name : 'Click to upload PDF or DOCX'}</p>
                <p className="text-xs text-slate-500 mt-1">Max 10 MB</p>
              </div>
            </label>
          )}

          {/* ── Multi file input ── */}
          {mode === 'rank' && (
            <div className="mb-6">
              <label className="block cursor-pointer">
                <div className="border-2 border-dashed border-slate-600 rounded-xl p-8 text-center hover:border-indigo-500/60 transition-colors group">
                  <input type="file" accept=".pdf,.docx" multiple onChange={handleMultiFileChange} className="hidden" />
                  <svg xmlns="http://www.w3.org/2000/svg" className="h-10 w-10 mx-auto mb-2 text-slate-500 group-hover:text-indigo-400 transition-colors" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1.5} d="M8 7v8a2 2 0 002 2h6M8 7V5a2 2 0 012-2h4.586a1 1 0 01.707.293l4.414 4.414a1 1 0 01.293.707V15a2 2 0 01-2 2h-2M8 7H6a2 2 0 00-2 2v10a2 2 0 002 2h8a2 2 0 002-2v-2" /></svg>
                  <p className="font-medium text-slate-300">Click to select multiple resumes</p>
                  <p className="text-xs text-slate-500 mt-1">PDF or DOCX · Select 2 or more</p>
                </div>
              </label>

              {/* File list */}
              {files.length > 0 && (
                <div className="mt-4 space-y-2">
                  <p className="text-xs font-semibold uppercase tracking-wider text-slate-400 mb-1">{files.length} file{files.length > 1 ? 's' : ''} selected</p>
                  {files.map((f, i) => (
                    <div key={i} className="flex items-center justify-between bg-slate-800/50 rounded-lg px-4 py-2.5 border border-slate-700/50">
                      <div className="flex items-center gap-2 text-sm text-slate-300 min-w-0">
                        <svg xmlns="http://www.w3.org/2000/svg" className="h-4 w-4 text-indigo-400 flex-shrink-0" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" /></svg>
                        <span className="truncate">{f.name}</span>
                      </div>
                      <button onClick={() => removeFile(i)} className="text-slate-500 hover:text-rose-400 transition-colors ml-2 flex-shrink-0">
                        <svg xmlns="http://www.w3.org/2000/svg" className="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" /></svg>
                      </button>
                    </div>
                  ))}
                </div>
              )}
            </div>
          )}

          {/* Job description */}
          <label className="block mb-6">
            <span className="text-sm font-medium text-slate-300 mb-2 block">Job Description</span>
            <textarea
              className="w-full h-36 bg-slate-800/60 border border-slate-600 rounded-xl p-4 text-sm text-white placeholder-slate-500 focus:outline-none focus:ring-2 focus:ring-indigo-500/50 focus:border-indigo-500/50 transition resize-none"
              placeholder="Paste the target job description here..."
              value={jd}
              onChange={(e) => setJd(e.target.value)}
            />
          </label>

          {/* Error */}
          {error && (
            <div className="flex items-center gap-2 text-rose-400 bg-rose-500/10 border border-rose-500/20 rounded-lg px-4 py-3 text-sm mb-4">
              <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5 flex-shrink-0" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-2.5L13.732 4c-.77-.833-1.964-.833-2.732 0L3.34 16.5c-.77.833.192 2.5 1.732 2.5z" /></svg>
              {error}
            </div>
          )}

          {/* Action button */}
          <button
            onClick={mode === 'single' ? handleAnalyze : handleRank}
            disabled={loading}
            className="w-full py-4 rounded-xl font-bold text-white bg-gradient-to-r from-indigo-600 to-purple-600 hover:from-indigo-500 hover:to-purple-500 shadow-lg shadow-indigo-500/20 transition-all duration-300 hover:shadow-xl hover:shadow-indigo-500/30 disabled:opacity-50 disabled:cursor-not-allowed flex items-center justify-center gap-2"
          >
            {loading ? (
              <>
                <svg className="animate-spin h-5 w-5" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24"><circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" /><path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4z" /></svg>
                {mode === 'single' ? 'Analyzing…' : `Ranking ${files.length} resumes…`}
              </>
            ) : mode === 'single' ? 'Analyze Resume' : `Rank ${files.length || ''} Resume${files.length !== 1 ? 's' : ''}`}
          </button>
        </section>

        {/* ═══════════ SINGLE RESULTS ═══════════ */}
        {result && mode === 'single' && (
          <div className="space-y-10 animate-fade-in-up">

            {/* Final Score Hero */}
            <div className="glass-card p-8 sm:p-10 text-center border-t-2 border-indigo-500/60">
              <p className="text-xs font-semibold uppercase tracking-[0.2em] text-slate-400 mb-3">Final ATS Score</p>
              <p className="text-7xl sm:text-8xl font-black tabular-nums bg-gradient-to-r from-blue-400 via-purple-400 to-emerald-400 bg-clip-text text-transparent mb-3">
                {Math.round(result.final_score)}<span className="text-4xl">%</span>
              </p>
              <p className="text-slate-400">
                {result.final_score >= 75 ? '🚀 Excellent match!' : result.final_score >= 50 ? '👍 Decent match — room to improve.' : '🛠️ Significant optimization needed.'}
              </p>
              {roleFit.role && (
                <div className="mt-4 inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-purple-500/10 border border-purple-500/20 text-purple-300 text-sm font-medium">
                  Role Fit: <span className="font-bold">{roleFit.role}</span> ({Math.round(roleFit.confidence * 100)}%)
                </div>
              )}
            </div>

            {/* Score Cards Grid */}
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5">
              <ScoreCard title="Keyword Match" score={scores.keyword || 0} delay={0} icon="🔑" />
              <ScoreCard title="Semantic Match" score={scores.semantic || 0} delay={100} icon="🧠" />
              <ScoreCard title="Skill Match" score={scores.skill || 0} delay={200} icon="⚡" />
              <ScoreCard title="AI Probability" score={details.ai_probability || 0} delay={300} icon="🤖" />
            </div>

            {/* Section Breakdown + Skills */}
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
              {/* Section Scores */}
              <div className="glass-card p-6 sm:p-8">
                <h3 className="text-lg font-bold mb-6 flex items-center gap-2">
                  <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5 text-emerald-400" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" /></svg>
                  Section Breakdown
                </h3>
                {Object.entries(sectionScores)
                  .filter(([key]) => key !== 'overall')
                  .map(([key, value], i) => (
                    <ProgressBar key={key} label={key} percentage={value} delay={i * 120} />
                  ))}
                {Object.keys(sectionScores).filter(k => k !== 'overall').length === 0 && (
                  <p className="text-sm text-slate-500">No section data detected.</p>
                )}
              </div>

              {/* Skill Lists */}
              <div className="glass-card p-6 sm:p-8">
                <h3 className="text-lg font-bold mb-6 flex items-center gap-2">
                  <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5 text-amber-400" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 10V3L4 14h7v7l9-11h-7z" /></svg>
                  Skill Analysis
                </h3>

                <p className="text-xs font-semibold uppercase tracking-wider text-slate-400 mb-2">Missing Skills</p>
                {missingSkills.length > 0 ? (
                  <div className="flex flex-wrap gap-2 mb-6">
                    {missingSkills.map((s, i) => (
                      <span key={i} className="px-3 py-1 text-xs font-medium rounded-full bg-rose-500/10 text-rose-300 border border-rose-500/20">{s}</span>
                    ))}
                  </div>
                ) : (
                  <p className="text-emerald-400 text-sm mb-6 flex items-center gap-1">
                    <svg xmlns="http://www.w3.org/2000/svg" className="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" /></svg>
                    All required skills found!
                  </p>
                )}

                <p className="text-xs font-semibold uppercase tracking-wider text-slate-400 mb-2">Matching Skills</p>
                {matchingSkills.length > 0 ? (
                  <div className="flex flex-wrap gap-2">
                    {matchingSkills.map((s, i) => (
                      <span key={i} className="px-3 py-1 text-xs font-medium rounded-full bg-emerald-500/10 text-emerald-300 border border-emerald-500/20">{s}</span>
                    ))}
                  </div>
                ) : (
                  <p className="text-sm text-slate-500">No matching skills detected.</p>
                )}

                {experience.resume_years !== undefined && (
                  <div className="mt-6 pt-4 border-t border-white/5">
                    <p className="text-xs font-semibold uppercase tracking-wider text-slate-400 mb-2">Experience</p>
                    <p className="text-sm text-slate-300">
                      Resume: <span className="font-bold text-white">{experience.resume_years} yrs</span>
                      {' '} · Required: <span className="font-bold text-white">{experience.required_years} yrs</span>
                      {' '} · Match: <span className={`font-bold ${experience.match_score >= 100 ? 'text-emerald-400' : 'text-amber-400'}`}>{Math.round(experience.match_score)}%</span>
                    </p>
                  </div>
                )}
              </div>
            </div>

            {/* Download Report */}
            <div className="flex justify-center">
              <button
                onClick={handleDownloadReport}
                disabled={downloadingReport}
                className="inline-flex items-center gap-2.5 px-8 py-4 rounded-xl font-bold text-white bg-gradient-to-r from-emerald-600 to-teal-600 hover:from-emerald-500 hover:to-teal-500 shadow-lg shadow-emerald-500/20 transition-all duration-300 hover:shadow-xl hover:shadow-emerald-500/30 hover:scale-[1.02] disabled:opacity-50 disabled:cursor-not-allowed"
              >
                {downloadingReport ? (
                  <>
                    <svg className="animate-spin h-5 w-5" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24"><circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" /><path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4z" /></svg>
                    Generating PDF…
                  </>
                ) : (
                  <>
                    <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 10v6m0 0l-3-3m3 3l3-3m2 8H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" /></svg>
                    Download ATS Report (PDF)
                  </>
                )}
              </button>
            </div>
          </div>
        )}

        {/* ═══════════ RANKING RESULTS ═══════════ */}
        {rankings && mode === 'rank' && (
          <div className="space-y-6 animate-fade-in-up">
            <div className="glass-card p-6 sm:p-8">
              <h3 className="text-xl font-bold mb-2 flex items-center gap-2">
                <svg xmlns="http://www.w3.org/2000/svg" className="h-6 w-6 text-amber-400" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12l2 2 4-4M7.835 4.697a3.42 3.42 0 001.946-.806 3.42 3.42 0 014.438 0 3.42 3.42 0 001.946.806 3.42 3.42 0 013.138 3.138 3.42 3.42 0 00.806 1.946 3.42 3.42 0 010 4.438 3.42 3.42 0 00-.806 1.946 3.42 3.42 0 01-3.138 3.138 3.42 3.42 0 00-1.946.806 3.42 3.42 0 01-4.438 0 3.42 3.42 0 00-1.946-.806 3.42 3.42 0 01-3.138-3.138 3.42 3.42 0 00-.806-1.946 3.42 3.42 0 010-4.438 3.42 3.42 0 00.806-1.946 3.42 3.42 0 013.138-3.138z" /></svg>
                Candidate Rankings
              </h3>
              <p className="text-sm text-slate-400 mb-6">{rankings.length} candidate{rankings.length !== 1 ? 's' : ''} ranked by weighted ATS score</p>

              {/* Table */}
              <div className="overflow-x-auto">
                <table className="w-full text-sm">
                  <thead>
                    <tr className="border-b border-slate-700">
                      <th className="text-left py-3 px-3 text-xs uppercase tracking-wider text-slate-400 font-semibold">Rank</th>
                      <th className="text-left py-3 px-3 text-xs uppercase tracking-wider text-slate-400 font-semibold">Candidate</th>
                      <th className="text-center py-3 px-3 text-xs uppercase tracking-wider text-slate-400 font-semibold">Keyword</th>
                      <th className="text-center py-3 px-3 text-xs uppercase tracking-wider text-slate-400 font-semibold">Semantic</th>
                      <th className="text-center py-3 px-3 text-xs uppercase tracking-wider text-slate-400 font-semibold">Skill</th>
                      <th className="text-center py-3 px-3 text-xs uppercase tracking-wider text-slate-400 font-semibold">Role Fit</th>
                      <th className="text-right py-3 px-3 text-xs uppercase tracking-wider text-slate-400 font-semibold">Final Score</th>
                    </tr>
                  </thead>
                  <tbody>
                    {rankings.map((c, i) => (
                      <tr key={i} className={`border-b border-slate-800 transition-colors hover:bg-white/5 ${i === 0 ? 'bg-emerald-500/5' : ''}`}>
                        <td className="py-4 px-3 text-lg">{medalEmoji(i)}</td>
                        <td className="py-4 px-3 font-medium text-white truncate max-w-[200px]">{c.candidate_name}</td>
                        <td className={`py-4 px-3 text-center font-semibold tabular-nums ${scoreColor(c.keyword_score)}`}>{Math.round(c.keyword_score)}%</td>
                        <td className={`py-4 px-3 text-center font-semibold tabular-nums ${scoreColor(c.semantic_score)}`}>{Math.round(c.semantic_score)}%</td>
                        <td className={`py-4 px-3 text-center font-semibold tabular-nums ${scoreColor(c.skill_match_score)}`}>{Math.round(c.skill_match_score)}%</td>
                        <td className="py-4 px-3 text-center">
                          <span className="px-2 py-0.5 rounded-full text-xs font-medium bg-purple-500/10 text-purple-300 border border-purple-500/20">
                            {c.role_fit || '—'}
                          </span>
                        </td>
                        <td className={`py-4 px-3 text-right text-lg font-bold tabular-nums ${scoreColor(c.final_score)}`}>{Math.round(c.final_score)}%</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>

            {/* Top candidate highlight */}
            {rankings.length > 0 && (
              <div className="glass-card p-6 sm:p-8 border-t-2 border-emerald-500/40 text-center">
                <p className="text-xs font-semibold uppercase tracking-[0.15em] text-slate-400 mb-2">🏆 Top Candidate</p>
                <p className="text-2xl font-bold text-white mb-1">{rankings[0].candidate_name}</p>
                <p className={`text-4xl font-black tabular-nums ${scoreColor(rankings[0].final_score)}`}>
                  {Math.round(rankings[0].final_score)}%
                </p>
              </div>
            )}
          </div>
        )}

        {/* Footer */}
        <footer className="text-center text-slate-600 text-xs mt-16 pb-6">
          Built with FastAPI · React · TailwindCSS · Sentence-Transformers
        </footer>
      </div>
    </div>
  );
}
