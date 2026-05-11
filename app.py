import streamlit as st
from PIL import Image
from api_calling import dubug_code_hints, debug_code_solution


#Title
st.title("AI Code Debugger App")
st.markdown("Debug code using GEMINI")
st.divider()


#Sidebar 
with st.sidebar:
    st.header("AI Code Debugger")
    images = st.file_uploader("Upload the photo of error message",
                              type=['jpg', 'jpeg', 'png'],
                           accept_multiple_files=True)
    
    
    #Converting into supported image types
    pil_images = []
    for img in images:
        img = Image.open(img)
        pil_images.append(img)
        
    #Display Images
    if pil_images:
        if len(pil_images) > 3:
            st.error("Upload at max three images")
            
        else:
            col = st.columns(len(pil_images))
            st.subheader("Uploaded images")
            
            for i, img in enumerate(pil_images):
                with col[i]:
                    st.image(img)
    
    #Choosing option
    choosen_option = st.selectbox("Enter solution type",
                                  ["Hints", "Solution with code"],
                                  placeholder="Choose an option",
                                  index=None)
    
    #Button
    button = st.button("Debug Code", type="primary")
    
#Main window
if button:
    if not images:
        st.error("Upload at least one image")
    
    if not choosen_option:
        st.error("Choose an option")
        
    if pil_images and choosen_option:
        with st.container(border=True):
            st.subheader(f"{choosen_option}")
            with st.spinner("AI is generating response..."):
                if choosen_option == "Hints":
                    st.markdown(dubug_code_hints(pil_images))
                
                elif choosen_option == "Solution with code":
                    st.markdown(debug_code_solution(pil_images))
                    
            
        