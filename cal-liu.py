import streamlit as st

# 设置页面标题
st.set_page_config(page_title="Δp 计算器", page_icon="📐", layout="centered")

# 页面标题
st.title("📐 Δp 计算器")
st.markdown("根据公式:  \n"
            r"$$\Delta p = 0.34 \cdot \frac{L_w^{0.3} \cdot p_f^{0.15}}{K^{0.43}}$$")

# 输入参数
st.sidebar.header("请输入参数")
Lw = st.sidebar.number_input("水封段塞长度 Lw", min_value=0.0, format="%.4f")
pf = st.sidebar.number_input("裂缝压力 pf", min_value=0.0, format="%.4f")
K = st.sidebar.number_input("基质渗透率 K", min_value=0.0001, format="%.6f")  # 避免除零

# 计算 Δp
if Lw > 0 and pf > 0 and K > 0:
    delta_p = 0.34 * (Lw ** 0.3) * (pf ** 0.15) / (K ** 0.43)
    st.success(f"✅ 计算结果: Δp = **{delta_p:.4f}**")
else:
    st.warning("⚠️ 请在左侧输入有效的参数以进行计算。")

# 美化显示
st.markdown("---")
st.markdown("💡 提示：可在左侧输入框修改参数，实时计算 Δp。")
