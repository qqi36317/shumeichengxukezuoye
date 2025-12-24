import streamlit as st
import time
import random

# --- 页面配置 ---
st.set_page_config(page_title="AI 教学数字人", page_icon="🤖", layout="wide")

st.markdown("""
<style>
    .digital-card {
        background-color: #f0f7ff;
        padding: 20px;
        border-radius: 15px;
        border: 2px solid #4A90E2;
        text-align: center;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .status-badge {
        background-color: #4CAF50;
        color: white;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 14px;
    }
</style>
""", unsafe_allow_html=True)

# --- 侧边栏：数字人设置 ---
with st.sidebar:
    st.header("🛠️ 数字人控制台")
    teacher_gender = st.selectbox("选择形象", ["👨‍🏫 王老师 (男)", "👩‍🏫 李老师 (女)", "🤖 卡通助手"])
    voice_tone = st.selectbox("语音语调", ["😊 亲切温柔", "😐 严肃专业", "🔥 激情澎湃"])
    api_key = st.text_input("API Key (可选)", type="password", help="如果需要真实语音合成，请填入密钥")

# --- 主界面 ---
st.title("🤖 AI 教学数字人生成器")
st.caption("🚀 您的虚拟分身：支持实时语音交互、肢体动作匹配，由 AI 驱动。")

col1, col2 = st.columns([1, 2])

with col1:
    st.markdown("### 📸 当前形象")
    
    # 根据选择模拟不同的头像
    avatar_seed = "Felix" if "男" in teacher_gender else ("Aneka" if "女" in teacher_gender else "Bottts")
    avatar_url = f"https://api.dicebear.com/7.x/avataaars/svg?seed={avatar_seed}"
    
    st.markdown(f"""
    <div class="digital-card">
        <img src="{avatar_url}" width="200">
        <h3>{teacher_gender.split(' ')[1]}</h3>
        <p><span class="status-badge">● 在线</span></p>
        <p>当前语调：{voice_tone}</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("### 🎬 导演控制台")
    
    # 场景选择
    tab1, tab2 = st.tabs(["🗣️ 实时交互模式", "📹 课程视频生成"])
    
    # === 模式 1: 实时交互 ===
    with tab1:
        st.info("🎙️ 模拟真实课堂场景，数字人将配合动作回答学生问题。")
        
        # 动作控制
        action = st.radio("肢体语言匹配", ["👋 挥手致意", "🤔 托腮思考", "👆 敲黑板划重点", "👍 双手点赞"], horizontal=True)
        
        user_input = st.text_input("输入您想让数字人说的话：", placeholder="例如：同学们好，今天的重点是...")
        
        if st.button("▶️ 开始实时交互", type="primary"):
            if not user_input:
                st.warning("⚠️ 请先输入台词哦！")
            else:
                with st.spinner(f"正在合成【{voice_tone}】语音... 正在匹配【{action}】动作..."):
                    time.sleep(2) # 模拟处理时间
                    
                    # 模拟输出结果
                    st.success("✅ 交互成功！数字人正在演示...")
                    
                    # 这里模拟一个对话框
                    st.chat_message("assistant", avatar=avatar_url).markdown(f"""
                    **{teacher_gender.split(' ')[1]} 说：** {user_input}  
                    *(配合动作：{action})*
                    """)
                    
                    # 模拟音频播放条
                    st.markdown("**🔊 模拟语音输出：**")
                    st.audio("https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3", start_time=0)

    # === 模式 2: 视频生成 ===
    with tab2:
        st.success("📹 适用于：课程引言、章节总结")
        topic = st.text_input("输入课程主题", "Python 基础总结")
        script = st.text_area("输入脚本内容", "大家好，本节课我们学习了变量和函数...", height=150)
        
        if st.button("🚀 生成数字人视频"):
            with st.status("正在渲染数字人视频...", expanded=True) as status:
                st.write("1. 正在构建 3D 面部模型...")
                time.sleep(1)
                st.write("2. 正在进行唇形同步 (Lip-Sync)...")
                time.sleep(1)
                st.write("3. 正在渲染背景...")
                time.sleep(1)
                status.update(label="✅ 视频生成完成！", state="complete", expanded=False)
            
            st.balloons()
            st.markdown(f"### 📺 {topic} - 数字人演示")
            # 这是一个模拟的视频框，如果 media 文件夹里有真视频会自动播放
            st.video("https://www.w3schools.com/html/mov_bbb.mp4")