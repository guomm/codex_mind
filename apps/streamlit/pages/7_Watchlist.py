import streamlit as st


st.title("观察池")
st.caption("根据当前行情模式、资金风格和题材评分生成次日候选股。")

trade_date = st.date_input("交易日期")
st.table([{"交易日期": str(trade_date), "股票": "待生成", "题材": "待识别", "入池原因": "待解释", "风险标签": "待计算"}])
