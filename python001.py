import streamlit as st

st.title('文字新聊天')

prompt_c = st.chat_input("输入你的内容")

if prompt_c:
    user_message = st.chat_message('human')
    user_message.write(prompt_c)

    ai_message = st.chat_message('ai')
    ai_message.write("我是你的AI")