// 全局变量
let username = '用户' + Math.floor(Math.random() * 10000);
let messageCheckInterval = null;

// DOM元素
const videoPlayer = document.getElementById('videoPlayer');
const videoPlaceholder = document.getElementById('videoPlaceholder');
const playPauseBtn = document.getElementById('playPauseBtn');
const messageInput = document.getElementById('messageInput');
const sendBtn = document.getElementById('sendBtn');
const chatMessages = document.getElementById('chatMessages');
const faqSearchInput = document.getElementById('faqSearchInput');
const faqSearchBtn = document.getElementById('faqSearchBtn');
const faqSuggestions = document.getElementById('faqSuggestions');

// 视频播放器控制
videoPlaceholder.addEventListener('click', function() {
    videoPlaceholder.classList.add('hidden');
    videoPlayer.style.display = 'block';
    videoPlayer.play();
});

videoPlayer.addEventListener('click', function() {
    if (videoPlayer.paused) {
        videoPlayer.play();
        playPauseBtn.textContent = '⏸';
    } else {
        videoPlayer.pause();
        playPauseBtn.textContent = '▶';
    }
});

playPauseBtn.addEventListener('click', function() {
    if (videoPlayer.paused) {
        videoPlayer.play();
        playPauseBtn.textContent = '⏸';
    } else {
        videoPlayer.pause();
        playPauseBtn.textContent = '▶';
    }
});

document.getElementById('fullscreenBtn').addEventListener('click', function() {
    if (videoPlayer.requestFullscreen) {
        videoPlayer.requestFullscreen();
    } else if (videoPlayer.webkitRequestFullscreen) {
        videoPlayer.webkitRequestFullscreen();
    } else if (videoPlayer.msRequestFullscreen) {
        videoPlayer.msRequestFullscreen();
    }
});

// 消息发送功能
function sendMessage() {
    const message = messageInput.value.trim();
    if (!message) {
        return;
    }

    // 禁用发送按钮
    sendBtn.disabled = true;
    sendBtn.textContent = '发送中...';

    // 发送消息到服务器
    fetch('/api/send_message', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            username: username,
            message: message
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            messageInput.value = '';
            // 立即显示自己的消息
            addMessageToChat(data.message);
        } else {
            alert('发送失败: ' + (data.error || '未知错误'));
        }
    })
    .catch(error => {
        console.error('发送消息错误:', error);
        alert('发送消息时发生错误');
    })
    .finally(() => {
        sendBtn.disabled = false;
        sendBtn.textContent = '发送';
    });
}

// 发送按钮点击事件
sendBtn.addEventListener('click', sendMessage);

// 输入框回车键发送
messageInput.addEventListener('keypress', function(e) {
    if (e.key === 'Enter') {
        sendMessage();
    }
});

// 添加消息到聊天区域
function addMessageToChat(messageData) {
    // 检查消息是否已存在，避免重复添加
    const existingMsg = chatMessages.querySelector(`[data-id="${messageData.id}"]`);
    if (existingMsg) {
        return;
    }
    
    const messageDiv = document.createElement('div');
    messageDiv.className = 'chat-message';
    if (messageData.is_ai) {
        messageDiv.classList.add('ai-message');
    } else {
        messageDiv.classList.add('user-message');
    }
    messageDiv.setAttribute('data-id', messageData.id);
    
    // 生成头像字符（基于用户名）
    const avatarChar = getAvatarChar(messageData.username);
    
    messageDiv.innerHTML = `
        <div class="message-avatar ${messageData.is_ai ? 'ai-avatar' : ''}">${avatarChar}</div>
        <div class="message-content">
            <div class="message-header">
                <span class="message-username ${messageData.is_ai ? 'ai-username' : ''}">${escapeHtml(messageData.username)}</span>
                <span class="message-timestamp">${messageData.timestamp}</span>
            </div>
            <div class="message-text">${escapeHtml(messageData.message)}</div>
        </div>
    `;
    
    chatMessages.appendChild(messageDiv);
    // 滚动到底部
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// HTML转义函数，防止XSS攻击
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

// 根据用户名生成头像字符
function getAvatarChar(username) {
    if (username === 'AI助教') {
        return 'AI';
    }
    if (username && username.length > 0) {
        return username.charAt(0).toUpperCase();
    }
    return 'U';
}

// 获取消息列表
function fetchMessages() {
    fetch('/api/get_messages')
        .then(response => response.json())
        .then(data => {
            if (data.messages) {
                // 获取当前显示的消息ID
                const existingIds = new Set(
                    Array.from(chatMessages.children).map(el => el.getAttribute('data-id'))
                );
                
                // 只添加新消息
                data.messages.forEach(msg => {
                    if (!existingIds.has(msg.id)) {
                        addMessageToChat(msg);
                    }
                });
            }
        })
        .catch(error => {
            console.error('获取消息错误:', error);
        });
}

// 页面加载时获取历史消息
window.addEventListener('load', function() {
    fetchMessages();
    // 每2秒轮询一次新消息
    messageCheckInterval = setInterval(fetchMessages, 2000);
});

// 页面卸载时清理定时器
window.addEventListener('beforeunload', function() {
    if (messageCheckInterval) {
        clearInterval(messageCheckInterval);
    }
});

// FAQ搜索功能
function searchFAQ() {
    const keyword = faqSearchInput.value.trim();
    if (!keyword) {
        faqSuggestions.classList.remove('show');
        return;
    }

    // 显示加载状态
    faqSuggestions.innerHTML = '<div style="padding: 10px; text-align: center; color: #999;">搜索中...</div>';
    faqSuggestions.classList.add('show');

    // 发送搜索请求
    fetch('/api/search_faq', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ keyword: keyword })
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            if (data.found) {
                // 找到匹配的FAQ，显示答案
                displayFAQResult(data.question, data.answer);
            } else {
                // 没有找到，显示建议
                displayFAQSuggestions(data.suggestions || []);
            }
        } else {
            faqSuggestions.innerHTML = '<div style="padding: 10px; color: #e74c3c;">搜索失败，请稍后再试</div>';
        }
    })
    .catch(error => {
        console.error('搜索FAQ错误:', error);
        faqSuggestions.innerHTML = '<div style="padding: 10px; color: #e74c3c;">搜索出错，请稍后再试</div>';
    });
}

// 显示FAQ搜索结果
function displayFAQResult(question, answer) {
    const resultHTML = `
        <div class="faq-result">
            <div class="faq-result-question">${escapeHtml(question)}</div>
            <div class="faq-result-answer">${escapeHtml(answer)}</div>
        </div>
        <div style="padding: 8px 0; text-align: center;">
            <button class="faq-use-btn" onclick="useFAQAnswer('${escapeHtml(question).replace(/'/g, "\\'")}')">使用此答案</button>
        </div>
    `;
    faqSuggestions.innerHTML = resultHTML;
}

// 显示FAQ建议
function displayFAQSuggestions(suggestions) {
    if (suggestions.length === 0) {
        faqSuggestions.innerHTML = '<div style="padding: 10px; text-align: center; color: #999;">未找到相关问题，试试其他关键词</div>';
        return;
    }

    let suggestionsHTML = '<div style="padding: 5px 0; font-size: 12px; color: #666; margin-bottom: 8px;">相关问题：</div>';
    
    suggestions.forEach(suggestion => {
        const keywordsHTML = suggestion.keywords.map(k => 
            `<span class="faq-keyword-tag">${escapeHtml(k)}</span>`
        ).join('');
        
        suggestionsHTML += `
            <div class="faq-suggestion-item" onclick="selectFAQ('${escapeHtml(suggestion.question).replace(/'/g, "\\'")}')">
                <div class="faq-suggestion-question">${escapeHtml(suggestion.question)}</div>
                <div class="faq-suggestion-keywords">${keywordsHTML}</div>
            </div>
        `;
    });
    
    faqSuggestions.innerHTML = suggestionsHTML;
}

// 选择FAQ建议
function selectFAQ(question) {
    faqSearchInput.value = question;
    searchFAQ();
}

// 使用FAQ答案
function useFAQAnswer(question) {
    // 将问题填入输入框
    messageInput.value = question;
    // 自动发送消息
    sendMessage();
    // 清空搜索框并隐藏建议
    faqSearchInput.value = '';
    faqSuggestions.classList.remove('show');
    // 聚焦到消息输入框
    messageInput.focus();
}

// 搜索按钮点击事件
faqSearchBtn.addEventListener('click', searchFAQ);

// 搜索输入框回车事件
faqSearchInput.addEventListener('keypress', function(e) {
    if (e.key === 'Enter') {
        searchFAQ();
    }
});

// 点击搜索框外部时隐藏建议
let faqSearchContainer = null;
window.addEventListener('load', function() {
    faqSearchContainer = document.querySelector('.faq-search-container');
    document.addEventListener('click', function(e) {
        if (faqSearchContainer && !faqSearchContainer.contains(e.target)) {
            faqSuggestions.classList.remove('show');
        }
    });
});
