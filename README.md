markdown
# LLM Assistant: FastAPI & LangChain Integration

A lightweight web application that integrates an LLM using **LangChain** and serves a clean frontend via **FastAPI**. It includes structured JSON logging for request analysis and a simple interface for user interaction.

## 🚀 Features
*   **AI-Powered Responses**: Integrated with OpenAI's `gpt-4o` via LangChain.
*   **Modern Backend**: Built with FastAPI for high-performance asynchronous request handling.
*   **Structured Logging**: All activities are logged to `stdout` in JSON format with contextual data (e.g., duration, question length).
*   **Minimalist Frontend**: A responsive HTML/JS interface served directly by the backend.

## 📁 Project Structure
```text
.
├── main.py              # FastAPI backend logic and LLM integration
├── index.html           # Minimalist frontend interface
├── DEPLOYMENT.md        # Detailed instructions for DevOps engineers
├── requirements.txt     # Project dependencies
└── README.md            # Project overview (this file)