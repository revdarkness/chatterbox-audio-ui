# Chatterbox Audio Recording UI - Setup Instructions

## Current Environment Status
- Python version: 3.8.10
- Platform: Windows (win32)
- Issue: Python 3.8 has compatibility issues with some newer dependencies

## Option 1: Upgrade Python (Recommended)

The easiest solution is to upgrade to Python 3.9+ to avoid dependency conflicts:

```bash
# Download and install Python 3.9+ from python.org
# Then install chatterbox:
pip install -e .
pip install gradio soundfile

# Run the audio UI:
python audio_recording_ui.py
```

## Option 2: Use Conda Environment (Recommended)

Create a new conda environment with Python 3.9+:

```bash
conda create -n chatterbox python=3.9
conda activate chatterbox
cd chatterbox
pip install -e .
pip install gradio soundfile
python audio_recording_ui.py
```

## Option 3: Manual Dependency Installation

If you must use Python 3.8, install dependencies manually:

```bash
# Install core dependencies
pip install "numpy<1.25" torch==1.13.1 torchaudio==0.13.1
pip install gradio soundfile

# Install remaining chatterbox dependencies
pip install transformers==4.21.0 librosa==0.9.2 omegaconf==2.3.0
pip install diffusers==0.21.0 conformer==0.3.2 resampy==0.4.3

# Run in demo mode (UI only):
python audio_recording_ui.py
```

## What You Get

### 🎤 Audio Recording UI Features:
1. **Voice Recording & Cloning Tab**
   - Record audio directly in browser
   - Use recorded voice as TTS prompt
   - Advanced parameter controls

2. **File Upload Tab**
   - Upload existing audio files
   - Use as voice prompts for TTS

3. **Basic TTS Tab**
   - Standard text-to-speech
   - No voice prompting required

### 🌐 Web Interface:
- Accessible at `http://localhost:7860`
- Shareable link for remote access
- Mobile-friendly design

## Troubleshooting

### Model Loading Issues:
- Ensure sufficient GPU memory (4GB+ recommended)
- Model will fallback to CPU if needed
- First run downloads ~2GB of model weights

### Audio Recording Issues:
- Grant microphone permissions in browser
- Use modern browser (Chrome, Firefox, Safari)
- Check Windows audio permissions

### Dependency Conflicts:
- Use virtual environment (conda/venv)
- Match exact versions in requirements
- Consider Python version upgrade

## Quick Start (After Setup)

1. Run: `python audio_recording_ui.py`
2. Open browser to displayed URL
3. Grant microphone permissions
4. Record voice sample (3-10 seconds)
5. Enter text to synthesize
6. Click "Generate TTS with Recorded Voice"
7. Listen to result with your voice characteristics!

## File Structure Created:
```
chatterbox/
├── audio_recording_ui.py       # Main UI application
├── run_recording_ui.py         # Launcher script
├── test_ui.py                  # Simple test interface
├── AUDIO_UI_README.md          # Detailed documentation
├── SETUP_INSTRUCTIONS.md       # This file
└── demo.py                     # Your demo file
```

## Next Steps

Once properly set up, the interface will:
- ✅ Record audio from your microphone
- ✅ Save recordings as voice prompts
- ✅ Generate TTS with voice cloning
- ✅ Support multiple audio formats
- ✅ Provide advanced synthesis controls