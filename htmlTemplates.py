css = """
<style>
.chat-message {
    display: flex;
    align-items: flex-start;
    gap: 0.75rem;
    padding: 0.9rem 1rem;
    margin-bottom: 0.7rem;
    border-radius: 0.8rem;
}

.chat-message.user {
    background-color: #e8f1ff;
    border: 1px solid #c8ddff;
}

.chat-message.bot {
    background-color: #f3f4f6;
    border: 1px solid #e2e8f0;
}

.chat-message .avatar {
    width: 2rem;
    height: 2rem;
    border-radius: 999px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 700;
    font-size: 0.9rem;
    flex: 0 0 2rem;
}

.chat-message.user .avatar {
    background-color: #2b6cb0;
    color: #ffffff;
}

.chat-message.bot .avatar {
    background-color: #1f2937;
    color: #ffffff;
}

.chat-message .message {
    white-space: pre-wrap;
    line-height: 1.45;
    color: #111827;
}
</style>
"""

user_template = """
<div class="chat-message user">
    <div class="avatar">U</div>
    <div class="message">{{MSG}}</div>
</div>
"""

bot_template = """
<div class="chat-message bot">
    <div class="avatar">AI</div>
    <div class="message">{{MSG}}</div>
</div>
"""
