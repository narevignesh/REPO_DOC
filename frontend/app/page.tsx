"use client";

import { useState } from 'react';
import { Github, Loader2, BookOpen, Send } from 'lucide-react';
import DocDisplay from '@/components/DocDisplay';

export default function Home() {
    const [repoUrl, setRepoUrl] = useState('');
    const [loading, setLoading] = useState(false);
    const [documentation, setDocumentation] = useState('');
    const [error, setError] = useState('');

    const handleGenerate = async (e: React.FormEvent) => {
        e.preventDefault();
        if (!repoUrl) return;

        setLoading(true);
        setError('');
        setDocumentation('');

        try {
            const response = await fetch('http://localhost:8000/analyze_repo', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ repo_url: repoUrl }),
            });

            if (!response.ok) {
                throw new Error('Failed to generate documentation. Please check the repository URL.');
            }

            const data = await response.json();
            setDocumentation(data.documentation);
        } catch (err: any) {
            setError(err.message || 'An error occurred while connecting to the backend.');
        } finally {
            setLoading(false);
        }
    };

    return (
        <main className="flex flex-col items-center justify-start min-h-screen p-8 md:p-24 bg-[radial-gradient(circle_at_top,_var(--tw-gradient-stops))] from-blue-900/20 via-black to-black">
            {/* Header */}
            <div className="flex items-center gap-3 mb-12 animate-in fade-in duration-700">
                <div className="p-3 bg-blue-600 rounded-xl shadow-lg shadow-blue-600/20">
                    <BookOpen className="w-8 h-8 text-white" />
                </div>
                <h1 className="text-4xl font-bold tracking-tight text-white">
                    Repo<span className="text-blue-500">Doc</span>
                </h1>
            </div>

            <div className="w-full max-w-2xl text-center mb-12 animate-in fade-in slide-in-from-top-4 duration-700 delay-200">
                <p className="text-xl text-gray-400 mb-8">
                    Universal AI documentation for any repository. Fast, full-stack, and reliable.
                </p>

                <form onSubmit={handleGenerate} className="relative group">
                    <div className="absolute -inset-1 bg-gradient-to-r from-blue-600 to-purple-600 rounded-2xl blur opacity-25 group-focus-within:opacity-50 transition duration-1000"></div>
                    <div className="relative flex items-center bg-black rounded-2xl p-2 glass">
                        <Github className="w-6 h-6 text-gray-500 ml-4" />
                        <input
                            type="text"
                            placeholder="https://github.com/user/repo"
                            className="flex-1 bg-transparent border-none focus:ring-0 text-white px-4 py-3 placeholder-gray-500"
                            value={repoUrl}
                            onChange={(e) => setRepoUrl(e.target.value)}
                            disabled={loading}
                        />
                        <button
                            type="submit"
                            disabled={loading || !repoUrl}
                            className="flex items-center gap-2 bg-blue-600 hover:bg-blue-700 disabled:bg-gray-700 text-white px-6 py-3 rounded-xl font-semibold transition-all shadow-lg active:scale-95"
                        >
                            {loading ? (
                                <>
                                    <Loader2 className="w-5 h-5 animate-spin" />
                                    Analyzing...
                                </>
                            ) : (
                                <>
                                    <Send className="w-5 h-5" />
                                    Generate
                                </>
                            )}
                        </button>
                    </div>
                </form>

                {error && (
                    <div className="mt-4 p-4 rounded-xl bg-red-500/10 border border-red-500/20 text-red-400 animate-in slide-in-from-top-2">
                        {error}
                    </div>
                )}
            </div>

            {documentation && <DocDisplay content={documentation} />}

            {!documentation && !loading && (
                <div className="mt-20 grid grid-cols-1 md:grid-cols-3 gap-6 animate-in fade-in slide-in-from-bottom-8 duration-1000 delay-500">
                    {[
                        { title: "Polyglot Support", desc: "Documents any language—Java, Go, Rust, PHP, C++, and more." },
                        { title: "AI Reliability", desc: "Dual-provider fallback across Groq and OpenRouter to avoid rate limits." },
                        { title: "Full-Stack Aware", desc: "Analyzes both frontend and backend as a unified architectural system." }
                    ].map((feature, i) => (
                        <div key={i} className="glass p-6 text-left border border-white/5 hover:border-blue-500/30 transition-colors">
                            <h3 className="text-lg font-semibold text-white mb-2">{feature.title}</h3>
                            <p className="text-gray-400 text-sm leading-relaxed">{feature.desc}</p>
                        </div>
                    ))}
                </div>
            )}
        </main>
    );
}
