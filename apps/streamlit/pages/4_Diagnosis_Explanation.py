import streamlit as st


st.title("诊断解释")
st.caption("追溯每个结论命中的规则、输入指标、加减分、数据来源和规则集版本。")

trade_date = st.date_input("交易日期")
module = st.selectbox("模块", ["行情阶段", "主导资金", "炒作风格", "启动点", "题材", "观察池"])

st.table([{"交易日期": str(trade_date), "模块": module, "规则": "待接入", "输入指标": "待接入", "贡献分": "待接入"}])
