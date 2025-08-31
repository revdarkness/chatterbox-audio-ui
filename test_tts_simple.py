#!/usr/bin/env python3
"""
Simple test script to verify TTS functionality
"""

import torch
from chatterbox.tts import ChatterboxTTS

print("Testing TTS functionality...")
print(f"CUDA available: {torch.cuda.is_available()}")
print(f"Device: {'cuda' if torch.cuda.is_available() else 'cpu'}")

# Test model loading
print("Loading ChatterboxTTS model...")
device = "cuda" if torch.cuda.is_available() else "cpu"
model = ChatterboxTTS.from_pretrained(device)
print("Model loaded successfully!")

# Test text generation
text = "Hello, this is a test of the Chatterbox TTS system."
print(f"Generating audio for: '{text}'")

wav = model.generate(text)
print(f"Audio generated successfully! Shape: {wav.shape}, Sample rate: {model.sr}")
print("TTS functionality is working!")