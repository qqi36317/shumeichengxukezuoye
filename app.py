import streamlit as st
import os
import time
import dashscope
import random # 用来模拟一些变动的数据

# 假如 core 文件夹里没这些文件，为了防止报错，我们用 try-except 包裹一下
try:
    from core.ppt_generator import generate_ppt_file
    from core.video_engine import ppt_to_video_process
    from core.quiz_engine import generate_quiz_data
    has_core = True
except ImportError:
    has_core = False

# --- 1. 基础配置 ---
st.set_page_config(page_title="AI 全能教学系统", layout="wide", page_icon="🎓")

st.markdown("""
<style>
    .main-header {text-align: center; color: #4A90E2; margin-bottom: 30px;}
    .stButton>button {width: 100%; background-color: #4A90E2; color: white; border-radius: 8px;}
    .live-badge {background-color: #FF4B4B; color: white; padding: 2px 8px; border-radius: 4px; font-size: 12px; font-weight: bold;}
    .metric-card {background-color: #f0f2f6; padding: 15px; border-radius: 10px; border-left: 5px solid #4A90E2;}
</style>
""", unsafe_allow_html=True)

# --- 2. 准备数据 ---
FAQ_DATABASE = [
    {'keywords': ['作业', '提交'], 'question': '作业在哪里提交？', 'answer': '作业提交方式：进入"我的课程" -> "作业"模块 -> 上传文件。'},
    {'keywords': ['成绩', '分数'], 'question': '如何查看我的成绩？', 'answer': '查看成绩方法：进入"我的课程" -> "成绩"标签。'},
    {'keywords': ['直播', '回放'], 'question': '直播有回放吗？', 'answer': '有的，直播结束后1小时内会自动生成回放视频。'},
]

LIVE_COURSES = {
    "Python 基础入门 (正在直播)": {"teacher": "张老师", "viewers": 1205, "desc": "零基础通过 Python 进入编程世界"},
    "数据分析实战 (回放)": {"teacher": "李教授", "viewers": 890, "desc": "使用 Pandas 处理真实商业数据"},
}

def search_faq(user_message):
    for faq in FAQ_DATABASE:
        for keyword in faq['keywords']:
            if keyword in user_message:
                return True, faq['answer']
    return False, None

# --- 3. 侧边栏设置 ---
with st.sidebar:
    st.header("⚙️ AI 大脑设置")
    provider = st.selectbox("选择 AI 服务商", ["阿里云 (通义千问)", "OpenAI", "豆包"])
    api_key = st.text_input("API Key (密钥)", type="password")
    if provider == "阿里云 (通义千问)" and not api_key:
        api_key = "sk-e78961bbe5ca44b6a472defca6646e9c"
        st.caption("✅ 已自动填入测试密钥")
    model_name = "qwen-plus" if provider == "阿里云 (通义千问)" else "gpt-3.5-turbo"

# --- 4. 主界面 (现在有 7 个房间了！) ---
# 新增了 "📊 学习数据"
tab_home, tab_live, tab_data, tab1, tab2, tab3, tab4 = st.tabs([
    "🏠 课程主页", "🔴 直播授课", "📊 学习数据", "📄 生成PPT", "🎬 生成视频", "📝 智能测验", "👵 AI助教"
])

# === 房间0: 课程主页 ===
with tab_home:
    try:
        st.image("media/Desktop - 2.png", use_container_width=True)
    except:
        st.info("🖼️ 提示：把背景图放在 media 文件夹里会更好看哦！")
    st.title("开启您的在线学习之旅 🚀")
    st.divider()
    c1, c2, c3 = st.columns(3)
    c1.info("🐍 Python 编程入门\n\n¥ 299"); c1.button("报名 Python")
    c2.success("🌐 Web 全栈开发\n\n¥ 499"); c2.button("报名 Web")
    c3.warning("📊 数据科学基础\n\n¥ 399"); c3.button("报名 数据科学")

# === 房间NEW: 学习数据分析 (这是您这次要加的功能！) ===
with tab_data:
    st.subheader("📈 您的学习成长档案")
    
    # 模拟 data.js 里的数据
    col_stat1, col_stat2, col_stat3 = st.columns(3)
    with col_stat1:
        st.metric(label="累计学习时长", value="32 小时", delta="本周 +2.5h")
    with col_stat2:
        st.metric(label="课程完成度", value="68%", delta="击败了 85% 的学员")
    with col_stat3:
        st.metric(label="获得证书", value="2 张")

    st.divider()

    # 1. 学习进度条 (模仿 index.html 里的 progress-bar)
    st.markdown("#### 📚 当前课程进度")
    st.caption("Python 基础入门 - 第 3 章：函数与模块")
    st.progress(68) # 这里的 68 就是 68% 的意思
    
    st.divider()

    # 2. 测验成绩图表 (模仿 data.js 里的 quizScores)
    st.markdown("#### 📝 测验成绩走势")
    # 这里我们用一个简单的柱状图来展示
    chart_data = {
        "第一章: 变量": 95,
        "第二章: 循环": 88,
        "第三章: 函数": 76,
        "第四章: 类": 92
    }
    st.bar_chart(chart_data)
    st.caption("💡 提示：第三章分数较低，建议找 AI 助教复习一下哦！")

# === 房间: 直播授课 ===
with tab_live:
    col_video, col_chat = st.columns([2, 1])
    with col_video:
        selected_course = st.selectbox("📺 选择直播频道", list(LIVE_COURSES.keys()))
        course_info = LIVE_COURSES[selected_course]
        st.markdown(f"### {selected_course}")
        st.markdown(f"<span class='live-badge'>LIVE</span> 👁️ {course_info['viewers']} 人观看", unsafe_allow_html=True)
        if os.path.exists("media/video.mp4"):
            st.video("media/video.mp4")
        else:
            st.markdown("""<div style="background-color:black; height:400px; color:white; display:flex; justify-content:center; align-items:center; border-radius:10px;"><h3>▶️ 模拟直播画面</h3></div>""", unsafe_allow_html=True)
    with col_chat:
        st.markdown("### 💬 互动区")
        st.text("系统: 欢迎 奶奶 进入直播间！")
        st.chat_input("发条弹幕...")

# === 房间: PPT 生成 ===
with tab1:
    st.subheader("📄 一键生成 AI PPT")
    user_input = st.text_area("输入教案文本", height=100)
    if st.button("生成 PPT"):
        if has_core: st.info("AI 正在生成...")
        else: st.warning("演示模式：核心文件未配置")

# === 房间: 视频生成 ===
with tab2:
    st.subheader("🎬 PPT 一键转视频")
    st.file_uploader("上传 PPT", type=['pptx'])
    if st.button("生成视频"): st.info("演示模式：视频渲染中...")

# === 房间: 智能测验 ===
with tab3:
    st.subheader("📝 AI 智能出题")
    if st.button("开始出题"):
        st.success("题目已生成！")
        st.radio("1. Python 是什么？", ["蛇", "编程语言", "一种食物"])

# === 房间: AI 助教 ===
with tab4:
    st.subheader("👵 您的专属 AI 助教")
    if "messages" not in st.session_state: st.session_state.messages = []
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]): st.write(msg["content"])
    
    if prompt := st.chat_input("作业怎么交？"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"): st.write(prompt)
        with st.chat_message("assistant"):
            found, faq_ans = search_faq(prompt)
            if found: response = f"【FAQ】{faq_ans}"
            else:
                try:
                    if api_key:
                        dashscope.api_key = api_key
                        resp = dashscope.Generation.call(model=model_name, messages=[{'role': 'user', 'content': prompt}], result_format='message')
                        response = resp.output.choices[0].message.content if resp.status_code==200 else "连接失败"
                    else: response = "请填写 API Key"
                except: response = "发生错误"
            st.write(response)
            st.session_state.messages.append({"role": "assistant", "content": response})