import streamlit as st

st.title("🏋️ 健身動作學習小工具")
st.write("選一個動作，看看它的介紹與主要鍛鍊部位！")

exercises = {
    "伏地挺身": "主要訓練胸肌、三頭肌、肩膀。",
    "硬舉": "主要訓練下背、臀大肌、大腿後側。",
    "臥推": "主要訓練胸肌、三頭肌、肩膀。",
    "引體向上": "主要訓練背肌、二頭肌。",
    "啞鈴彎舉": "主要訓練二頭肌。"
}

choice = st.selectbox("選擇動作", list(exercises.keys()))
st.write(f"👉 {choice}：{exercises[choice]}")
