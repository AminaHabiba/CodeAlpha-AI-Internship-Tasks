import streamlit as st
from googletrans import Translator

translator = Translator()

st.title("🌍 Language Translation Tool")

text = st.text_area("Enter Text")

languages = {
    "English": "en",
    "Urdu": "ur",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Arabic": "ar",
    "Hindi": "hi"
}

source = st.selectbox("Source Language", languages.keys())
target = st.selectbox("Target Language", languages.keys())

if st.button("Translate"):
    translated = translator.translate(
        text,
        src=languages[source],
        dest=languages[target]
    )

    st.success("Translated Text:")
    st.write(translated.text)