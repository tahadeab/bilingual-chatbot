# 🤖 Bilingual AI Chatbot

[![CI](https://github.com/tahadeab/bilingual-chatbot/actions/workflows/ci.yml/badge.svg)](https://github.com/tahadeab/bilingual-chatbot/actions/workflows/ci.yml)

[![CodeQL](https://github.com/tahadeab/bilingual-chatbot/actions/workflows/codeql.yml/badge.svg)](https://github.com/tahadeab/bilingual-chatbot/actions/workflows/codeql.yml)
[![Graduation Project](https://img.shields.io/badge/Graduation%20Project-2025-blue.svg)](#license)

> **In 30 seconds:** a privacy-first bilingual (English/Spanish) AI chatbot that talks to a local Ollama model through Flask — no external AI APIs, automatic language detection, streaming UI and dark mode. `pip install -r requirements.txt && python app.py` after `ollama pull llama3.2`.

A professional bilingual (English/Spanish) AI chatbot powered by Flask and Ollama.

## ✨ Features

- 🌐 **Bilingual Support** - Automatically responds in English or Spanish based on user input
- ⚡ **Local AI** - Uses Ollama for 100% local inference (no external APIs)
- 🔒 **Privacy-First** - All data stays on your machine
- 🎨 **Modern UI** - Clean, responsive design with dark mode support
- 📱 **Mobile-Friendly** - Works seamlessly on all device sizes

## 📁 Project Structure

```
bilingual-chatbot/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── models/               # Database/ML models
│   └── __init__.py
├── routes/               # URL route handlers
│   ├── __init__.py
│   └── chat.py          # Chat endpoints
├── static/              # Static assets
│   ├── css/
│   │   └── style.css    # Custom styles
│   ├── js/
│   │   └── chat.js      # Chat functionality
│   └── assets/          # Images, fonts
└── templates/           # Jinja2 HTML templates
    ├── base.html        # Base layout
    ├── index.html       # Home page
    └── chat.html        # Chat interface
```

## 🚀 Quick Start

### Prerequisites

1. **Python 3.8+**
2. **Ollama** installed and running (https://ollama.com)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/tahadeab/bilingual-chatbot.git
cd bilingual-chatbot
```

2. **Create a virtual environment**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Start Ollama** (in a separate terminal)
```bash
# Pull a model first
ollama pull llama3.2

# Run Ollama
ollama run llama3.2
```

5. **Run the Flask app**
```bash
python app.py
```

6. **Open in browser**
```
http://localhost:5000/      → Auto-redirects to English
http://localhost:5000/en/   → English interface
http://localhost:5000/es/   → Spanish interface
```

## 🛠️ Configuration

### Environment Variables

Copy `.env.example` to `.env` and replace the placeholder values (loaded automatically via `python-dotenv`):

```env
SECRET_KEY=your-secret-key-here
OLLAMA_URL=http://localhost:11434  # Optional: customize Ollama endpoint
```

### Changing the Default Language

Edit `app.py`:

```python
DEFAULT_LANGUAGE = 'en'  # Change to 'es' for Spanish default
```

### Available Models

The chatbot supports any Ollama model:

| Model | Command |
|-------|---------|
| Llama 3.2 | `ollama pull llama3.2` |
| Mistral | `ollama pull mistral` |
| Phi-3 | `ollama pull phi3` |
| Gemma 2 | `ollama pull gemma2` |

## 🔌 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/\<lang\>/` | GET | Home page (en/es) |
| `/\<lang\>/chat` | GET | Chat interface |
| `/\<lang\>/api/chat` | POST | Send message to AI |
| `/\<lang\>/api/models` | GET | List available models |

### Example: POST /api/chat

```json
Request:
{
    "message": "Hello, how are you?",
    "model": "llama3.2"
}

Response:
{
    "reply": "I'm doing well, thank you for asking!"
}
```

## 🧪 Development

### Running in Debug Mode

```bash
FLASK_ENV=development python app.py
```

### Adding a New Language

1. Add code to `SUPPORTED_LANGUAGES` in `app.py`:
```python
SUPPORTED_LANGUAGES = ['en', 'es', 'fr']  # Added French
```

2. Create translations in `templates/`

3. Register the blueprint:
```python
register_chat_blueprint('fr')
```

## 📦 Deployment

### Using Gunicorn

```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Docker (optional)

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
```

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| "Cannot connect to Ollama" | Ensure Ollama is running on port 11434 |
| "Model not found" | Run `ollama pull llama3.2` first |
| 500 errors | Check Ollama status and restart Flask |
| CSS not loading | Clear browser cache |

## 📝 License

This project is created for educational purposes as part of a graduation thesis.

## 🙏 Acknowledgments

- [Flask](https://flask.palletsprojects.com/) - Web framework
- [Ollama](https://ollama.com/) - Local LLM inference
- [Tailwind CSS](https://tailwindcss.com/) - UI inspiration
