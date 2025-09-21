import streamlit as st 
from datetime import date 

def main():
    
    st.header("日記帳アプリ")

    if 'diary_text' not in st.session_state:
        st.session_state.diary_text = ""

    with st.form(key='diary_form'):
        diary_date = st.date_input("日付を選んでください",value=date.today())      
        st.session_state.diary_text = st.text_area("今日の出来事を書こう",value=st.session_state.diary_text, key="diary_input")
        submitted = st.form_submit_button("保存")
        
        if submitted:
        
            with open("diary.txt","a") as file:
                file.write(f"{diary_date}: {st.session_state.diary_text}\n")
            st.success("日記が保存されました")
            st.session_state.diary_text = ""
        

if __name__ =="__main__":
    main()