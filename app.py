import streamlit as st
import json
import os
from datetime import date

# 配置文件路径，用于存储你们俩的状态
DATA_FILE = "couple_state.json"

def load_data():
    """读取数据，并在新的一天自动重置"""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            data = json.load(f)
            # 检查日期，如果到了第二天，重置状态为 0
            if data.get("date") != str(date.today()):
                data = {"date": str(date.today()), "男生": 0, "女生": 0}
                save_data(data)
            return data
    else:
        # 如果是第一次运行，创建初始状态
        return {"date": str(date.today()), "男生": 0, "女生": 0}

def save_data(data):
    """保存最新的状态"""
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f)

# ================= 页面界面设计 =================
st.set_page_config(page_title="出门默契大考验", page_icon="❤️")
st.title("💖 我们的出门默契考验")

# 加载当天数据
data = load_data()

# 1. 选择身份 (为了区分是谁在按按钮)
me = st.radio("请选择你的身份：", ["男生", "女生"], horizontal=True)
partner = "女生" if me == "男生" else "男生"

st.divider()

# 2. 交互按钮
st.subheader("今天想出门约会吗？")
col1, col2 = st.columns(2)

with col1:
    if st.button("🙋‍♂️ 想出门 (按1)", use_container_width=True):
        data[me] = 1
        save_data(data)
        st.toast("选择已记录！") # 手机端底部小弹窗提示

with col2:
    if st.button("🏠 先宅着 (按0)", use_container_width=True):
        data[me] = 0
        save_data(data)
        st.toast("选择已记录！")

st.divider()

# 3. 核心逻辑：双盲判定展示
if data[me] == 1:
    if data[partner] == 1:
        # 两个人都按了 1！撒花庆祝！
        st.balloons()
        st.success(f"🎉 太棒了！{partner} 今天也想出门！\n\n**你们俩都按了 1，心有灵犀，快去准备吧！**")
    else:
        # 自己按了 1，对方还没按，或者对方按了 0
        st.warning("🤫 你的出门意愿已隐藏。正在等待对方的选择...")
else:
    # 自己没按 1，或者主动按了 0
    st.info("🍵 你今天还没表达出门意愿，或者选择了宅家。享受惬意时光吧~")

# 强制刷新按钮 (方便查看对方有没有更新)
if st.button("🔄 刷新查看最新结果"):
    st.rerun()