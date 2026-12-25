
import streamlit as st
import tempfile
import os
from pathlib import Path

from transcriber import load_model, transcribe_audio
from nlp_utils import analyze_text, summarize_text


# Page configuration
st.set_page_config(
    page_title="VoiceLens AI",
    page_icon="🎙️",
    layout="wide"
)




# Cache AI model
@st.cache_resource
def get_model():
    return load_model()


# Application heading
st.title("🎙️ VoiceLens AI")

st.caption(
    "AI-powered multilingual speech transcription "
    "and intelligent text analysis"
)

st.divider()


# Sidebar
with st.sidebar:

    st.header("⚙️ Settings")

    languages = {
        "Auto Detect": None,
        "English": "en",
        "Hindi": "hi",
        "Telugu": "te",
        "Tamil": "ta",
        "French": "fr",
        "Spanish": "es"
    }

    selected_language = st.selectbox(
        "Audio Language",
        list(languages.keys())
    )
    vocabulary = st.text_area(
    "Custom Vocabulary",
    placeholder="Names, places, technical terms...",
    help="Provide uncommon words to guide transcription."
)

    summary_length = st.slider(
        "Summary Length (sentences)",
        min_value=1,
        max_value=5,
        value=3
    )

    st.divider()

    st.subheader("About VoiceLens AI")

    st.write("""
    VoiceLens AI uses a pretrained Whisper
    model to convert spoken audio into text.

    **Technologies:**

    - Python
    - Faster-Whisper
    - Natural Language Processing
    - Streamlit
    """)

    st.caption("Developed by Kata Thanishka")


# Audio input
st.info(
    "Public demo: Use short, non-sensitive audio recordings. "
    "Audio is processed on the hosting server. "
    "Temporary audio files are deleted after processing. "
    "Do not upload confidential or personal recordings."
)
st.subheader("🎧 Audio Input")

input_method = st.radio(
    "Choose input method",
    ["Upload Audio", "Record Audio"],
    horizontal=True
)

if input_method == "Upload Audio":

    audio_file = st.file_uploader(
        "Upload your audio file",
        type=["mp3", "wav", "m4a", "ogg", "flac"]
    )

else:

    audio_file = st.audio_input(
        "Record your voice"
    )


# Process audio
if audio_file is not None:

    st.audio(audio_file)

    st.caption(
        f"File size: {audio_file.size / 1024:.2f} KB"
    )

    audio_key = (
        audio_file.file_id,
        selected_language
    ) if hasattr(audio_file, "file_id") else (
        audio_file.name,
        audio_file.size,
        selected_language
    )

    if st.session_state.get("audio_key") != audio_key:
        st.session_state.pop("result", None)
        st.session_state["audio_key"] = audio_key

    if st.button("✨ Transcribe Audio"):

        st.session_state.pop("result", None)
        temp_path = None

        try:

            with st.spinner(
                "AI is processing your audio..."
            ):

                suffix = (
                    Path(audio_file.name).suffix
                    or ".wav"
                )

                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=suffix
                ) as temp_audio:

                    temp_audio.write(
                        audio_file.getvalue()
                    )

                    temp_path = temp_audio.name

                model = get_model()

                result = transcribe_audio(
                    model,
                    temp_path,
                    languages[selected_language],
                    vocabulary
                )

                st.session_state["result"] = result

            st.success("Transcription completed!")

        except Exception as error:

            st.error(
                f"Transcription failed: {error}"
            )

        finally:

            if temp_path and os.path.exists(temp_path):
                os.remove(temp_path)


    # Display results
    if "result" in st.session_state:

        result = st.session_state["result"]

        transcript = result["text"]

        if not transcript.strip():

            st.warning(
                "No recognizable speech was detected."
            )

        else:

            stats = analyze_text(transcript)

            language_names = {
                code: name
                for name, code in languages.items()
                if code is not None
            }

            detected_language = language_names.get(
                result["language"],
                result["language"]
            )

            st.divider()

            st.subheader("📊 Audio Analytics")

            col1, col2, col3, col4 = st.columns(4)

            col1.metric(
                "Language",
                detected_language
            )

            col2.metric(
                "Words",
                stats["words"]
            )

            col3.metric(
                "Characters",
                stats["characters"]
            )

            col4.metric(
                "Duration",
                f"{result['duration']:.1f} sec"
            )

            tab1, tab2 = st.tabs([
                "📝 Transcription",
                "✨ Smart Summary"
            ])

            with tab1:

                edited_transcript = st.text_area(
                "Generated Transcription",
                value=transcript,
                height=250,
                help="Review and correct the AI-generated text."
            )

            st.download_button(
                    "⬇️ Download Transcript",
                    data=edited_transcript,
                    file_name="voicelens_transcript.txt",
                    mime="text/plain"
                )

            with tab2:

                summary = summarize_text(
                    edited_transcript,
                    summary_length
                )

                st.write(summary)

                st.caption(
                    "Frequency-based extractive summary"
                )

                st.download_button(
                    "⬇️ Download Summary",
                    data=summary,
                    file_name="voicelens_summary.txt",
                    mime="text/plain"
                )

else:

    st.info(
        "Upload an audio file or record your "
        "voice to begin."
    )


# Footer
st.divider()

st.caption(
    "VoiceLens AI | Speech Recognition & NLP | "
    "Developed by Kata Thanishka"
)
