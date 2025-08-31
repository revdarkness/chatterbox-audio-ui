
# Chatterbox Audio Recording UI

A comprehensive web-based interface for voice recording and text-to-speech generation using Chatterbox TTS with voice cloning capabilities.

## Features

- 🎤 **Voice Recording & Cloning**: Record your voice and use it for TTS generation
- 📁 **File Upload Support**: Use existing audio files as voice prompts  
- 🗣️ **Basic TTS**: Standard text-to-speech without voice prompting
- 🎵 **High-Quality Audio**: 24kHz WAV output with download options
- ⚡ **GPU Acceleration**: CUDA support for faster generation
- 🌐 **Web Interface**: Browser-based UI accessible from any device

## Quick Start

1. **Install dependencies**:
   ```bash
   pip install -e .
   pip install gradio soundfile
   ```

2. **Run the interface**:
   ```bash
   python audio_recording_ui.py
   ```

3. **Access the UI**: Open `http://localhost:7860` in your browser

## System Requirements

- **Python**: 3.9+ (recommended) or 3.8+ with compatible versions
- **GPU**: CUDA-capable GPU recommended (tested on RTX 3080 Ti)
- **Memory**: 4GB+ GPU memory for optimal performance
- **Storage**: ~2GB for model weights (downloaded on first run)

## Installation Options

### Option 1: Conda Environment (Recommended)
```bash
conda create -n chatterbox python=3.9
conda activate chatterbox
cd chatterbox
pip install -e .
pip install gradio soundfile
```

### Option 2: Python 3.8 Compatible
```bash
pip install "numpy<1.25" torch==2.4.1+cu118 torchaudio==2.4.1+cu118
pip install gradio soundfile transformers==4.21.0 librosa==0.9.2
pip install diffusers==0.21.0 onnx==1.15.0
```

## Usage

### Voice Recording & Cloning
1. Grant microphone permissions in your browser
2. Record a 3-10 second voice sample
3. Enter text to synthesize (max 300 characters)
4. Adjust settings if needed (exaggeration, temperature, etc.)
5. Click "Generate TTS with Recorded Voice"
6. Download the generated audio

### File Upload
1. Upload an existing audio file as voice prompt
2. Enter text to synthesize
3. Generate TTS with uploaded voice characteristics

### Basic TTS
1. Enter text without any voice prompting
2. Generate standard text-to-speech audio

## Advanced Settings

- **Exaggeration**: Voice characteristic intensity (0.25-2.0)
- **CFG Weight**: Controls pacing and adherence to prompt (0.0-1.0)
- **Temperature**: Randomness in generation (0.05-5.0)
- **Random Seed**: For reproducible results (0 for random)

## Project Structure

```
chatterbox/
├── audio_recording_ui.py       # Main UI application
├── run_recording_ui.py         # Launcher script
├── debug_ui.py                 # Debug testing script
├── test_tts_simple.py          # Simple functionality test
├── SETUP_INSTRUCTIONS.md       # Detailed setup guide
└── demo.py                     # Original demo file
```

## Troubleshooting

### Model Loading Issues
- Ensure sufficient GPU memory (4GB+ recommended)
- Model will fallback to CPU if GPU unavailable
- First run downloads ~2GB of model weights

### Audio Recording Issues
- Grant microphone permissions in browser
- Use modern browser (Chrome, Firefox, Safari)
- Check system audio permissions

### Dependency Conflicts
- Use virtual environment (conda/venv recommended)
- Match exact versions for Python 3.8 compatibility
- Consider upgrading to Python 3.9+ for easier installation

## Technical Details

- **Model**: ChatterboxTTS with voice cloning capabilities
- **Framework**: Gradio for web interface
- **Audio Format**: 24kHz WAV files
- **GPU Support**: PyTorch with CUDA acceleration
- **Concurrency**: Queue-based processing with rate limiting

---

# Original Chatterbox TTS

<img width="1200" alt="cb-big2" src="https://github.com/user-attachments/assets/bd8c5f03-e91d-4ee5-b680-57355da204d1" />

[![Alt Text](https://img.shields.io/badge/listen-demo_samples-blue)](https://resemble-ai.github.io/chatterbox_demopage/)
[![Alt Text](https://huggingface.co/datasets/huggingface/badges/resolve/main/open-in-hf-spaces-sm.svg)](https://huggingface.co/spaces/ResembleAI/Chatterbox)
[![Alt Text](https://static-public.podonos.com/badges/insight-on-pdns-sm-dark.svg)](https://podonos.com/resembleai/chatterbox)
[![Discord](https://img.shields.io/discord/1377773249798344776?label=join%20discord&logo=discord&style=flat)](https://discord.gg/rJq9cRJBJ6)

_Made with ♥️ by <a href="https://resemble.ai" target="_blank"><img width="100" alt="resemble-logo-horizontal" src="https://github.com/user-attachments/assets/35cf756b-3506-4943-9c72-c05ddfa4e525" /></a>

We're excited to introduce Chatterbox, [Resemble AI's](https://resemble.ai) first production-grade open source TTS model. Licensed under MIT, Chatterbox has been benchmarked against leading closed-source systems like ElevenLabs, and is consistently preferred in side-by-side evaluations.

Whether you're working on memes, videos, games, or AI agents, Chatterbox brings your content to life. It's also the first open source TTS model to support **emotion exaggeration control**, a powerful feature that makes your voices stand out. Try it now on our [Hugging Face Gradio app.](https://huggingface.co/spaces/ResembleAI/Chatterbox)

If you like the model but need to scale or tune it for higher accuracy, check out our competitively priced TTS service (<a href="https://resemble.ai">link</a>). It delivers reliable performance with ultra-low latency of sub 200ms—ideal for production use in agents, applications, or interactive media.

# Key Details
- SoTA zeroshot TTS
- 0.5B Llama backbone
- Unique exaggeration/intensity control
- Ultra-stable with alignment-informed inference
- Trained on 0.5M hours of cleaned data
- Watermarked outputs
- Easy voice conversion script
- [Outperforms ElevenLabs](https://podonos.com/resembleai/chatterbox)

# Tips
- **General Use (TTS and Voice Agents):**
  - The default settings (`exaggeration=0.5`, `cfg_weight=0.5`) work well for most prompts.
  - If the reference speaker has a fast speaking style, lowering `cfg_weight` to around `0.3` can improve pacing.

- **Expressive or Dramatic Speech:**
  - Try lower `cfg_weight` values (e.g. `~0.3`) and increase `exaggeration` to around `0.7` or higher.
  - Higher `exaggeration` tends to speed up speech; reducing `cfg_weight` helps compensate with slower, more deliberate pacing.


# Installation
```shell
pip install chatterbox-tts
```

Alternatively, you can install from source:
```shell
# conda create -yn chatterbox python=3.11
# conda activate chatterbox

git clone https://github.com/resemble-ai/chatterbox.git
cd chatterbox
pip install -e .
```
We developed and tested Chatterbox on Python 3.11 on Debain 11 OS; the versions of the dependencies are pinned in `pyproject.toml` to ensure consistency. You can modify the code or dependencies in this installation mode.


# Usage
```python
import torchaudio as ta
from chatterbox.tts import ChatterboxTTS

model = ChatterboxTTS.from_pretrained(device="cuda")

text = "Ezreal and Jinx teamed up with Ahri, Yasuo, and Teemo to take down the enemy's Nexus in an epic late-game pentakill."
wav = model.generate(text)
ta.save("test-1.wav", wav, model.sr)

# If you want to synthesize with a different voice, specify the audio prompt
AUDIO_PROMPT_PATH = "YOUR_FILE.wav"
wav = model.generate(text, audio_prompt_path=AUDIO_PROMPT_PATH)
ta.save("test-2.wav", wav, model.sr)
```
See `example_tts.py` and `example_vc.py` for more examples.

# Supported Lanugage
Currenlty only English.

# Acknowledgements
- [Cosyvoice](https://github.com/FunAudioLLM/CosyVoice)
- [Real-Time-Voice-Cloning](https://github.com/CorentinJ/Real-Time-Voice-Cloning)
- [HiFT-GAN](https://github.com/yl4579/HiFTNet)
- [Llama 3](https://github.com/meta-llama/llama3)
- [S3Tokenizer](https://github.com/xingchensong/S3Tokenizer)

# Built-in PerTh Watermarking for Responsible AI

Every audio file generated by Chatterbox includes [Resemble AI's Perth (Perceptual Threshold) Watermarker](https://github.com/resemble-ai/perth) - imperceptible neural watermarks that survive MP3 compression, audio editing, and common manipulations while maintaining nearly 100% detection accuracy.


## Watermark extraction

You can look for the watermark using the following script.

```python
import perth
import librosa

AUDIO_PATH = "YOUR_FILE.wav"

# Load the watermarked audio
watermarked_audio, sr = librosa.load(AUDIO_PATH, sr=None)

# Initialize watermarker (same as used for embedding)
watermarker = perth.PerthImplicitWatermarker()

# Extract watermark
watermark = watermarker.get_watermark(watermarked_audio, sample_rate=sr)
print(f"Extracted watermark: {watermark}")
# Output: 0.0 (no watermark) or 1.0 (watermarked)
```


# Official Discord

👋 Join us on [Discord](https://discord.gg/rJq9cRJBJ6) and let's build something awesome together!

# Disclaimer
Don't use this model to do bad things. Prompts are sourced from freely available data on the internet.
