const CONFIG = {
    classes: {
        'Depression': {
            emoji: '😔',
            message: 'Your text shows signs of depression. Please consider speaking to someone you trust or a mental health professional.',
            showWarning: true,
            warningType: 'danger',
            tips: ['Talk to someone you trust about how you are feeling', 'Consult a mental health professional or therapist', 'Try light physical activity daily — even a short walk helps', 'Establish a regular sleep schedule and daily routine']
        },
        'Suicidal': {
            emoji: '🆘',
            message: '⚠️ Please reach out immediately. You are not alone — call a crisis helpline or go to your nearest emergency room right now.',
            showWarning: true,
            warningType: 'critical',
            tips: ['Call a suicide prevention hotline immediately', 'Go to the nearest emergency room if you feel unsafe', 'Reach out to a trusted friend or family member right now', 'Seek urgent evaluation from a mental health professional']
        },
        'Anxiety': {
            emoji: '😰',
            displayName: 'Anxiety & Stress',
            message: 'Your text shows signs of anxiety or stress. Try some grounding techniques — slow breathing can help calm your mind right now.',
            showWarning: true,
            warningType: 'warning',
            tips: ['Practice deep breathing (inhale 4s, hold 4s, exhale 4s)', 'Try mindfulness or grounding techniques (5-4-3-2-1 method)', 'Reduce caffeine and alcohol intake', 'Write down your worries to get them out of your head'],
            note: "The stress class after cleaning was 159 rows only so it's very few to test or to train so i merged them together"
        },
        'Stress': {
            emoji: '😫',
            message: 'You seem stressed. Breaking tasks into smaller steps and taking short breaks can make a big difference.',
            showWarning: true,
            warningType: 'warning',
            tips: ['Take short, frequent breaks during work or study', 'Prioritize tasks and break them into smaller steps', 'Listen to calming music or engage in a relaxing hobby', 'Ensure you are getting enough sleep (7-9 hours)']
        },
        'Normal': {
            emoji: '😊',
            message: "You seem to be in a good place! Keep taking care of yourself and maintain those healthy habits. 🌱",
            showWarning: false,
            warningType: 'normal',
            tips: ['Continue practicing gratitude and positive thinking', 'Maintain a healthy work-life balance', 'Keep up with healthy habits (nutrition, sleep, exercise)', 'Make time for hobbies and activities you enjoy']
        }
    }
};

document.addEventListener('DOMContentLoaded', () => {
    // --- STATE MANAGEMENT ---
    let chats = JSON.parse(localStorage.getItem('fahmak_chats')) || [];
    let currentChatId = chats.length > 0 ? chats[0].id : null;

    // --- DOM ELEMENTS (Declared BEFORE use to prevent ReferenceErrors) ---
    const trail = document.getElementById('mouse-trail');
    const nameModal = document.getElementById('name-modal');
    const nameInput = document.getElementById('user-name-input');
    const startBtn = document.getElementById('start-btn');
    const mainApp = document.getElementById('main-app');
    const sidebarName = document.getElementById('sidebar-name');
    const avatarImg = document.getElementById('user-avatar-img');
    const editBtn = document.getElementById('edit-profile-btn');
    const avatarContainer = document.getElementById('avatar-container');
    const avatarUpload = document.getElementById('avatar-upload');
    const historyList = document.getElementById('history-list');
    const newChatBtn = document.getElementById('new-chat-btn');
    const chatInput = document.getElementById('chat-input');
    const sendBtn = document.getElementById('send-btn');
    const chatWindow = document.getElementById('chat-window');
    const clearBtn = document.getElementById('clear-chat-btn');
    const downloadBtn = document.getElementById('download-chat-btn');
    const chipBtns = document.querySelectorAll('.chip');

    // --- MOUSE TRAIL ANIMATION ---
    let mouseX = window.innerWidth / 2, mouseY = window.innerHeight / 2;
    let trailX = window.innerWidth / 2, trailY = window.innerHeight / 2;

    document.addEventListener('mousemove', (e) => { mouseX = e.clientX; mouseY = e.clientY; });

    function animateTrail() {
        if (!trail) return;
        trailX += (mouseX - trailX) * 0.15;
        trailY += (mouseY - trailY) * 0.15;
        trail.style.left = trailX + 'px';
        trail.style.top = trailY + 'px';
        requestAnimationFrame(animateTrail);
    }
    animateTrail();

    document.addEventListener('mouseover', (e) => {
        if (!trail) return;
        if (e.target.closest('button, input, .history-item, .hover-word, .profile-avatar')) {
            trail.style.transform = 'translate(-50%, -50%) scale(0.4)';
        }
    });
    document.addEventListener('mouseout', (e) => {
        if (!trail) return;
        if (e.target.closest('button, input, .history-item, .hover-word, .profile-avatar')) {
            trail.style.transform = 'translate(-50%, -50%) scale(1)';
        }
    });

    // --- CORE FUNCTIONS ---
    function saveChats() {
        localStorage.setItem('fahmak_chats', JSON.stringify(chats));
    }

    function createNewChat() {
        const newChat = {
            id: Date.now().toString(),
            title: 'New Conversation',
            messages: []
        };
        chats.unshift(newChat); // add to top
        currentChatId = newChat.id;
        saveChats();
        renderChatHistory();
        renderMessages();
    }

    function wrapWordsForHover(text) {
        if (!text) return '';
        return text.split(' ').map(word => {
            if (word.startsWith('<') || word.includes('href=')) return word;
            return `<span class="hover-word">${word}</span>`;
        }).join(' ');
    }

    function renderChatHistory() {
        if (!historyList) return;
        historyList.innerHTML = '';
        chats.forEach((chat) => {
            const item = document.createElement('div');
            item.className = `history-item ${chat.id === currentChatId ? 'active' : ''}`;

            const content = document.createElement('div');
            content.className = 'history-content';
            content.innerHTML = `
                <h5>${chat.title}</h5>
                <p>${chat.messages.length > 0 ? chat.messages[chat.messages.length - 1].text : 'No messages yet...'}</p>
            `;

            content.addEventListener('click', () => {
                currentChatId = chat.id;
                renderChatHistory();
                renderMessages();
            });

            // 3 dots menu
            const menuBtn = document.createElement('button');
            menuBtn.className = 'menu-btn';
            menuBtn.innerHTML = '⋮';

            const dropdown = document.createElement('div');
            dropdown.className = 'menu-dropdown';
            dropdown.innerHTML = `
                <button class="rename-opt">Rename</button>
                <button class="delete-opt">Delete</button>
            `;

            menuBtn.addEventListener('click', (e) => {
                e.stopPropagation();
                document.querySelectorAll('.menu-dropdown').forEach(d => d.classList.remove('show'));
                dropdown.classList.toggle('show');
                dropdown.style.top = (menuBtn.getBoundingClientRect().bottom) + 'px';
                dropdown.style.right = (window.innerWidth - menuBtn.getBoundingClientRect().right) + 'px';
                document.body.appendChild(dropdown);
            });

            dropdown.querySelector('.rename-opt').addEventListener('click', (e) => {
                e.stopPropagation();
                const newTitle = prompt('Enter new chat title:', chat.title);
                if (newTitle) {
                    chat.title = newTitle.trim();
                    saveChats();
                    renderChatHistory();
                }
                dropdown.remove();
            });

            dropdown.querySelector('.delete-opt').addEventListener('click', (e) => {
                e.stopPropagation();
                if (confirm('Are you sure you want to delete this chat?')) {
                    chats = chats.filter(c => c.id !== chat.id);
                    if (chats.length === 0) createNewChat();
                    else if (currentChatId === chat.id) currentChatId = chats[0].id;
                    saveChats();
                    renderChatHistory();
                    renderMessages();
                }
                dropdown.remove();
            });

            item.appendChild(content);
            item.appendChild(menuBtn);
            historyList.appendChild(item);
        });
    }

    function appendMessageUI(role, htmlContent, timeStr) {
        if (!chatWindow) return;
        const wrapper = document.createElement('div');
        wrapper.className = `message-wrapper ${role}`;

        const msgDiv = document.createElement('div');
        msgDiv.className = 'message';
        if (role === 'user') {
            msgDiv.innerHTML = wrapWordsForHover(htmlContent);
        } else {
            msgDiv.innerHTML = htmlContent;
        }

        const timeSpan = document.createElement('span');
        timeSpan.className = 'message-time';
        timeSpan.textContent = timeStr;

        wrapper.appendChild(msgDiv);
        wrapper.appendChild(timeSpan);
        chatWindow.appendChild(wrapper);
        chatWindow.scrollTop = chatWindow.scrollHeight;
    }

    function renderMessages() {
        if (!chatWindow) return;
        chatWindow.innerHTML = '';
        const currentChat = chats.find(c => c.id === currentChatId);
        if (currentChat && currentChat.messages) {
            currentChat.messages.forEach(msg => appendMessageUI(msg.role, msg.htmlContent, msg.time));
        }
        chatWindow.scrollTop = chatWindow.scrollHeight;
    }

    function showTypingIndicator() {
        if (!chatWindow) return;
        const wrapper = document.createElement('div');
        wrapper.className = `message-wrapper bot typing-msg`;
        wrapper.id = 'typing-indicator';
        wrapper.innerHTML = `<div class="message"><div class="typing-indicator"><div class="dot"></div><div class="dot"></div><div class="dot"></div></div></div>`;
        chatWindow.appendChild(wrapper);
        chatWindow.scrollTop = chatWindow.scrollHeight;
    }

    async function sendMessage() {
        if (!chatInput) return;
        const text = chatInput.value.trim();
        if (!text) return;

        chatInput.value = '';
        const timeStr = new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });

        const currentChat = chats.find(c => c.id === currentChatId);
        if (currentChat) {
            currentChat.messages.push({ role: 'user', text: text, htmlContent: text, time: timeStr });
            if (currentChat.messages.length === 1 && currentChat.title === 'New Conversation') {
                currentChat.title = text.substring(0, 25) + (text.length > 25 ? '...' : '');
            }
        }

        saveChats();
        renderChatHistory();
        appendMessageUI('user', text, timeStr);
        showTypingIndicator();

        try {
            const response = await fetch('/api/send', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ message: text })
            });

            if (!response.ok) throw new Error('API Error');
            const data = await response.json();

            document.getElementById('typing-indicator')?.remove();

            const { response: botText, label, confidence } = data;
            let htmlContent = `<div class="bot-text">${wrapWordsForHover(botText)}</div>`;

            if (label && label !== 'Unknown') {
                const confData = CONFIG.classes[label];
                if (confData) {
                    const icons = ['✅', '💊', '🏃', '🧘', '📞'];
                    const tipsHtml = confData.tips.map((tip, i) => `
                        <div class="tip-item">
                            <span class="tip-icon">${icons[i % icons.length]}</span> 
                            <span>${wrapWordsForHover(tip)}</span>
                        </div>
                    `).join('');

                    const labelClass = label.toLowerCase();
                    const displayName = confData.displayName || label;

                    let distHtml = '';
                    if (data.probabilities) {
                        for (const [cls, prob] of Object.entries(data.probabilities)) {
                            const clsClass = cls.toLowerCase();
                            distHtml += `
                                <div class="dist-row">
                                    <span class="dist-label">${cls}</span>
                                    <div class="dist-bar-container">
                                        <div class="dist-bar-fill bg-${clsClass}" style="width: ${prob}%"></div>
                                    </div>
                                    <span class="dist-val">${prob.toFixed(1)}%</span>
                                </div>
                            `;
                        }
                    }

                    // Build the status message box — logic varies by state
                    const warningTypeStyles = {
                        'critical': 'background:#fff0f0; border-left:4px solid #e74c3c; color:#c0392b;',
                        'danger': 'background:#fff4f0; border-left:4px solid #e67e22; color:#a04000;',
                        'warning': 'background:#fffbf0; border-left:4px solid #f39c12; color:#856404;',
                        'normal': 'background:#f0faf5; border-left:4px solid #27ae60; color:#1a6b3a;',
                    };
                    const boxStyle = warningTypeStyles[confData.warningType] || warningTypeStyles['normal'];
                    const statusMessageHtml = confData.showWarning
                        ? `<div class="warning-box" style="${boxStyle} border-radius:8px; padding:12px 16px; margin:12px 0; font-size:14px;">${confData.message}</div>`
                        : `<div class="warning-box" style="${boxStyle} border-radius:8px; padding:12px 16px; margin:12px 0; font-size:14px;">${confData.message}</div>`;

                    htmlContent += `
                        <div class="diagnosis-card" data-status="${label}" style="--status-color: ${confData.color || '#3b82f6'}">
                            <div class="result-header">
                                <div class="emoji-circle">${confData.emoji}</div>
                                <div class="diagnosis-info">
                                    <span class="diagnosis-badge">Diagnosis</span>
                                    <h2 class="diagnosis-title color-${labelClass}">${displayName}</h2>
                                    <span class="diagnosis-subtitle color-${labelClass}">${displayName}</span>
                                </div>
                            </div>

                            ${confData.note ? `
                            <div class="merge-note" style="margin-top: 8px; font-size: 13px; line-height: 1.4; color: #a5b4fc; background: rgba(255,255,255,0.06); padding: 10px 12px; border-radius: 6px; border-left: 3px solid #6366f1; margin-bottom: 12px;">
                                ℹ️ <strong>Note:</strong> ${confData.note}
                            </div>
                            ` : ''}

                            ${statusMessageHtml}

                            <div class="tips-section">
                                <h4>💡 What you can do now</h4>
                                ${tipsHtml}
                            </div>

                            <div class="confidence-section">
                                <h4>🎯 Model confidence in this classification</h4>
                                <div class="progress-bar-container">
                                    <div class="progress-bar-fill" style="width: ${confidence}%"></div>
                                </div>
                                <h3 class="confidence-text">${confidence}%</h3>
                            </div>

                            ${distHtml ? `
                            <div class="distribution-section">
                                <h4>📊 Probability distribution across all classes</h4>
                                ${distHtml}
                            </div>
                            ` : ''}
                        </div>
                    `;
                }
            }

            const botTime = new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
            if (currentChat) {
                currentChat.messages.push({ role: 'bot', text: botText, htmlContent: htmlContent, time: botTime });
            }
            saveChats();
            renderChatHistory();
            appendMessageUI('bot', htmlContent, botTime);

        } catch (error) {
            console.error(error);
            document.getElementById('typing-indicator')?.remove();
            const errHtml = `<div class="bot-text" style="color:red;">Sorry, an error occurred while connecting to the server. Is the backend running?</div>`;
            const botTime = new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
            if (currentChat) {
                currentChat.messages.push({ role: 'bot', text: 'Error connecting to server.', htmlContent: errHtml, time: botTime });
            }
            saveChats();
            appendMessageUI('bot', errHtml, botTime);
        }
    }

    function setUserData(name, avatarDataUrl) {
        if (nameModal) nameModal.style.display = 'none';
        if (sidebarName) sidebarName.textContent = name;
        if (avatarImg) {
            if (avatarDataUrl) {
                avatarImg.src = avatarDataUrl;
            } else {
                avatarImg.src = `https://ui-avatars.com/api/?name=${encodeURIComponent(name)}&background=ebf4ff&color=3b82f6`;
            }
        }
        if (mainApp) mainApp.style.display = 'flex';
        renderChatHistory();
        renderMessages();
    }

    // --- EVENT LISTENERS ---
    if (startBtn) {
        startBtn.addEventListener('click', () => {
            const name = nameInput ? nameInput.value.trim() || 'Guest' : 'Guest';
            localStorage.setItem('fahmak_user_name', name);
            setUserData(name, null);
        });
    }

    if (nameInput && startBtn) {
        nameInput.addEventListener('keypress', (e) => { if (e.key === 'Enter') startBtn.click(); });
    }

    if (editBtn) {
        editBtn.addEventListener('click', () => {
            const currentName = localStorage.getItem('fahmak_user_name') || 'Guest';
            const newName = prompt('Enter your new name:', currentName);
            if (newName && newName.trim() !== '') {
                localStorage.setItem('fahmak_user_name', newName.trim());
                setUserData(newName.trim(), localStorage.getItem('fahmak_user_avatar'));
            }
        });
    }

    if (avatarContainer && avatarUpload) {
        avatarContainer.addEventListener('click', () => avatarUpload.click());
        avatarUpload.addEventListener('change', function () {
            const file = this.files[0];
            if (file) {
                const reader = new FileReader();
                reader.onload = function (e) {
                    const dataUrl = e.target.result;
                    localStorage.setItem('fahmak_user_avatar', dataUrl);
                    if (avatarImg) avatarImg.src = dataUrl;
                };
                reader.readAsDataURL(file);
            }
        });
    }

    if (newChatBtn) {
        newChatBtn.addEventListener('click', createNewChat);
    }

    if (sendBtn) {
        sendBtn.addEventListener('click', sendMessage);
    }

    if (chatInput && sendBtn) {
        chatInput.addEventListener('keypress', (e) => { if (e.key === 'Enter') sendMessage(); });
    }

    chipBtns.forEach(chip => {
        chip.addEventListener('click', () => {
            if (chatInput) {
                chatInput.value = chip.textContent;
                chatInput.focus();
            }
        });
    });

    if (clearBtn) {
        clearBtn.addEventListener('click', () => {
            const currentChat = chats.find(c => c.id === currentChatId);
            if (currentChat) {
                currentChat.messages = [];
                saveChats();
                renderMessages();
                renderChatHistory();
            }
        });
    }

    if (downloadBtn) {
        downloadBtn.addEventListener('click', () => {
            const currentChat = chats.find(c => c.id === currentChatId);
            if (!currentChat || currentChat.messages.length === 0) return alert('No messages to download.');

            let textContent = `Chat Title: ${currentChat.title}\nDate: ${new Date().toLocaleDateString()}\n\n`;
            currentChat.messages.forEach(msg => {
                textContent += `[${msg.time}] ${msg.role === 'user' ? 'You' : 'Fahmak'}:\n${msg.text}\n\n`;
            });

            const blob = new Blob([textContent], { type: 'text/plain' });
            const url = URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = `Fahmak_Chat_${new Date().getTime()}.txt`;
            document.body.appendChild(a);
            a.click();
            document.body.removeChild(a);
            URL.revokeObjectURL(url);
        });
    }

    document.addEventListener('click', () => {
        document.querySelectorAll('.menu-dropdown').forEach(d => d.remove());
    });

    // --- INITIALIZATION ---
    const savedName = localStorage.getItem('fahmak_user_name');
    const savedAvatar = localStorage.getItem('fahmak_user_avatar');

    if (savedName) {
        setUserData(savedName, savedAvatar);
    } else {
        if (nameInput) nameInput.focus();
    }

    if (chats.length === 0) {
        createNewChat();
    }
});
