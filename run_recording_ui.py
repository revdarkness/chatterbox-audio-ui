#!/usr/bin/env python3
"""
Simple launcher script for the Chatterbox Audio Recording UI
"""

import sys
import subprocess
import importlib.util

def check_dependencies():
    """Check if required dependencies are installed"""
    required_packages = ['gradio', 'soundfile', 'torch', 'torchaudio']
    missing_packages = []
    
    for package in required_packages:
        spec = importlib.util.find_spec(package)
        if spec is None:
            missing_packages.append(package)
    
    if missing_packages:
        print("Missing required packages:", ", ".join(missing_packages))
        print("Please install them using:")
        print(f"pip install {' '.join(missing_packages)}")
        return False
    
    return True

def main():
    print("🎤 Chatterbox Audio Recording UI Launcher")
    print("=" * 50)
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    # Import and run the UI
    try:
        print("Starting the audio recording interface...")
        import audio_recording_ui
    except ImportError as e:
        print(f"Error: Could not import audio_recording_ui: {e}")
        print("Make sure you're running this from the chatterbox directory")
        sys.exit(1)
    except Exception as e:
        print(f"Error starting interface: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()