"""
抽签系统 - 主程序入口
功能：随机抽取名单，支持单次/批量抽取，抽中人员不可重复
"""

import streamlit as st
import os
import sys

current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

from utils.draw_logic import DrawSystem
from utils.data_manager import DataManager

st.set_page_config(
    page_title="随机抽签系统",
    page_icon="🎲",
    layout="wide",
    initial_sidebar_state="expanded"
)

if os.path.exists(os.path.join(current_dir, "assets", "style.css")):
    with open(os.path.join(current_dir, "assets", "style.css"), "r", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

if "draw_system" not in st.session_state:
    data_manager = DataManager()
    names = data_manager.load_names()
    st.session_state.draw_system = DrawSystem(names)

draw_system = st.session_state.draw_system
data_manager = DataManager()

st.title("🎲 随机抽签系统")
st.markdown("一键随机抽取，公平公正透明")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("📊 总人数", len(draw_system.all_names))

with col2:
    st.metric("🎯 剩余可抽", len(draw_system.remaining_names))

with col3:
    st.metric("✅ 已抽人数", len(draw_system.drawn_names))

progress = 0
if len(draw_system.all_names) > 0:
    progress = (len(draw_system.drawn_names) / len(draw_system.all_names)) * 100

st.progress(int(progress), text=f"抽签进度: {int(progress)}%")

st.subheader("🎯 开始抽签")
col1, col2 = st.columns([1, 2])

with col1:
    if st.button("🎲 单次抽取", use_container_width=True):
        if draw_system.has_remaining():
            result = draw_system.draw_single()
            st.session_state.last_result = result
            data_manager.save_drawn_names(draw_system.drawn_names)
        else:
            st.warning("⚠️ 所有人都已抽完！")

with col2:
    batch_count = st.slider("批量抽取人数", min_value=1, max_value=min(10, len(draw_system.remaining_names)), value=3)
    if st.button("📦 批量抽取", use_container_width=True):
        if draw_system.has_remaining():
            results = draw_system.draw_batch(batch_count)
            st.session_state.last_result = results
            data_manager.save_drawn_names(draw_system.drawn_names)
        else:
            st.warning("⚠️ 所有人都已抽完！")

if "last_result" in st.session_state and st.session_state.last_result:
    st.subheader("🎉 抽中结果")
    results = st.session_state.last_result
    if isinstance(results, list):
        for name in results:
            st.markdown(f"<div class='result-card'>🎊 {name}</div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div class='result-card'>🎊 {results}</div>", unsafe_allow_html=True)

st.subheader("📝 当前名单")
names_display = []
for name in draw_system.all_names:
    status = "✅ 已抽" if name in draw_system.drawn_names else "🔄 待抽"
    names_display.append({"姓名": name, "状态": status})

if names_display:
    st.dataframe(names_display, hide_index=True, use_container_width=True)
else:
    st.info("暂无名单，请在侧边栏添加！")

with st.sidebar:
    st.header("📋 名单管理")
    
    new_names = st.text_area("添加名单（每行一个）", height=150)
    if st.button("➕ 添加名单"):
        if new_names.strip():
            names_list = [n.strip() for n in new_names.split("\n") if n.strip()]
            draw_system.add_names(names_list)
            data_manager.save_names(draw_system.all_names)
            st.success(f"成功添加 {len(names_list)} 人！")
        else:
            st.warning("请输入名单！")
    
    uploaded_file = st.file_uploader("📁 上传名单文件 (.txt)", type="txt")
    if uploaded_file:
        content = uploaded_file.read().decode("utf-8")
        names_list = [n.strip() for n in content.split("\n") if n.strip()]
        draw_system.add_names(names_list)
        data_manager.save_names(draw_system.all_names)
        st.success(f"成功导入 {len(names_list)} 人！")
    
    st.divider()
    
    st.header("🔧 操作")
    if st.button("🔄 重置抽签池"):
        draw_system.reset_drawn()
        data_manager.save_drawn_names([])
        st.success("抽签池已重置！")
    
    if st.button("🗑️ 清空全部名单"):
        draw_system.clear_all()
        data_manager.save_names([])
        data_manager.save_drawn_names([])
        st.success("所有名单已清空！")
    
    if st.button("💾 保存名单"):
        data_manager.save_names(draw_system.all_names)
        st.success("名单已保存！")
    
    st.divider()
    
    st.header("📋 已抽名单")
    if draw_system.drawn_names:
        for name in draw_system.drawn_names:
            st.write(f"✅ {name}")
    else:
        st.write("暂无已抽人员")
