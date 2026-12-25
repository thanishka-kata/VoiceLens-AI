
# 🎙️ VoiceLens AI

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://voicelens-ai-thanishka.streamlit.app/)

AI-powered speech transcription, text summarization and audio analytics application built using Python, Faster-Whisper and Streamlit.

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-Framework-red)
![Whisper](https://img.shields.io/badge/Whisper-Small-purple)
![Status](https://img.shields.io/badge/Status-Prototype-green)

## 📌 Project Overview

VoiceLens AI converts spoken audio into editable text using a pretrained Whisper model. It combines Automatic Speech Recognition (ASR) with Natural Language Processing (NLP) to provide transcription, extractive summarization and audio analytics through an interactive interface.

## ✨ Key Features

- Speech-to-text transcription
- Microphone recording
- Audio file upload
- Automatic language detection
- Experimental multilingual transcription
- Custom vocabulary guidance
- Voice Activity Detection (VAD)
- Editable generated transcripts
- Frequency-based extractive summarization
- Adjustable summary length
- Word count, character count and audio duration
- Transcript and summary downloads
- CPU inference using INT8 quantization
- Dark-themed interactive interface

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Faster-Whisper | Automatic speech recognition |
| Whisper Small | Pretrained speech recognition model |
| CTranslate2 | Optimized model inference |
| PyAV | Audio decoding |
| NLP | Text analysis and summarization |
| Streamlit | Interactive user interface |
| Git and GitHub | Version control |

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[Audio Input] --> B[Microphone or File Upload]
    B --> C[Audio Decoding]
    C --> D[Voice Activity Detection]
    D --> E[Whisper Small Model]
    F[Language and Custom Vocabulary] --> E
    E --> G[Generated Transcription]
    G --> H[Audio Analytics]
    G --> I[Editable Transcript]
    I --> J[Extractive Summarization]
    I --> K[Download Transcript]
    J --> L[Download Summary]
```

## 📸 Application Screenshots

### 1. Homepage

![Homepage](screenshots/homepage.webp)

### 2. Audio File Upload

![Audio Upload](screenshots/audio_upload.webp)

### 3. Microphone Recording

![Microphone](screenshots/microphone.webp)

### 4. Transcription and Audio Analytics

![Transcription](screenshots/transcription.webp)

### 5. Smart Summary

![Summary](screenshots/summary.webp)

## 📊 Initial Model Evaluation

The application was tested using a synthetic English MP3 recording containing 48 reference words.

| Metric | Result |
|---|---|
| Model | Whisper Small |
| Audio Duration | 20.5 seconds |
| Reference Words | 48 |
| Correctly Transcribed Words | 48 |
| Substitutions | 0 |
| Deletions | 0 |
| Insertions | 0 |
| Word Error Rate | 0% |

Word Error Rate (WER):

WER = (Substitutions + Deletions + Insertions) / Reference Words × 100

These results apply only to one synthetic English audio sample and do not represent overall model accuracy.

## 📁 Project Structure

```text
VoiceLens-AI/
├── .streamlit/
│   └── config.toml
├── screenshots/
│   ├── homepage.webp
│   ├── audio_upload.webp
│   ├── microphone.webp
│   ├── transcription.webp
│   └── summary.webp
├── app.py
├── transcriber.py
├── nlp_utils.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 🚀 Installation and Setup

### Prerequisites

- Python 3.13
- Git
- Internet connection for initial model download

### 1. Clone the repository

```bash
git clone https://github.com/thanishka-kata/VoiceLens-AI.git
cd VoiceLens-AI
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run the application

```bash
python -m streamlit run app.py
```

Open http://localhost:8501 in your browser.

The pretrained Whisper model is downloaded automatically during initial model loading.

## 🧠 Technical Concepts

- Automatic Speech Recognition (ASR)
- Pretrained transformer model inference
- Natural Language Processing
- Contextual vocabulary biasing
- Voice Activity Detection
- INT8 quantization
- Beam search decoding
- Frequency-based extractive summarization
- Word Error Rate evaluation

## ⚠️ Known Limitations

- Recognition accuracy varies with accents, pronunciation and audio quality.
- Uncommon names and technical terms may be incorrectly recognized.
- Hindi and Telugu transcription remain experimental.
- Regional language transcription may contain incorrect writing scripts.
- Custom vocabulary can introduce unwanted words.
- Extractive summarization is primarily designed for English.
- CPU processing time increases with audio length.
- The model has not been evaluated on a large benchmark dataset.

## 🔮 Future Enhancements

- Speaker diarization
- Timestamp-based transcription
- Subtitle generation
- Improved regional language recognition
- Abstractive text summarization
- Real-time streaming transcription
- GPU acceleration
- Larger-scale WER evaluation

## 👩‍💻 Developer

**Kata Thanishka**

Computer Science and Engineering — Artificial Intelligence and Machine Learning

GitHub: https://github.com/thanishka-kata

## 🙏 Acknowledgements

- OpenAI Whisper
- SYSTRAN Faster-Whisper
- CTranslate2
- PyAV
- Streamlit
- Hugging Face

VoiceLens AI integrates a pretrained speech recognition model rather than training a new foundation model from scratch.

Developed as an AI engineering portfolio project.
