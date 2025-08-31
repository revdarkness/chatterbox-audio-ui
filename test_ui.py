import gradio as gr

def process_audio(audio_input, text_input):
    if audio_input is None:
        return None, "No audio recorded"
    
    # Just return some info about the recorded audio
    sample_rate, audio_data = audio_input
    duration = len(audio_data) / sample_rate
    return None, f"Recorded {duration:.2f} seconds of audio at {sample_rate}Hz with text: '{text_input}'"

with gr.Blocks(title="Audio Recording Test") as demo:
    gr.Markdown("# 🎤 Audio Recording Test")
    
    with gr.Row():
        with gr.Column():
            audio_input = gr.Audio(sources=["microphone"], type="numpy", label="Record Audio")
            text_input = gr.Textbox(label="Enter text", value="Hello world!")
            process_btn = gr.Button("Process Audio")
        
        with gr.Column():
            audio_output = gr.Audio(label="Output (will be None for now)")
            status_output = gr.Textbox(label="Status", interactive=False)
    
    process_btn.click(
        fn=process_audio,
        inputs=[audio_input, text_input],
        outputs=[audio_output, status_output]
    )

if __name__ == "__main__":
    print("Starting test UI...")
    demo.launch(share=True)