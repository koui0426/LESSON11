import streamlit as st 

st.header("日記帳アプリ")

if 'diary_text' not in st.session_state:
    st.session_state.diary_text = ""

with st.form(key='diary_form'):
    st.session_state.diary_text = st.text_area("今日の出来事を書こう",value=st.session_state.diary_text, key="diary_input")
    submitted = st.form_submit_button("保存")
        
    if submitted:
        with open("diary.txt","a") as file:
            file.write(st.session_state.diary_text + "\n")
        st.success("日記が保存されました")
        st.session_state.diary_text = ""
            
if st.button("日記を見る"):
    st.write("保存された日記の内容：")
    try:
        with open("diary.txt","r") as file:
            st.text(file.read())
    except FileNotFoundError:
        st.warning("まだ日記が保存されていません")