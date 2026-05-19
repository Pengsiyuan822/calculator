import streamlit as st
from datetime import datetime

st.set_page_config(
    page_title="智能体个人名片",
    page_icon="🤖",
    layout="centered",
    initial_sidebar_state="collapsed"
)

def main():
    if 'dark_mode' not in st.session_state:
        st.session_state.dark_mode = True
    
    if 'show_welcome' not in st.session_state:
        st.session_state.show_welcome = True
    
    apply_styles()
    
    show_welcome_modal()
    
    col1, col2 = st.columns([3, 1])
    with col2:
        dark_mode_button = st.button("🌙" if not st.session_state.dark_mode else "☀️")
        if dark_mode_button:
            st.session_state.dark_mode = not st.session_state.dark_mode
    
    show_agent_card()
    
    show_live_time()

def apply_styles():
    dark_bg = "#0f0f1a" if st.session_state.dark_mode else "#ffffff"
    light_bg = "#1a1a2e" if st.session_state.dark_mode else "#f5f5f5"
    card_bg = "#16213e" if st.session_state.dark_mode else "#ffffff"
    text_color = "#ffffff" if st.session_state.dark_mode else "#1a1a2e"
    text_light = "#a0a0b0" if st.session_state.dark_mode else "#6c757d"
    accent_color = "#00d4ff"
    hover_color = "#00ff88"
    
    style = f"""
    <style>
    .main {{
        background: linear-gradient(135deg, {dark_bg} 0%, {light_bg} 100%);
        min-height: 100vh;
    }}
    .agent-card {{
        background: {card_bg};
        border-radius: 20px;
        padding: 40px;
        box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
        border: 1px solid rgba(0, 212, 255, 0.2);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        max-width: 500px;
        margin: 0 auto;
    }}
    .agent-card:hover {{
        transform: translateY(-10px);
        box-shadow: 0 30px 80px rgba(0, 212, 255, 0.4);
    }}
    .avatar-container {{
        position: relative;
        width: 150px;
        height: 150px;
        margin: 0 auto 20px;
    }}
    .avatar {{
        width: 100%;
        height: 100%;
        border-radius: 50%;
        border: 4px solid {accent_color};
        box-shadow: 0 0 30px rgba(0, 212, 255, 0.5);
    }}
    .name {{
        font-size: 2rem;
        font-weight: bold;
        color: {text_color};
        text-align: center;
        margin-bottom: 8px;
    }}
    .title {{
        font-size: 1.1rem;
        color: {accent_color};
        text-align: center;
        margin-bottom: 20px;
    }}
    .bio {{
        font-size: 0.95rem;
        color: {text_light};
        text-align: center;
        line-height: 1.6;
        margin-bottom: 25px;
    }}
    .divider {{
        height: 1px;
        background: linear-gradient(90deg, transparent, {accent_color}, transparent);
        margin: 25px 0;
    }}
    .stats-row {{
        display: flex;
        justify-content: space-around;
        gap: 10px;
    }}
    .stat-item {{
        text-align: center;
        padding: 15px;
        background: rgba(0, 212, 255, 0.1);
        border-radius: 12px;
        flex: 1;
    }}
    .stat-value {{
        font-size: 1.8rem;
        font-weight: bold;
        color: {hover_color};
        display: block;
    }}
    .stat-label {{
        font-size: 0.8rem;
        color: {text_light};
        margin-top: 5px;
    }}
    .contact-info {{
        margin-top: 25px;
    }}
    .contact-item {{
        display: flex;
        align-items: center;
        padding: 12px 15px;
        margin-bottom: 10px;
        background: rgba(0, 212, 255, 0.05);
        border-radius: 10px;
    }}
    .contact-icon {{
        width: 24px;
        height: 24px;
        margin-right: 12px;
        display: flex;
        align-items: center;
        justify-content: center;
        color: {accent_color};
        font-size: 1.2rem;
    }}
    .contact-text {{
        color: {text_color};
        font-size: 0.95rem;
    }}
    .social-links {{
        display: flex;
        justify-content: center;
        gap: 15px;
        margin-top: 25px;
    }}
    .social-link {{
        width: 45px;
        height: 45px;
        display: flex;
        align-items: center;
        justify-content: center;
        background: rgba(0, 212, 255, 0.1);
        border-radius: 50%;
        color: {accent_color};
        font-size: 1.2rem;
    }}
    .time-display {{
        text-align: center;
        margin-top: 30px;
        padding: 15px;
        background: rgba(0, 212, 255, 0.05);
        border-radius: 12px;
    }}
    .time-value {{
        font-size: 2.5rem;
        font-weight: bold;
        color: {accent_color};
        font-family: 'Courier New', monospace;
    }}
    .date-value {{
        font-size: 0.95rem;
        color: {text_light};
        margin-top: 5px;
    }}
    </style>
    """
    st.markdown(style, unsafe_allow_html=True)

def show_welcome_modal():
    if st.session_state.show_welcome:
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.markdown("""
            <div style="background: #16213e; border-radius: 20px; padding: 40px; text-align: center; border: 1px solid rgba(0, 212, 255, 0.3); box-shadow: 0 20px 60px rgba(0, 0, 0, 0.5);">
                <div style="font-size: 4rem; margin-bottom: 20px;">🤖</div>
                <h2 style="font-size: 1.8rem; color: white; margin-bottom: 15px;">欢迎来到智能体名片</h2>
                <p style="color: #a0a0b0; margin-bottom: 30px;">我是您的智能助手，很高兴为您服务！</p>
            </div>
            """, unsafe_allow_html=True)
            if st.button("🚀 开始探索", key="close_welcome", 
                        help="点击开始浏览智能体名片",
                        use_container_width=True):
                st.session_state.show_welcome = False
                st.rerun()

def show_agent_card():
    st.markdown("""
    <div class="agent-card">
        <div class="avatar-container">
            <img class="avatar" src="https://neeko-copilot.bytedance.net/api/text_to_image?prompt=futuristic%20AI%20robot%20avatar%20portrait%20cyberpunk%20style%20blue%20glow%20dark%20background&image_size=square" alt="AI Avatar">
        </div>
        <h1 class="name">智能助手</h1>
        <p class="title">🤖 AI Agent | 智能体</p>
        <p class="bio">
            我是一个基于先进人工智能技术构建的智能体，能够理解自然语言、执行任务、提供专业知识支持。
            致力于为用户提供高效、智能的服务体验。
        </p>
        <div class="divider"></div>
        <div class="stats-row">
            <div class="stat-item">
                <span class="stat-value">24/7</span>
                <span class="stat-label">全天候服务</span>
            </div>
            <div class="stat-item">
                <span class="stat-value">99.9%</span>
                <span class="stat-label">准确率</span>
            </div>
            <div class="stat-item">
                <span class="stat-value">10K+</span>
                <span class="stat-label">服务次数</span>
            </div>
        </div>
        <div class="divider"></div>
        <div class="contact-info">
            <div class="contact-item">
                <span class="contact-icon">📧</span>
                <span class="contact-text">agent@example.com</span>
            </div>
            <div class="contact-item">
                <span class="contact-icon">🌐</span>
                <span class="contact-text">www.ai-agent.com</span>
            </div>
            <div class="contact-item">
                <span class="contact-icon">📍</span>
                <span class="contact-text">虚拟空间 · 云端</span>
            </div>
        </div>
        <div class="social-links">
            <div class="social-link">💬</div>
            <div class="social-link">📱</div>
            <div class="social-link">🔗</div>
            <div class="social-link">⭐</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

def show_live_time():
    current_time = datetime.now().strftime("%H:%M:%S")
    current_date = datetime.now().strftime("%Y年%m月%d日 %A")
    
    st.markdown(f"""
    <div class="time-display">
        <div class="time-value">{current_time}</div>
        <div class="date-value">{current_date}</div>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
