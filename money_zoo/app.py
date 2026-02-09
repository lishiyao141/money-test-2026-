import streamlit as st
import time

# --- 1. 页面配置 ---
st.set_page_config(
    page_title="2026 本命搞钱神兽测试",
    page_icon="💰",
    layout="mobile" # 强制手机端优化布局
)

# --- 2. 沉浸式 CSS (黑金风格) ---
st.markdown("""
<style>
    .stApp {
        background-color: #000000;
        color: #FFD700; 
        font-family: 'Helvetica Neue', sans-serif;
    }
    /* 题目卡片 */
    .question-card {
        background: linear-gradient(145deg, #1a1a1a, #222);
        padding: 20px;
        border-radius: 15px;
        border: 1px solid #333;
        box-shadow: 0 4px 15px rgba(0,0,0,0.5);
        margin-bottom: 25px;
    }
    /* 选项按钮美化 */
    .stButton>button {
        width: 100%;
        background-color: #333;
        color: #fff;
        border: 1px solid #555;
        border-radius: 10px;
        padding: 15px;
        font-size: 16px;
        transition: all 0.3s;
    }
    .stButton>button:hover {
        background-color: #FFD700;
        color: #000;
        border-color: #FFD700;
        transform: scale(1.02);
    }
    /* 结果页大标题 */
    .beast-title {
        font-size: 36px;
        font-weight: 800;
        background: -webkit-linear-gradient(#FFD700, #FDB931);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 10px;
    }
    /* 模糊剧透区 */
    .spoiler-box {
        background: #222;
        padding: 15px;
        border-radius: 8px;
        border-left: 4px solid #FF4B4B;
        margin-top: 20px;
    }
    .blur-text {
        color: transparent;
        text-shadow: 0 0 10px rgba(255,215,0,0.7);
        user-select: none;
    }
</style>
""", unsafe_allow_html=True)

# --- 3. 状态初始化 ---
if 'q_index' not in st.session_state:
    st.session_state.q_index = 0
    st.session_state.scores = {"PiXiu": 0, "TaoTie": 0, "JinChan": 0, "XuanWu": 0} 
    # 貔貅(存钱/稳健), 饕餮(贪婪/激进), 金蟾(偏财/运气), 玄武(防守/智慧)

# --- 4. 搞钱神兽题库 (6道精准打击) ---
questions = [
    {
        "q": "Q1. 假如天上真的掉馅饼，你觉得会掉在哪里？",
        "options": [
            {"txt": "掉在我精心设计的陷阱里", "type": "XuanWu"}, # 谋略
            {"txt": "直接砸我头上，这就是命", "type": "JinChan"}, # 运气
            {"txt": "掉在别人争抢最激烈的地方，我去抢", "type": "TaoTie"}, # 掠夺
            {"txt": "我不信天上掉馅饼，只信落袋为安", "type": "PiXiu"} # 稳健
        ]
    },
    {
        "q": "Q2. 朋友拉你入伙一个“高风险暴利”项目，你的第一反应？",
        "options": [
            {"txt": "本金安全吗？不安全绝对不碰", "type": "PiXiu"},
            {"txt": "梭哈！赢了会所嫩模，输了下海干活", "type": "TaoTie"},
            {"txt": "先算一卦，或者凭直觉决定", "type": "JinChan"},
            {"txt": "只要我看懂了底层逻辑，我就敢投", "type": "XuanWu"}
        ]
    },
    {
        "q": "Q3. 你觉得2026年赚钱最重要的是什么？",
        "options": [
            {"txt": "信息差 (我知道而你不知道)", "type": "XuanWu"},
            {"txt": "野心 (敢想敢干)", "type": "TaoTie"},
            {"txt": "圈子 (贵人相助)", "type": "JinChan"},
            {"txt": "复利 (积少成多)", "type": "PiXiu"}
        ]
    },
    {
        "q": "Q4. 看到账户余额数字变少，你的心态？",
        "options": [
            {"txt": "极度焦虑，必须马上赚回来", "type": "PiXiu"},
            {"txt": "无所谓，千金散尽还复来", "type": "TaoTie"},
            {"txt": "冷静复盘，看哪里出了问题", "type": "XuanWu"},
            {"txt": "这周运势不好，躺平几天", "type": "JinChan"}
        ]
    },
    {
        "q": "Q5. 选一个你的神兽“捕食”场景：",
        "options": [
            {"txt": "张开大嘴，吞噬四方万物", "type": "TaoTie"},
            {"txt": "静静趴着，等猎物自己送上门", "type": "JinChan"},
            {"txt": "只进不出，把宝贝藏在肚子里", "type": "PiXiu"},
            {"txt": "织好一张大网，坐镇中央", "type": "XuanWu"}
        ]
    },
    {
        "q": "Q6. (终极题) 如果你有1000万，你会怎么分配？",
        "options": [
            {"txt": "买房、买黄金，锁死财富", "type": "PiXiu"},
            {"txt": "全仓干进股市/币圈，博1个亿", "type": "TaoTie"},
            {"txt": "投资自己，或者做点小生意", "type": "XuanWu"},
            {"txt": "先花一半享受生活，剩下的随缘", "type": "JinChan"}
        ]
    }
]

# --- 5. 逻辑控制 ---
total_q = len(questions)
current_idx = st.session_state.q_index

# 标题区
st.markdown("<h2 style='text-align: center;'>🔮 2026 本命搞钱神兽测试</h2>", unsafe_allow_html=True)
st.markdown(f"<p style='text-align: center; color: #888;'>进度: {current_idx + 1} / {total_q}</p>", unsafe_allow_html=True)
st.progress((current_idx) / total_q)

# --- 答题阶段 ---
if current_idx < total_q:
    q_data = questions[current_idx]
    
    st.markdown(f"""
    <div class="question-card">
        <h3 style="color:#FFF;">{q_data['q']}</h3>
    </div>
    """, unsafe_allow_html=True)

    for opt in q_data['options']:
        if st.button(opt['txt']):
            st.session_state.scores[opt['type']] += 1
            st.session_state.q_index += 1
            st.rerun()

# --- 结果阶段 (高潮部分) ---
else:
    with st.spinner("正在召唤上古神兽...解析你的财库..."):
        time.sleep(1.5)
    
    st.balloons()
    
    # 算出得分最高的神兽
    scores = st.session_state.scores
    beast_type = max(scores, key=scores.get)
    
    # 神兽数据库
    beast_data = {
        "PiXiu": {
            "name": "🐲 镇财貔貅 (只进不出)",
            "desc": "你是天生的守财奴（褒义）！在这个动荡的时代，你的稳健就是最大的赢面。你适合存量博弈，不适合赌博。",
            "money_way": "定投、储蓄、不动产、硬通货。",
            "risk": "容易因为过于保守，错过风口上的猪。"
        },
        "TaoTie": {
            "name": "🦁 吞天饕餮 (野心吞噬)",
            "desc": "你的搞钱欲望极其强烈，甚至让人害怕。你为了目标可以不择手段。2026是你的爆发年，要么暴富，要么爆仓。",
            "money_way": "创业、高杠杆投资、销售冠军。",
            "risk": "欲望太大，容易被杀猪盘盯上。"
        },
        "JinChan": {
            "name": "🐸 招财金蟾 (天降鸿运)",
            "desc": "你就是那个“运气逼人”的锦鲤。你不需要太努力，只需要在正确的时间出现在正确的地方。你的直觉比数据准。",
            "money_way": "彩票、短线交易、网红经济、副业。",
            "risk": "来得快去得也快，容易挥霍无度。"
        },
        "XuanWu": {
            "name": "🐢 灵蛇玄武 (运筹帷幄)",
            "desc": "你是靠脑子赚钱的高手。你看得懂局，也是最能沉得住气的猎人。你不急于一时，而是在织一张大网。",
            "money_way": "做局、咨询顾问、知识付费、中介。",
            "risk": "想得太多，做得太少，容易错失良机。"
        }
    }
    
    res = beast_data[beast_type]
    
    # --- 结果展示卡片 ---
    st.markdown(f"""
    <div style="text-align: center; padding: 20px;">
        <div class="beast-title">{res['name']}</div>
        <p style="font-size: 18px; color: #ddd;">{res['desc']}</p>
    </div>
    
    <div class="question-card">
        <h4 style="color: #FFD700;">💰 2026 你的搞钱路子：</h4>
        <p>{res['money_way']}</p>
        <hr style="border-color: #444;">
        <h4 style="color: #FF4B4B;">⚠️ 你的致命破财点：</h4>
        <p>{res['risk']}</p>
    </div>
    
    <div class="spoiler-box">
        <h4 style="color: #FFD700;">🤫 天机不可泄露：</h4>
        <p>星盘显示，<strong>5月份</strong>你会遇到一个让你心动的机会，但那是陷阱还是馅饼？</p>
        <p class="blur-text">这里写着具体的避坑指南和开运颜色，只有扫码才能看到...</p>
        <p style="font-size: 12px; color: #aaa; margin-top: 5px;">(🔒 完整版报告需解锁)</p>
    </div>
    """, unsafe_allow_html=True)
    
    # --- 引流操作区 ---
    st.write("")
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.info("👇 **如何获取【2026神兽护身符】壁纸？**")
        st.write("1. 长按/扫描右侧二维码")
        st.code(f"备注暗号：{res['name'].split()[1]}", language="text")
        st.write("2. 我会直接把高清壁纸 + 完整搞钱指南发你！")
        
    with col2:
        try:
            st.image("qr.png", caption="扫码加好友", use_column_width=True)
        except:
            st.error("请上传 qr.png")
            
    # 重测按钮
    if st.button("🔄 不准？再测一次"):
        st.session_state.q_index = 0
        st.session_state.scores = {"PiXiu": 0, "TaoTie": 0, "JinChan": 0, "XuanWu": 0} 
        st.rerun()