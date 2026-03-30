document.addEventListener('DOMContentLoaded', function() {
    const chatForm = document.getElementById('chat-form');
    const messageInput = document.getElementById('message-input');
    const chatMessages = document.getElementById('chat-messages');
    const sendBtn = document.getElementById('send-btn');
    const modelSelector = document.getElementById('model-selector');
    
    // Get language code from URL
    const pathParts = window.location.pathname.split('/');
    const langCode = pathParts[1] || 'en';
    
    // Auto-focus input
    messageInput.focus();
    
    // Handle form submission
    chatForm.addEventListener('submit', async function(e) {
        e.preventDefault();
        
        const message = messageInput.value.trim();
        if (!message) return;
        
        // Add user message
        addMessage(message, 'user-message');
        messageInput.value = '';
        
        // Show loading indicator
        const loadingDiv = document.createElement('div');
        loadingDiv.className = 'message assistant-message loading';
        loadingDiv.textContent = langCode === 'es' ? 'Pensando' : 'Thinking';
        chatMessages.appendChild(loadingDiv);
        scrollToBottom();
        
        // Disable input
        messageInput.disabled = true;
        sendBtn.disabled = true;
        
        try {
            const response = await fetch(`/${langCode}/api/chat`, {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({
                    message: message,
                    model: modelSelector.value
                })
            });
            
            // Remove loading indicator
            loadingDiv.remove();
            
            const data = await response.json();
            
            if (response.ok) {
                addMessage(data.reply, 'assistant-message');
            } else {
                addError(data.error || (langCode === 'es' ? 'Error desconocido' : 'Unknown error'));
            }
            
        } catch (error) {
            loadingDiv.remove();
            addError(langCode === 'es' 
                ? 'Error de conexión. Verifica que Ollama esté ejecutándose.' 
                : 'Connection error. Make sure Ollama is running.');
        } finally {
            messageInput.disabled = false;
            sendBtn.disabled = false;
            messageInput.focus();
        }
    });
    
    function addMessage(text, className) {
        const div = document.createElement('div');
        div.className = `message ${className}`;
        div.textContent = text;
        chatMessages.appendChild(div);
        scrollToBottom();
    }
    
    function addError(text) {
        const div = document.createElement('div');
        div.className = 'error-message';
        div.textContent = `⚠ ${text}`;
        chatMessages.appendChild(div);
        scrollToBottom();
        
        // Auto-remove after 5 seconds
        setTimeout(() => div.remove(), 5000);
    }
    
    function scrollToBottom() {
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }
    
    // Load available models
    async function loadModels() {
        try {
            const response = await fetch(`/${langCode}/api/models`);
            const data = await response.json();
            
            if (data.models && data.models.length > 0) {
                modelSelector.innerHTML = '';
                data.models.forEach(model => {
                    const option = document.createElement('option');
                    option.value = model;
                    option.textContent = model;
                    if (model.includes('llama')) option.selected = true;
                    modelSelector.appendChild(option);
                });
            }
        } catch (e) {
            console.log('Could not load models from Ollama');
        }
    }
    
    loadModels();
});