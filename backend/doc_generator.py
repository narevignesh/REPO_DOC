import os
import json
from groq import Groq
from openai import OpenAI  # Used for OpenRouter
from dotenv import load_dotenv

load_dotenv()

# Initialize clients
groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))
openrouter_client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)

def optimize_repo_data(repo_data: list, max_chars: int = 15000) -> list:
    """
    Intelligently trims project data to fit within shared/free tier TPM limits.
    Very aggressive truncation for free tier compatibility.
    """
    total_len = len(json.dumps(repo_data))
    if total_len <= max_chars:
        return repo_data

    optimized_data = []
    for item in repo_data:
        new_item = item.copy()
        if "content" in new_item and "summary" in new_item["content"]:
            summary = new_item["content"]["summary"]
            # Keep only the first 250 characters of snippets for large projects
            if len(summary) > 250:
                new_item["content"]["summary"] = summary[:250] + "... [trimmed]"
        optimized_data.append(new_item)
    
    return optimized_data

def generate_documentation(repo_data: list) -> str:
    """
    Generates documentation using a fallback chain across multiple AI providers.
    """
    # Pre-process data for free tier limits
    repo_data = optimize_repo_data(repo_data)
    
    prompt = f"""
    You are a world-class Full-Stack Solution Architect and Senior Technical Writer. Generate professional Markdown documentation for this repository.
    
    Project Data:
    {json.dumps(repo_data, indent=2)}
    
    Required Sections: 🚀 Overview, 🏗️ Tech Stack, 📁 Unified File Structure, 📦 Setup, 🔌 API Reference, 💻 Frontend/UI, 📚 Module Breakdown.
    Guidelines: Use clear headings, emojis, and copy-pasteable code examples.
    """

    # Primary and fallback models across Groq and OpenRouter
    fallback_chain = [
        {"provider": "groq", "model": "llama-3.3-70b-versatile"},
        {"provider": "openrouter", "model": "google/gemini-2.0-flash-001"},
        {"provider": "openrouter", "model": "deepseek/deepseek-r1-distill-llama-70b"},
        {"provider": "groq", "model": "llama-3.1-8b-instant"},
        {"provider": "openrouter", "model": "anthropic/claude-3.5-haiku"},
    ]

    last_error = ""
    for entry in fallback_chain:
        provider = entry["provider"]
        model = entry["model"]
        try:
            print(f"Attempting generation with {provider} ({model})...")
            
            if provider == "groq":
                completion = groq_client.chat.completions.create(
                    model=model,
                    messages=[
                        {"role": "system", "content": "You are a senior technical writer."},
                        {"role": "user", "content": prompt}
                    ],
                    temperature=0.3,
                    max_tokens=8192
                )
            else:
                completion = openrouter_client.chat.completions.create(
                    model=model,
                    messages=[
                        {"role": "system", "content": "You are a senior technical writer."},
                        {"role": "user", "content": prompt}
                    ],
                    extra_headers={
                        "HTTP-Referer": "http://localhost:3000",
                        "X-Title": "Repo Doc Generator",
                    },
                    temperature=0.3,
                    max_tokens=8192
                )
            
            return completion.choices[0].message.content
        except Exception as e:
            last_error = str(e)
            print(f"{provider.capitalize()} error on {model}: {last_error}")
            continue

    return f"Failed to generate documentation after exhaustive fallback. Last error: {last_error}"
