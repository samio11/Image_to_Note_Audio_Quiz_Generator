import streamlit as st 
from api_calling import note_generator,speech_generator,quiz_generator
from PIL import Image

st.title("Note Summary and Quiz Generator",anchor=False)
st.markdown("Upload upto 3 images to generate Note Summary and Quizes")
st.divider()


with st.sidebar:
    st.header("Controls")
    img = st.file_uploader("Upload the photos of your note",type=['jpg','jpeg','png'],accept_multiple_files=True)
    
    if img:
        if len(img) > 3:
            st.error("Max 3 Images Acceptable")
            
        else:
            col = st.columns(len(img))
            st.subheader("Your Uploaded Images")
            for i,img1 in enumerate(img):
                with col[i]:
                    st.image(img1)
    #Difficult
    option = st.selectbox("Enter The Difficulty of Quiz",{"Easy","Medium","Hard"},index=None)
    
    button_pressed = st.button("Click",type="primary")
    
if button_pressed:
    if not img:
        st.error("Atleast need one image")
    if not option:
        st.error("You Must select difficulty")
    if img and option:
        
        converted_images = []
        for i in img:
            cvr = Image.open(i)
            converted_images.append(cvr)
        #Note
        with st.container(border=True):
            st.subheader("Your Note")
            with st.spinner("AI is generating note for you"):
                note = note_generator(converted_images)
                st.markdown(note)
            
        # Audio Generation
        with st.container(border=True):
            st.subheader("Your Audio")
            # Clear the markdown
            note = note.replace("#","")
            note = note.replace("*","")
            note = note.replace("`","")
            note = note.replace("-","")
            with st.spinner("AI is generating Audio of your summary"):
                audio = speech_generator(note)
                st.audio(audio)
        # Quiz Generation    
        with st.container(border=True):
            st.header(f"Your Quiz ({option})")
            with st.spinner("AI is generating Quiz for you"):
                quiz = quiz_generator(converted_images,option)
                st.markdown(quiz)