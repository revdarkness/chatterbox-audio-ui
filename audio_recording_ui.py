import random
import numpy as np
import gradio as gr
import soundfile as sf
import tempfile
import os
import threading
import time
from pathlib import Path

# Try to import required modules with fallback
try:
    import torch
    TORCH_AVAILABLE = True
    DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
except ImportError:
    TORCH_AVAILABLE = False
    DEVICE = "cpu"
    print("PyTorch not available. Install with: pip install torch torchaudio")

try:
    from chatterbox.tts import ChatterboxTTS
    CHATTERBOX_AVAILABLE = True
    print("ChatterboxTTS imported successfully!")
except ImportError as e:
    CHATTERBOX_AVAILABLE = False
    print(f"Chatterbox TTS import failed: {e}")
    print("This demo will run in UI-only mode.")
except Exception as e:
    CHATTERBOX_AVAILABLE = False
    print(f"Unexpected error importing ChatterboxTTS: {e}")
    print("This demo will run in UI-only mode.")


def set_seed(seed: int):
    if TORCH_AVAILABLE:
        torch.manual_seed(seed)
        torch.cuda.manual_seed(seed)
        torch.cuda.manual_seed_all(seed)
    random.seed(seed)
    np.random.seed(seed)


def load_model():
    """Load the ChatterboxTTS model"""
    print(f"DEBUG load_model: CHATTERBOX_AVAILABLE={CHATTERBOX_AVAILABLE}")
    print(f"DEBUG load_model: TORCH_AVAILABLE={TORCH_AVAILABLE}")
    print(f"DEBUG load_model: DEVICE={DEVICE}")
    
    if not CHATTERBOX_AVAILABLE:
        error_msg = "Chatterbox TTS not available. Please install dependencies."
        print(f"DEBUG load_model: {error_msg}")
        return None, error_msg
    
    if not TORCH_AVAILABLE:
        error_msg = "PyTorch not available. Please install torch and torchaudio."
        print(f"DEBUG load_model: {error_msg}")
        return None, error_msg
    
    try:
        print("DEBUG load_model: Starting model loading...")
        model = ChatterboxTTS.from_pretrained(DEVICE)
        success_msg = f"Model loaded successfully on {DEVICE}!"
        print(f"DEBUG load_model: {success_msg}")
        return model, success_msg
    except Exception as e:
        error_msg = f"Error loading model: {str(e)}"
        print(f"DEBUG load_model: {error_msg}")
        return None, error_msg


def generate_tts(model, text, audio_prompt_path, exaggeration, temperature, seed_num, cfgw, min_p, top_p, repetition_penalty):
    """Generate TTS audio from text and optional voice prompt"""
    # Debug output
    print(f"DEBUG: CHATTERBOX_AVAILABLE={CHATTERBOX_AVAILABLE}, TORCH_AVAILABLE={TORCH_AVAILABLE}")
    print(f"DEBUG: model is None: {model is None}")
    print(f"DEBUG: text='{text}', audio_prompt_path={audio_prompt_path}")
    
    if not CHATTERBOX_AVAILABLE or not TORCH_AVAILABLE:
        return None, f"Dependencies not available: CHATTERBOX={CHATTERBOX_AVAILABLE}, TORCH={TORCH_AVAILABLE}"
    
    if model is None:
        return None, "Model not loaded. Please wait for initialization or check model loading errors."
    
    if not text.strip():
        return None, "Please enter text to synthesize."
    
    try:
        if seed_num != 0:
            set_seed(int(seed_num))

        print("DEBUG: Starting TTS generation...")
        wav = model.generate(
            text,
            audio_prompt_path=audio_prompt_path,
            exaggeration=exaggeration,
            temperature=temperature,
            cfg_weight=cfgw,
        )
        print(f"DEBUG: Generated audio shape: {wav.shape}, dtype: {wav.dtype}")
        
        # Convert to numpy and ensure proper format
        audio_np = wav.squeeze(0).cpu().numpy() if wav.is_cuda else wav.squeeze(0).numpy()
        print(f"DEBUG: Numpy audio shape: {audio_np.shape}, dtype: {audio_np.dtype}")
        print(f"DEBUG: Sample rate: {model.sr}")
        
        # Save to temporary file with better naming
        import tempfile
        import soundfile as sf
        from datetime import datetime
        
        # Create a descriptive filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"chatterbox_tts_{timestamp}.wav"
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.wav', dir=tempfile.gettempdir(), prefix='chatterbox_')
        sf.write(temp_file.name, audio_np, model.sr)
        temp_file.close()
        print(f"DEBUG: Saved audio to {temp_file.name}")
        
        # Return the file path instead of numpy array
        return temp_file.name, f"Audio generated successfully! Saved as {filename}"
    except Exception as e:
        return None, f"Error generating audio: {str(e)}"


def save_audio_file(audio_data, filename_prefix="recording"):
    """Save audio data to a temporary file"""
    if audio_data is None:
        return None, "No audio data to save"
    
    try:
        # Create temporary file
        temp_dir = tempfile.gettempdir()
        timestamp = int(time.time())
        filepath = os.path.join(temp_dir, f"{filename_prefix}_{timestamp}.wav")
        
        # Extract sample rate and audio data
        sample_rate, audio_array = audio_data
        
        # Save audio file
        sf.write(filepath, audio_array, sample_rate)
        return filepath, f"Audio saved to: {filepath}"
    except Exception as e:
        return None, f"Error saving audio: {str(e)}"


def create_download_link(audio_file_path):
    """Create download information for generated audio"""
    if audio_file_path and os.path.exists(audio_file_path):
        file_size = os.path.getsize(audio_file_path) / 1024  # Size in KB
        return f"✅ Audio ready for download! File size: {file_size:.1f} KB"
    return "❌ No audio file available for download"


def process_recorded_audio(recorded_audio, text_input, model, exaggeration, temperature, seed_num, cfgw, min_p, top_p, repetition_penalty):
    """Process recorded audio as voice prompt for TTS generation"""
    if recorded_audio is None:
        return None, "No audio recorded"
    
    try:
        # Save the recorded audio to a temporary file
        temp_file, save_msg = save_audio_file(recorded_audio, "voice_prompt")
        if temp_file is None:
            return None, save_msg
        
        # Use the recorded audio as voice prompt for TTS
        result_audio, gen_msg = generate_tts(
            model, text_input, temp_file, exaggeration, temperature, 
            seed_num, cfgw, min_p, top_p, repetition_penalty
        )
        
        # Clean up temporary file
        try:
            os.unlink(temp_file)
        except:
            pass
            
        return result_audio, f"Generated TTS with recorded voice prompt. {gen_msg}"
    except Exception as e:
        return None, f"Error processing recorded audio: {str(e)}"


# Create the Gradio interface
with gr.Blocks(title="Chatterbox Audio Recording & TTS Interface", theme=gr.themes.Soft()) as demo:
    model_state = gr.State(None)
    
    gr.Markdown("# 🎤 Chatterbox Audio Recording & TTS Interface")
    gr.Markdown("Record your voice to use as a prompt, then generate TTS with that voice characteristic.")
    
    # Add audio playback help
    with gr.Accordion("🎧 Audio Playback Help", open=False):
        gr.Markdown("""
        **Audio Player Features:**
        - 🎵 **Play/Pause**: Click the play button to start/stop audio playback
        - 🔊 **Volume Control**: Adjust volume with the volume slider
        - ⏩ **Seek**: Click anywhere on the progress bar to jump to that time
        - 📥 **Download**: Use the ⬇️ download button to save your generated audio
        - 🔄 **Replay**: Audio loops automatically when it reaches the end
        - 🎚️ **Speed Control**: Right-click player for playback speed options
        
        **Download Options:**
        - **Built-in Download**: Click the ⬇️ button on each audio player
        - **Right-click Save**: Right-click → "Save audio as..." for custom naming
        - **Auto-naming**: Files automatically named with timestamps
        - **High Quality**: WAV format at 24kHz sample rate
        
        **Supported Formats:** WAV (generated), MP3, and other common audio formats
        """)
    
    # Model loading status
    with gr.Row():
        model_status = gr.Textbox(
            label="Model Status", 
            value="Loading model...", 
            interactive=False
        )
    
    with gr.Tabs():
        # Tab 1: Audio Recording & Voice Cloning
        with gr.TabItem("🎙️ Voice Recording & Cloning"):
            with gr.Row():
                with gr.Column():
                    gr.Markdown("### Step 1: Record Your Voice")
                    recorded_audio = gr.Audio(
                        sources=["microphone"], 
                        type="numpy",
                        label="Record Audio (Click to start/stop recording)"
                    )
                    
                    gr.Markdown("### Step 2: Enter Text to Synthesize")
                    text_input = gr.Textbox(
                        value="Hello! This is a test of voice cloning using my recorded voice.",
                        label="Text to synthesize (max 300 characters)",
                        max_lines=3,
                        placeholder="Enter the text you want to synthesize with your recorded voice..."
                    )
                    
                    generate_btn = gr.Button("🎵 Generate TTS with Recorded Voice", variant="primary", size="lg")
                    
                    # Advanced settings
                    with gr.Accordion("⚙️ Advanced Settings", open=False):
                        exaggeration = gr.Slider(0.25, 2, step=0.05, label="Exaggeration", value=0.5)
                        cfg_weight = gr.Slider(0.0, 1, step=0.05, label="CFG Weight (Pace)", value=0.5)
                        temperature = gr.Slider(0.05, 5, step=0.05, label="Temperature", value=0.8)
                        seed_num = gr.Number(value=0, label="Random Seed (0 for random)")
                        min_p = gr.Slider(0.00, 1.00, step=0.01, label="Min P", value=0.05)
                        top_p = gr.Slider(0.00, 1.00, step=0.01, label="Top P", value=1.00)
                        repetition_penalty = gr.Slider(1.00, 2.00, step=0.1, label="Repetition Penalty", value=1.2)
                
                with gr.Column():
                    gr.Markdown("### 🔊 Generated Audio Playback")
                    gr.Markdown("*Click play button to listen to your generated voice*")
                    output_audio = gr.Audio(
                        label="🎵 TTS Output - Click to Play", 
                        show_download_button=True,
                        interactive=True
                    )
                    generation_status = gr.Textbox(
                        label="Generation Status", 
                        interactive=False,
                        placeholder="Status will appear here..."
                    )
                    gr.Markdown("""
                    💡 **Download Options:**
                    - **Click the ⬇️ download button** on the audio player to save
                    - **Right-click the audio** → "Save audio as..." 
                    - **Files are automatically named** with timestamp
                    - **Format**: WAV (24kHz, high quality)
                    """)
        
        # Tab 2: File Upload & TTS
        with gr.TabItem("📁 File Upload & TTS"):
            with gr.Row():
                with gr.Column():
                    gr.Markdown("### Upload Audio File as Voice Prompt")
                    uploaded_audio = gr.Audio(
                        sources=["upload"], 
                        type="filepath",
                        label="Upload Audio File"
                    )
                    
                    text_upload = gr.Textbox(
                        value="This is a test using an uploaded audio file as voice prompt.",
                        label="Text to synthesize",
                        max_lines=3
                    )
                    
                    generate_upload_btn = gr.Button("🎵 Generate TTS with Uploaded Audio", variant="primary")
                
                with gr.Column():
                    gr.Markdown("### 🔊 Generated Audio Playback")
                    output_audio_upload = gr.Audio(
                        label="🎵 TTS Output - Click to Play", 
                        show_download_button=True,
                        interactive=True
                    )
                    status_upload = gr.Textbox(label="Status", interactive=False)
                    gr.Markdown("""
                    📥 **Download Instructions:**
                    - **Use the download button** (⬇️) on the audio player
                    - **Right-click audio** → "Save as..." for custom naming
                    - **High-quality WAV format** preserved
                    """)
        
        # Tab 3: Basic TTS (No Voice Prompt)
        with gr.TabItem("🗣️ Basic TTS"):
            with gr.Row():
                with gr.Column():
                    gr.Markdown("### Generate TTS without Voice Prompt")
                    text_basic = gr.Textbox(
                        value="This is basic text-to-speech without any voice prompting.",
                        label="Text to synthesize",
                        max_lines=3
                    )
                    
                    generate_basic_btn = gr.Button("🎵 Generate Basic TTS", variant="primary")
                
                with gr.Column():
                    gr.Markdown("### 🔊 Generated Audio Playback")
                    output_audio_basic = gr.Audio(
                        label="🎵 TTS Output - Click to Play", 
                        show_download_button=True,
                        interactive=True
                    )
                    status_basic = gr.Textbox(label="Status", interactive=False)
                    gr.Markdown("""
                    🎧 **Audio Controls & Download:**
                    - **Play/Pause**: Click play button
                    - **Volume**: Adjust volume slider  
                    - **Download**: Click ⬇️ button to save audio file
                    - **Quality**: 24kHz WAV format
                    """)
    
    # Load model when interface starts
    demo.load(
        fn=lambda: load_model(), 
        inputs=[], 
        outputs=[model_state, model_status]
    )
    
    # Event handlers
    generate_btn.click(
        fn=process_recorded_audio,
        inputs=[
            recorded_audio, text_input, model_state, exaggeration, 
            temperature, seed_num, cfg_weight, min_p, top_p, repetition_penalty
        ],
        outputs=[output_audio, generation_status]
    )
    
    generate_upload_btn.click(
        fn=lambda audio_file, text, model, exag, temp, seed, cfg, minp, topp, rep: generate_tts(
            model, text, audio_file, exag, temp, seed, cfg, minp, topp, rep
        ),
        inputs=[
            uploaded_audio, text_upload, model_state, exaggeration,
            temperature, seed_num, cfg_weight, min_p, top_p, repetition_penalty
        ],
        outputs=[output_audio_upload, status_upload]
    )
    
    generate_basic_btn.click(
        fn=lambda text, model, exag, temp, seed, cfg, minp, topp, rep: generate_tts(
            model, text, None, exag, temp, seed, cfg, minp, topp, rep
        ),
        inputs=[
            text_basic, model_state, exaggeration, temperature, 
            seed_num, cfg_weight, min_p, top_p, repetition_penalty
        ],
        outputs=[output_audio_basic, status_basic]
    )


if __name__ == "__main__":
    print("Starting Chatterbox Audio Recording & TTS Interface...")
    print(f"Using device: {DEVICE}")
    
    demo.queue(
        max_size=50,
        default_concurrency_limit=1,
    ).launch(
        share=True,
        server_name="0.0.0.0",
        server_port=7860,
        show_error=True
    )