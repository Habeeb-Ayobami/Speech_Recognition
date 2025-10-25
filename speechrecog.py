import streamlit as st
import speech_recognition as sr
import time

def transcribe_speech():
    """
    Function to capture and transcribe speech using the microphone
    """
    # Initialize recognizer class
    r = sr.Recognizer()

    # Reading Microphone as source
    with sr.Microphone() as source:
        # Opens the microphone as the input audio source
        # This ensures that the microphone is properly initialized and closed after recording

        # Create a streamlit spinner that shows progress
        # Display a loading message indicating that background noise calibration is in progress
        with st.spinner(text='Silence please, calibrating background noise...'):
            time.sleep(2)

        # Listens to the surrounding noise for 1 second and adjusts the recognizer's sensitivity accordingly
        r.adjust_for_ambient_noise(source, duration=1)
        st.info("Speak now...")

        # Listen for speech and store in audio_text variable
        audio_text = r.listen(source)
        
        with st.spinner(text='Transcribing your voice to text...'):
            time.sleep(2)

        try:
            # Using Google speech recognition to recognize the audio
            text = r.recognize_google(audio_text)
            return text
        except sr.UnknownValueError:
            return "Sorry, I could not understand the audio."
        except sr.RequestError as e:
            return f"Sorry, there was an error with the speech recognition service: {e}"
        except Exception as e:
            return f"An error occurred: {e}"


def main():
    st.title("🎤 Speech Recognition App")
    st.write("Click on the button below to start speaking:")
    
    # Optional: Display image if it exists
    try:
        st.image('SpeechImage.jpg', caption='SPEECH RECOGNITION APP', width=400)
        st.markdown('<hr><hr><br>', unsafe_allow_html=True)
    except:
        pass  # Skip if image doesn't exist

    # Add a button to trigger speech recognition
    if st.button("🎙️ Start Recording"):
        with st.spinner("Initializing microphone..."):
            your_words_in_text = transcribe_speech()
        
        st.success("Transcription complete!")
        st.write("**Transcription:**", your_words_in_text)
        
        # Optional: Add a text area to edit the transcription
        st.text_area("Edit transcription:", value=your_words_in_text, height=100)


if __name__ == "__main__":
    main()