// =============================================================================
// API KEY & CONFIG INJECTION FROM BACKEND
// =============================================================================

let PUBLISH_KEY = '';
let API_KEY = '';
let BACKEND_URL = 'http://localhost:5001';
let SELECTED_MODEL = 'openai';  // Default model
let AVAILABLE_MODELS = [];

// Fetch configuration from backend
async function loadConfig() {
    try {
        const response = await fetch(`${BACKEND_URL}/config`);
        if (response.ok) {
            const config = await response.json();
            PUBLISH_KEY = config.publish_key || '';
            AVAILABLE_MODELS = config.available_models || ['openai', 'gemini'];
            SELECTED_MODEL = config.default_model || 'openai';
            console.log('✅ Config loaded:', { models: AVAILABLE_MODELS, default: SELECTED_MODEL });
            updateModelSelector();
        }
    } catch (error) {
        console.log('ℹ️  Backend config not available, using defaults');
        AVAILABLE_MODELS = ['openai', 'gemini'];
        updateModelSelector();
    }
}

// Update model selector in UI
function updateModelSelector() {
    const modelSelect = document.getElementById('modelSelect');
    if (!modelSelect) {
        console.log('Model selector not in DOM yet');
        return;
    }
    modelSelect.innerHTML = '';
    AVAILABLE_MODELS.forEach(model => {
        const option = document.createElement('option');
        option.value = model;
        option.textContent = model === 'openai' ? '🤖 OpenAI GPT-4' : '✨ Google Gemini';
        if (model === SELECTED_MODEL) option.selected = true;
        modelSelect.appendChild(option);
    });
}

loadConfig();

// =============================================================================
// DOM ELEMENTS
// =============================================================================
const sidebar = document.getElementById('sidebar');
const sidebarOverlay = document.getElementById('sidebarOverlay');
const menuToggleBtn = document.getElementById('menuToggleBtn');
const closeSidebarBtn = document.getElementById('closeSidebarBtn');
const newChatBtn = document.getElementById('newChatBtn');
const settingsBtn = document.getElementById('settingsBtn');
const helpBtn = document.getElementById('helpBtn');
const activityBtn = document.getElementById('activityBtn');
const messageInput = document.getElementById('messageInput');
const sendBtn = document.getElementById('sendBtn');
const chatArea = document.getElementById('chatArea');
const emptyState = document.getElementById('emptyState');
const messagesContainer = document.getElementById('messagesContainer');
const settingsModalOverlay = document.getElementById('settingsModalOverlay');
const settingsModal = document.getElementById('settingsModal');

// =============================================================================
// STATE MANAGEMENT
// =============================================================================
let messages = [];
let isLoading = false;
let currentSessionId = "session_" + Date.now();

// =============================================================================
// SIDEBAR FUNCTIONALITY
// =============================================================================

// Toggle sidebar on mobile
menuToggleBtn.addEventListener('click', () => {
    sidebar.classList.remove('-translate-x-full');
    sidebarOverlay.classList.add('active');
});

closeSidebarBtn.addEventListener('click', () => {
    sidebar.classList.add('-translate-x-full');
    sidebarOverlay.classList.remove('active');
});

// Close sidebar when overlay is clicked
sidebarOverlay.addEventListener('click', () => {
    sidebar.classList.add('-translate-x-full');
    sidebarOverlay.classList.remove('active');
});

// =============================================================================
// CHAT FUNCTIONALITY
// =============================================================================

// New Chat Button - Clear chat and show empty state
newChatBtn.addEventListener('click', () => {
    messages = [];
    messagesContainer.innerHTML = '';
    messagesContainer.style.display = 'none';
    emptyState.style.display = 'flex';
    messageInput.value = '';
    messageInput.style.height = 'auto';
    sidebar.classList.add('-translate-x-full');
    sidebarOverlay.classList.remove('active');
});

// Auto-expand input field
messageInput.addEventListener('input', () => {
    messageInput.style.height = 'auto';
    messageInput.style.height = Math.min(messageInput.scrollHeight, 120) + 'px';
});

// Send message
sendBtn.addEventListener('click', sendMessage);
messageInput.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        sendMessage();
    }
});

async function sendMessage() {
    const text = messageInput.value.trim();
    if (!text || isLoading) return;

    // Get selected model
    const modelSelect = document.getElementById('modelSelect');
    const selectedModel = modelSelect ? modelSelect.value : SELECTED_MODEL;

    // Hide empty state and show chat
    emptyState.style.display = 'none';
    messagesContainer.style.display = 'block';

    // Add user message to state and UI
    messages.push({ role: 'user', content: text });
    renderMessage('user', text);

    // Clear input
    messageInput.value = '';
    messageInput.style.height = 'auto';

    // Show loading state
    isLoading = true;
    const loadingId = showLoadingMessage();

    try {
        // Call backend API with model parameter
        const response = await fetch(`${BACKEND_URL}/chat`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                message: text,
                sessionId: currentSessionId,
                model: selectedModel  // Send selected AI model
            }),
        });

        if (!response.ok) {
            const errorData = await response.json().catch(() => ({}));
            throw new Error(`HTTP error! status: ${response.status} - ${errorData.error || ''}`);
        }

        const data = await response.json();
        const aiReply = data.reply || 'Sorry, I could not process your request.';
        const modelUsed = data.model_used || selectedModel;

        // Remove loading message and add AI response
        removeLoadingMessage(loadingId);
        messages.push({ role: 'assistant', content: aiReply });
        renderMessage('assistant', aiReply, modelUsed);

    } catch (error) {
        console.error('Error sending message:', error);
        removeLoadingMessage(loadingId);
        renderMessage('assistant', `Sorry, something went wrong: ${error.message}`);
        messages.push({ role: 'assistant', content: `Sorry, something went wrong: ${error.message}` });
    } finally {
        isLoading = false;
        messagesContainer.scrollTop = messagesContainer.scrollHeight;
    }
}

// =============================================================================
// MESSAGE RENDERING
// =============================================================================

function renderMessage(role, content) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `chat-message ${role} flex gap-4 mb-6`;

    if (role === 'user') {
        messageDiv.innerHTML = `
            <div class="flex-1"></div>
            <div class="bg-[#2a2a2a] rounded-2xl px-6 py-3 max-w-xl">
                <p class="text-white whitespace-pre-wrap break-words">${escapeHtml(content)}</p>
            </div>
        `;
    } else {
        messageDiv.innerHTML = `
            <div class="flex-shrink-0 w-8 h-8 rounded-full bg-blue-600 flex items-center justify-center">
                <span class="text-white font-bold">G</span>
            </div>
            <div class="flex-1 max-w-2xl">
                <p class="text-[#d0d0d0] whitespace-pre-wrap break-words">${escapeHtml(content)}</p>
            </div>
        `;
    }

    messagesContainer.appendChild(messageDiv);
}

function showLoadingMessage() {
    const loadingDiv = document.createElement('div');
    const loadingId = `loading-${Date.now()}`;
    loadingDiv.id = loadingId;
    loadingDiv.className = 'chat-message ai flex gap-4 mb-6';
    loadingDiv.innerHTML = `
        <div class="flex-shrink-0 w-8 h-8 rounded-full bg-blue-600 flex items-center justify-center">
            <span class="text-white font-bold">G</span>
        </div>
        <div class="flex items-center gap-2">
            <div class="w-2 h-2 bg-[#8a8a8a] rounded-full animate-pulse"></div>
            <div class="w-2 h-2 bg-[#8a8a8a] rounded-full animate-pulse" style="animation-delay: 0.2s;"></div>
            <div class="w-2 h-2 bg-[#8a8a8a] rounded-full animate-pulse" style="animation-delay: 0.4s;"></div>
        </div>
    `;
    messagesContainer.appendChild(loadingDiv);
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
    return loadingId;
}

function removeLoadingMessage(loadingId) {
    const loadingDiv = document.getElementById(loadingId);
    if (loadingDiv) {
        loadingDiv.remove();
    }
}

// =============================================================================
// SETTINGS MODAL
// =============================================================================

settingsBtn.addEventListener('click', () => {
    settingsModalOverlay.classList.toggle('active');
});

settingsModalOverlay.addEventListener('click', (e) => {
    if (e.target === settingsModalOverlay) {
        settingsModalOverlay.classList.remove('active');
    }
});

// =============================================================================
// FOOTER ICON BUTTONS
// =============================================================================

helpBtn.addEventListener('click', () => {
    alert('Help: For assistance, visit our documentation or contact support.');
});

activityBtn.addEventListener('click', () => {
    alert('Activity: View your chat history and recent interactions.');
});

// =============================================================================
// SUGGESTION CARDS
// =============================================================================

document.querySelectorAll('.suggestion-card').forEach(card => {
    card.addEventListener('click', () => {
        const suggestion = card.querySelector('.font-semibold').textContent;
        messageInput.value = suggestion;
        messageInput.style.height = 'auto';
        messageInput.style.height = messageInput.scrollHeight + 'px';
        messageInput.focus();
    });
});

// =============================================================================
// UTILITY FUNCTIONS
// =============================================================================

function generateSessionId() {
    return `session_${Date.now()}`;
}

function escapeHtml(text) {
    const map = {
        '&': '&amp;',
        '<': '&lt;',
        '>': '&gt;',
        '"': '&quot;',
        "'": '&#039;',
    };
    return text.replace(/[&<>"']/g, m => map[m]);
}

// =============================================================================
// INITIALIZATION
// =============================================================================

console.log('Gemini Chat UI initialized successfully');
messageInput.focus();
