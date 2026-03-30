from flask import Flask, g, redirect, url_for, request
from flask_babel import Babel, _, lazy_gettext as _l
import os

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')

# Supported languages (English and Spanish)
SUPPORTED_LANGUAGES = ['en', 'es']
DEFAULT_LANGUAGE = 'en'

# Initialize Babel
babel = Babel(app)

# Locale and timezone selectors
@babel.localeselector
def get_locale():
    # Check URL parameter first
    lang = request.args.get('lang')
    if lang in SUPPORTED_LANGUAGES:
        return lang
    
    # Check stored session language
    if hasattr(g, 'lang_code') and g.lang_code in SUPPORTED_LANGUAGES:
        return g.lang_code
    
    # Fallback to request accept languages
    return request.accept_languages.best_match(SUPPORTED_LANGUAGES) or DEFAULT_LANGUAGE

@babel.timezoneselector
def get_timezone():
    return 'UTC'

# Language middleware
@app.before_request
def before_request():
    """Extract language code from URL if present"""
    parts = request.path.strip('/').split('/')
    if len(parts) > 0 and parts[0] in SUPPORTED_LANGUAGES:
        g.lang_code = parts[0]
    else:
        g.lang_code = DEFAULT_LANGUAGE

@app.route('/')
def root_redirect():
    """Redirect root to default language"""
    return redirect(url_for('chat.index', lang_code=DEFAULT_LANGUAGE))

# Create language-specific blueprints
def register_chat_blueprint(lang_code):
    from routes.chat import bp as chat_bp
    app.register_blueprint(chat_bp, url_prefix=f'/{lang_code}')

# Register blueprints for all supported languages
for lang in SUPPORTED_LANGUAGES:
    register_chat_blueprint(lang)

# Error handlers
@app.errorhandler(404)
def not_found_error(error):
    return {'error': 'Not found'}, 404

@app.errorhandler(500)
def internal_error(error):
    return {'error': 'Internal server error'}, 500

if __name__ == '__main__':
    print("=" * 60)
    print("🤖 Bilingual AI Chatbot")
    print("=" * 60)
    print("Supported languages: English (en) | Spanish (es)")
    print("Routes:")
    print("  http://localhost:5000/en/     - English interface")
    print("  http://localhost:5000/es/     - Spanish interface")
    print("  http://localhost:5000/        - Redirects to default (en)")
    print("=" * 60)
    print("\nMake sure Ollama is running on port 11434!")
    print("Run: ollama run llama3.2")
    print("=" * 60)
    
    app.run(debug=True, host='0.0.0.0', port=5000)