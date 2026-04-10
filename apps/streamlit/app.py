import streamlit as st


st.set_page_config(page_title="Codex Mind", layout="wide")

st.title("Codex Mind 短线交易辅助平台")
st.caption("盘后数据获取、指标计算、规则诊断、人工标注和次日观察池。")

st.markdown(
    """
    第一版先跑通本地流程：

    1. `crontab` 或手动 CLI 获取数据。
    2. 本地数据库保存标准化行情。
    3. 计算指标。
    4. 规则引擎生成诊断。
    5. Streamlit 查看结果、调整规则并触发重算。
    """
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("行情阶段", "待诊断")
    st.metric("情绪温度", "待计算")

with col2:
    st.metric("主导资金", "待诊断")
    st.metric("炒作风格", "待评分")

with col3:
    st.metric("主启动点", "待识别")
    st.metric("观察池", "待生成")

st.info("当前是骨架页面。下一步接入 FastAPI 或直接读取 SQLite。")
