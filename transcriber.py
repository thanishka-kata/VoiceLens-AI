
from faster_whisper import WhisperModel
import av


def load_model():

    return WhisperModel(
        "small",
        device="cpu",
        compute_type="int8"
    )


def transcribe_audio(
    model,
    audio_path,
    language=None,
    vocabulary=""
):
    with av.open(audio_path) as container:
        duration = container.duration

        if duration is None:
            raise ValueError(
                "Unable to determine audio duration."
            )

        if duration / av.time_base > 60:
            raise ValueError(
                "Please use audio shorter than 60 seconds."
            ) 
    segments, info = model.transcribe(
        audio_path,
        language=language,
        task="transcribe",
        beam_size=5,
        temperature=0.0,
        vad_filter=True,
        vad_parameters={
            "min_silence_duration_ms": 500
        },
        hotwords=vocabulary.strip() or None,
        condition_on_previous_text=False,
        no_speech_threshold=0.6
    )

    transcript = " ".join(
        segment.text.strip()
        for segment in segments
    )

    return {
        "text": transcript,
        "language": info.language,
        "language_probability": info.language_probability,
        "duration": info.duration
    }


if __name__ == "__main__":

    print("Loading VoiceLens AI model...")

    model = load_model()

    print("VoiceLens AI model loaded successfully!")
