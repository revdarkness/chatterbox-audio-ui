#!/usr/bin/env python3
"""
Debug script to test UI components
"""

# Test imports
print("Testing imports...")

try:
    import torch
    TORCH_AVAILABLE = True
    DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"[OK] PyTorch available: {torch.__version__}, CUDA: {torch.cuda.is_available()}")
except ImportError as e:
    TORCH_AVAILABLE = False
    DEVICE = "cpu"
    print(f"[ERROR] PyTorch not available: {e}")

try:
    from chatterbox.tts import ChatterboxTTS
    CHATTERBOX_AVAILABLE = True
    print("[OK] ChatterboxTTS available")
except ImportError as e:
    CHATTERBOX_AVAILABLE = False
    print(f"[ERROR] ChatterboxTTS not available: {e}")

print(f"Final flags: TORCH_AVAILABLE={TORCH_AVAILABLE}, CHATTERBOX_AVAILABLE={CHATTERBOX_AVAILABLE}")
print(f"Device: {DEVICE}")

# Test model loading
if TORCH_AVAILABLE and CHATTERBOX_AVAILABLE:
    print("Loading model...")
    try:
        model = ChatterboxTTS.from_pretrained(DEVICE)
        print("[OK] Model loaded successfully!")
        
        # Test generation
        text = "Hello, this is a test."
        print(f"Generating audio for: '{text}'")
        wav = model.generate(text)
        print(f"[OK] Audio generated! Shape: {wav.shape}")
        
    except Exception as e:
        print(f"[ERROR] Model loading/generation failed: {e}")
else:
    print("[ERROR] Cannot test model loading - dependencies missing")

print("Debug completed!")