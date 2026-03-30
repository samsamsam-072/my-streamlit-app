import streamlit as st

st.title("我的第一个Streamlit应用")

st.write("✅ 上传GitHub成功！")
st.write("✅ 部署Streamlit成功！")

name = st.text_input("samsam")
if name:
    st.success(f"你好，{name}！")