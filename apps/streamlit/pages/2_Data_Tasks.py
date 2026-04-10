import streamlit as st


st.title("数据任务")
st.caption("查看四个定时任务运行状态：15:39、16:39、17:39、18:00。")

tasks = [("15:39", "盘后基础任务", "fetch-after-close-base"), ("16:39", "短线情绪任务", "fetch-short-term-sentiment"), ("17:39", "晚间补全任务", "fetch-evening-supplement"), ("18:00", "诊断任务", "run-daily-diagnosis")]
st.table([{"时间": time, "任务": name, "状态": "待接入"} for time, name, command in tasks])

if st.button("手动刷新任务状态"):
    st.info("任务状态查询尚未接入数据库。")
