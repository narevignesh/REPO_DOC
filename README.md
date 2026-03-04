# 🚀 REPO_DOC: Universal AI Documentation Generator

A high-performance, full-stack application that generates professional, structured Markdown documentation for any GitHub repository. 

![RepoDoc Preview](https://img.shields.io/badge/AI-Powered-blueviolet?style=for-the-badge)
![Tech Stack](https://img.shields.io/badge/Next.js%20%7C%20FastAPI%20%7C%20Groq-success?style=for-the-badge)

## ✨ Features

- **🌍 Universal Language Support**: Automatically detects and documents any text-based programming language (Java, C++, Go, Rust, Ruby, PHP, etc.), not just Python.
- **🏗️ Full-Stack Analysis**: Generates unified documentation for projects containing both frontend (React, Next.js, Vue) and backend logic.
- **🛡️ Multi-Provider AI Fallback**: Implements a robust fallback chain across **Groq** and **OpenRouter** (Llama 3.3, Gemini 2.0, DeepSeek, Claude) to avoid rate limits.
- **📉 Intelligent Data Optimization**: Aggressively compresses large projects to fit within LLM token limits without losing architectural context.
- **💾 UI Export Tools**: One-click "Copy to Clipboard" and "Download as .md" features for instant documentation portability.
- **✨ Premium UI**: Sleek, modern glassmorphism design with responsive search and real-time generation feedback.

## 📁 Project Structure

- `/backend`: FastAPI server handling cloning, polyglot parsing, and AI orchestration.
- `/frontend`: Next.js 14 client with Tailwind CSS and Lucide icons.

## 🛠️ Prerequisites

- **Python 3.10+**
- **Node.js 18+**
- **Git** installed on your system path.

## 🚀 Getting Started

### 1. Backend Setup

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```
*Make sure your `.env` file in `/backend` contains `GROQ_API_KEY` and `OPENROUTER_API_KEY`.*

### 2. Frontend Setup

```bash
cd frontend
npm install
npm run dev
```
The app will be available at `http://localhost:3000`.

## 🧠 Technical Architecture

1. **Cloning**: Performs a shallow `--depth 1` clone into temporary system directories.
2. **Universal Parsing**: Scans the repo for source code, ignoring binary files and build artifacts (node_modules, dist, etc.).
3. **AI Logic**: Orchestrates a fallback loop across multiple models to ensure 99.9% documentation success rate.
4. **Cleanup**: Automatically purges cloned repositories from the system after analysis is complete.

## 📄 License
MIT License - Created by [narevignesh](https://github.com/narevignesh)
