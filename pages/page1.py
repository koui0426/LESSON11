import streamlit as st 

def app():
    
    if 'diaries' not in st.session_state:
    
        try:
            with open("diary.txt","r") as file:
                diaries = file.readlines()
        except FileNotFoundError:
            st.warning("まだ日記が保存されていません")
            return
    
    if diaries:
        stripped_diaries = [diary.strip() for diary in diaries]
        st.header("日記一覧")
        for diary in stripped_diaries:
            st.write(f"-{diary}")
            
        selected_diary = st.selectbox("編集または削除したい日記を選んでください",stripped_diaries)
        
        edited_diary = st.text_area("日記を編集してください",selected_diary)
        
        if st.button("編集内容を保存"):
            index = stripped_diaries.index(selected_diary)
            diaries[index] = edited_diary + '\n'
            with open("diary.txt","w") as file:
                file.writelines(diaries)
            st.success("日記が更新されました")
            st.experimental_rerun()

        if st.button("選択した日記を削除"):
            diaries = [diary for diary in diaries if diary.strip() != selected_diary]
            with open("diary.txt","w") as file:
                file.writelines(diaries)
            st.success("選択した日記が削除されました")
            st.rerun() 
    else:
        st.info("表示する日記がありません")

        
if __name__ == "__main__":
    app()