import streamlit as st
from api_calling import note_generator, audio_transcription, quiz_generator
from PIL import Image

st.title("Notees Summary and Quiz Generator")
st.markdown("Upload upto 3 images to generate note summary and quizzes")
st.divider()

with st.sidebar:
    st.header("Sidebar")
    images = st.file_uploader(
        "Upload the photos of your notes",
        type=['jpg','jpeg', 'png'],
        accept_multiple_files=True
    )

    if images:
        pil_images = []
        for i in images:
            pil_img = Image.open(i)
            pil_images.append(pil_img)

        if images:
            if len(pil_images)>3:
                st.error("Upload max 3 images")
            else:
                col = st.columns(len(images))
                st.subheader("Uploaded images")
                for i, img in enumerate(images):
                    with col[i]:
                        st.image(img)
    
    #diffuculty
    selected_opt = st.selectbox(
        "Entrer the difficulty of your quiz",
        ("Easy", "Medium", "Hard"),
        index=None
    )
    presed = st.button("Click the button initiate ai", type="primary")

if presed:
    if not images:
        st.error("You must upload one image")
    if not selected_opt:
        st.error("You must select any difficulties")
    
    if images and selected_opt:
        #note
        with st.container(border=True):
            st.subheader("Your note")
            with st.spinner("AI is writing notes for you..."):
                generated_notes = note_generator(pil_images)
                st.markdown(generated_notes)

        #audio
        with st.container(border=True):
            st.subheader("Audio transcription")
            with st.spinner("AI is generating audio for you..."):
                generated_notes = generated_notes.replace("#","")
                generated_notes = generated_notes.replace("*","")
                generated_notes = generated_notes.replace("-","")
                generated_notes = generated_notes.replace("`","")

                audio_transcript = audio_transcription(generated_notes)
                st.audio(audio_transcript)
        #quiz
        with st.container(border=True):
            st.subheader(f"Quiz ({selected_opt}) Level")
            with st.spinner("AI is writing quiz for you..."):
                quizzes = quiz_generator(pil_images,selected_opt)
                st.markdown(quizzes)

