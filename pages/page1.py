import streamlit as st 

def app():
    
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
            
        selected_diary = st.selectbox("削除したい日記を選んでください",stripped_diaries)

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