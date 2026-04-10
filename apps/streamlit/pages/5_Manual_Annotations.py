import streamlit as st


st.title("人工标注")
st.caption("维护龙头、前龙头、题材生命周期、主线确认和个股辨识度。")

annotation_type = st.selectbox("标注类型", ["市场龙头", "前龙头", "龙头结束", "题材主线", "题材生命周期", "个股辨识度", "特殊事件"])
trade_date = st.date_input("交易日期")
object_key = st.text_input("关联对象", placeholder="股票代码、题材名称或市场")
annotation_value = st.text_area("标注值")
confidence = st.slider("置信度", min_value=0, max_value=100, value=80)
notes = st.text_area("备注")

if st.button("保存标注"):
    st.success({"交易日期": str(trade_date), "标注类型": annotation_type, "关联对象": object_key, "标注值": annotation_value, "置信度": confidence, "备注": notes})
