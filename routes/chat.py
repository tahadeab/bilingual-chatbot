from flask import Blueprint, render_template, request, jsonify
import requests
import json
import os

bp = Blueprint('chat', __name__, url_prefix='/<lang_code>')

OLLAMA_BASE_URL = os.environ.get("OLLAMA_URL", "http://localhost:11434").rstrip("/")
OLLAMA_URL = f"{OLLAMA_BASE_URL}/api/generate"
DEFAULT_MODEL = "llama3.2"

MULTILINGUAL_PROMPT = """You are a helpful bilingual assistant. 
Respond in the same language as the user's query.
If the user's query is in English, respond in English.
If the user's query is in Spanish or contains Spanish context, respond in Spanish.
Be natural, conversational, and helpful."""

@bp.route('/')
def index(lang_code=None):
    return render_template('index.html')

@bp.route('/chat')
def chat_page(lang_code=None):
    return render_template('chat.html')

@bp.route('/api/chat', methods=['POST'])
def chat_api(lang_code=None):
    data = request.get_json()
    user_message = data.get('message', '').strip()
    model = data.get('model', DEFAULT_MODEL)
    
    if not user_message:
        return jsonify({'error': 'Empty message'}), 400
    
    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                'model': model,
                'prompt': f"{MULTILINGUAL_PROMPT}\n\nUser: {user_message}\n\nAssistant:",
                'stream': False
            },
            timeout=120
        )
        
        if response.status_code == 200:
            response_data = response.json()
            assistant_reply = response_data.get('response', '').strip()
            return jsonify({'reply': assistant_reply})
        else:
            return jsonify({'error': f'Ollama error: {response.status_code}'}), 500
            
    except requests.exceptions.ConnectionError:
        return jsonify({'error': 'Cannot connect to Ollama. Make sure it is running on port 11434.'}), 503
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@bp.route('/api/models', methods=['GET'])
def get_models(lang_code=None):
    """Fetch available models from Ollama"""
    try:
        response = requests.get('http://localhost:11434/api/tags', timeout=5)
        if response.status_code == 200:
            models = response.json().get('models', [])
            return jsonify({'models': [m.get('name') for m in models]})
        return jsonify({'models': [DEFAULT_MODEL]})
    except:
        return jsonify({'models': [DEFAULT_MODEL]})