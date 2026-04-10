import streamlit as st


st.title("题材")
st.caption("展示题材强度、持续性、容量、高度、扩散和生命周期。")

trade_date = st.date_input("交易日期")
st.table([{"交易日期": str(trade_date), "题材": "待接入", "当日强度": None, "3日持续": None, "5日持续": None, "容量": None, "生命周期": "待确认"}])
