import streamlit as st


st.title("规则配置")
st.caption("Web 配置版本化规则，支持启停、调权重、保存新版本和手动重算。")

st.subheader("规则编辑")
group_name = st.selectbox("规则分组", ["行情阶段", "主导资金", "炒作风格", "启动点", "题材评分", "观察池"])
rule_name = st.text_input("规则名称", value="示例规则")
enabled = st.checkbox("启用", value=True)
weight = st.slider("权重", min_value=0.0, max_value=5.0, value=1.0, step=0.1)
condition = st.text_area("条件表达式", value='metric("limit_up_count") > 80')
effect = st.text_area("输出影响", value='add("chain_style_score", 15)')

if st.button("保存为新版本"):
    st.success(f"规则保存流程待接入。分组={group_name}, 名称={rule_name}, 启用={enabled}, 权重={weight}, 条件={condition}, 影响={effect}")

st.divider()
st.subheader("立即重算")
range_choice = st.radio("重算范围", ["最近 5 个交易日", "最近 10 个交易日", "最近 20 个交易日", "自定义"])

if range_choice == "自定义":
    col1, col2 = st.columns(2)
    with col1:
        start_date = st.date_input("开始日期")
    with col2:
        end_date = st.date_input("结束日期")
else:
    start_date = None
    end_date = None

if st.button("开始重算"):
    st.info(f"重算任务待接入。范围={range_choice}, 开始={start_date}, 结束={end_date}")
