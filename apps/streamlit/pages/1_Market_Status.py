import streamlit as st


st.title("市场状态")
st.caption("展示行情阶段、主导资金、炒作风格、主启动点和明日策略模式。")

trade_date = st.date_input("交易日期")

col1, col2, col3, col4 = st.columns(4)
col1.metric("行情阶段", "待诊断")
col2.metric("主导资金", "待诊断")
col3.metric("炒作风格", "待评分")
col4.metric("主启动点", "待识别")

st.subheader("诊断摘要")
st.write({"交易日期": str(trade_date), "行情阶段": None, "主导资金": None, "明日策略模式": None})
