import streamlit as st

st.title(
'Nemis Tili AI Yordamchisi')

user_input = st.text_input('Savolingizni yozing:')

if user_input:
    # Bu yerga keyin AI javobini ulaymiz
    st.write(f'Siz so‘radingiz: {user_input}')

