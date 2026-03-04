"use client";

import ReactMarkdown from 'react-markdown';
import { Copy, Download, Check } from 'lucide-react';
import { useState } from 'react';

interface DocDisplayProps {
    content: string;
}

export default function DocDisplay({ content }: DocDisplayProps) {
    const [copied, setCopied] = useState(false);

    const handleCopy = () => {
        navigator.clipboard.writeText(content);
        setCopied(true);
        setTimeout(() => setCopied(false), 2000);
    };

    const handleDownload = () => {
        const element = document.createElement("a");
        const file = new Blob([content], { type: 'text/markdown' });
        element.href = URL.createObjectURL(file);
        element.download = "documentation.md";
        document.body.appendChild(element);
        element.click();
        document.body.removeChild(element);
    };

    return (
        <div className="glass p-8 w-full max-w-4xl mx-auto mt-8 animate-in fade-in slide-in-from-bottom-4 duration-500">
            <div className="flex justify-end gap-3 mb-6">
                <button
                    onClick={handleCopy}
                    className="flex items-center gap-2 px-4 py-2 rounded-lg bg-white/5 hover:bg-white/10 transition-colors border border-white/10 text-sm font-medium text-gray-300"
                >
                    {copied ? (
                        <>
                            <Check className="w-4 h-4 text-green-500" />
                            Copied!
                        </>
                    ) : (
                        <>
                            <Copy className="w-4 h-4" />
                            Copy
                        </>
                    )}
                </button>
                <button
                    onClick={handleDownload}
                    className="flex items-center gap-2 px-4 py-2 rounded-lg bg-blue-600/20 hover:bg-blue-600/30 transition-colors border border-blue-600/30 text-sm font-medium text-blue-400"
                >
                    <Download className="w-4 h-4" />
                    Download .md
                </button>
            </div>
            <div className="prose">
                <ReactMarkdown>{content}</ReactMarkdown>
            </div>
        </div>
    );
}
