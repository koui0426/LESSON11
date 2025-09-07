import streamlit as st 

def app():
    st.header("写真一覧")
    
    image_url= "https://www.snoopy.co.jp/pntswp/wp-content/uploads/2016/04/img_snoopy.png"
    st.image(image_url,caption="スヌーピー",use_container_width=True)
    
    image_url= "https://www.ghibli.jp/gallery/majo011.jpg"
    st.image(image_url,caption="魔女の宅急便",use_container_width=True)
    
    
    
if __name__ == "__main__":
    app()