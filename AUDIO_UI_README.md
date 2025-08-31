# 🎤 Chatterbox Audio Recording UI

A comprehensive web interface for recording audio and generating text-to-speech using the Chatterbox TTS model with voice cloning capabilities.

## Features

- **🎙️ Voice Recording & Cloning**: Record your voice directly in the browser and use it as a voice prompt for TTS generation
- **📁 File Upload**: Upload existing audio files to use as voice prompts
- **🗣️ Basic TTS**: Generate speech without voice prompts using the default Chatterbox voice
- **⚙️ Advanced Controls**: Fine-tune generation with exaggeration, temperature, CFG weight, and other parameters
- **🌐 Web Interface**: Easy-to-use Gradio-based interface accessible from any browser

## Quick Start

1. **Install Dependencies** (if not already installed):
   ```bash
   pip install gradio soundfile
   ```

2. **Run the Interface**:
   ```bash
   python audio_recording_ui.py
   ```
   
   Or use the launcher:
   ```bash
   python run_recording_ui.py
   ```

3. **Access the Interface**:
   - Open your browser and go to the URL displayed in the terminal (typically `http://localhost:7860`)
   - The interface will also be available via a shareable link if running with `share=True`

## Usage Guide

### Voice Recording & Cloning Tab
1. **Record Your Voice**: Click the microphone button to start/stop recording
2. **Enter Text**: Type the text you want to synthesize with your voice
3. **Generate**: Click "Generate TTS with Recorded Voice"
4. **Listen**: The output audio will use characteristics from your recorded voice

### File Upload Tab
1. **Upload Audio**: Select an audio file from your device
2. **Enter Text**: Type the text for synthesis
3. **Generate**: Click "Generate TTS with Uploaded Audio"

### Basic TTS Tab
1. **Enter Text**: Type any text you want to synthesize
2. **Generate**: Click "Generate Basic TTS" for default voice synthesis

## Advanced Settings

- **Exaggeration** (0.25-2.0): Controls voice expressiveness (default: 0.5)
- **CFG Weight** (0.0-1.0): Controls pacing and adherence to prompt (default: 0.5)
- **Temperature** (0.05-5.0): Controls randomness in generation (default: 0.8)
- **Min P** (0.0-1.0): Modern sampling parameter (default: 0.05)
- **Top P** (0.0-1.0): Classic sampling parameter (default: 1.0)
- **Repetition Penalty** (1.0-2.0): Reduces repetitive output (default: 1.2)
- **Random Seed**: Set to non-zero for reproducible results

## Tips for Best Results

- **Recording Quality**: Use a quiet environment and speak clearly
- **Recording Length**: 3-10 seconds of clear speech works best for voice prompts
- **Text Length**: Keep synthesized text under 300 characters for optimal performance
- **Voice Matching**: The generated voice will approximate your recorded voice characteristics
- **Exaggeration**: Try different exaggeration values - lower values (0.3) for natural speech, higher (0.7+) for dramatic effect

## Technical Details

- **Model**: Uses the Chatterbox TTS model with voice cloning capabilities
- **Audio Format**: Supports WAV, MP3, and other common audio formats
- **Device Support**: Automatically detects and uses CUDA, MPS, or CPU
- **Browser Compatibility**: Works with modern browsers supporting WebRTC for microphone access

## Troubleshooting

- **Model Loading Issues**: Ensure you have sufficient GPU memory or the model will fall back to CPU
- **Microphone Access**: Grant microphone permissions when prompted by your browser
- **Audio Quality**: For best voice cloning results, use high-quality audio recordings
- **Dependencies**: Run `pip install gradio soundfile torch torchaudio` if you encounter import errors

## File Structure

- `audio_recording_ui.py`: Main interface application
- `run_recording_ui.py`: Simple launcher script with dependency checking
- `AUDIO_UI_README.md`: This documentation file

## Integration with Chatterbox

This UI integrates seamlessly with the existing Chatterbox TTS system:
- Uses the same `ChatterboxTTS.from_pretrained()` model loading
- Supports all Chatterbox generation parameters
- Compatible with existing audio processing pipeline
- Maintains the same high-quality output as the original examples