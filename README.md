# 🔥 Web Summarizer

A clean, sharp Python micro-project that scrapes a webpage, feeds it into an LLM, and returns a polished markdown summary — perfect for real-world automation pipelines, agents, and AstraCore tooling.

## 🚀 Features

- Extracts readable text content from any static website.
- Summarizes using OpenAI or local LLMs (Ollama, Groq, etc.).
- Rich-formatted terminal output for clean readability.
- Fully CLI-ready:

```
python web_summarize.py https://example.com
```

## 🧩 Project Structure

```
web-summarizer/
│
├── scraper.py          # Web scraping + cleaning logic
├── web_summarize.py    # CLI entry point + Rich output + LLM calls
└── README.md           # Documentation
```

## 🛠 Installation

```
pip install requests beautifulsoup4 openai rich python-dotenv
```

Create a `.env` file:

```
OPENAI_API_KEY=sk-proj-xxxx
```

## 💻 Usage

```
python web_summarize.py https://quotes.toscrape.com
```

### Example Output

```
🔥 SUMMARY: Quotes.toscrape.com
— “A playground of famous quotes wrapped in a retro HTML shell…”
```

## 🌌 Part of Astra Labs

This project is part of **Astra Labs**, Mark’s growing suite of polished, real-world AI engineering tools — sharpened, structured, and future-proof.
