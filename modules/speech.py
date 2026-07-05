import pyttsx3
import streamlit as st


def text_to_speech(text):

    try:

        engine = pyttsx3.init()


        engine.setProperty(
            "rate",
            140
        )


        engine.setProperty(
            "volume",
            1.0
        )


        voices = engine.getProperty("voices")


        if len(voices) > 1:

            engine.setProperty(
                "voice",
                voices[1].id
            )


        engine.say(text)


        engine.runAndWait()


        engine.stop()


    except RuntimeError:

        st.warning(
            "Voice engine busy. Please click Listen Result again."
        )