import re, torch, glob
from transformers import MarianMTModel, MarianTokenizer
import gradio as gr

# -------------------------
# Load model once at startup
# -------------------------
device = "cuda" if torch.cuda.is_available() else "cpu"
model_name = "Helsinki-NLP/opus-mt-tc-big-en-pt"
tokenizer = MarianTokenizer.from_pretrained(model_name)
model = MarianMTModel.from_pretrained(model_name).to(device)
model.eval()


def translate_srt_file(file_obj, progress=gr.Progress(track_tqdm=True)):
    """
    Translate an uploaded .srt file to Portuguese while showing progress.
    Returns a downloadable file path.
    """
    input_path = file_obj.name
    output_path = input_path.replace(".srt", "_PT.srt")

    # Read file (try utf-8, fallback latin-1)
    try:
        with open(input_path, "r", encoding="utf-8") as f:
            lines = f.read().splitlines()
    except UnicodeDecodeError:
        with open(input_path, "r", encoding="latin-1") as f:
            lines = f.read().splitlines()

    translated_lines = []
    buffer = []
    batch_size = 64

    # Translation loop with progress bar
    for i, line in enumerate(progress.tqdm(lines, desc="Translating")):
        if not line.strip() or re.match(r"^\d+$", line) or "-->" in line:
            if buffer:
                encoded = tokenizer(buffer, return_tensors="pt",
                                    padding=True, truncation=True).to(device)
                with torch.no_grad():
                    out = model.generate(**encoded)
                decoded = [tokenizer.decode(t, skip_special_tokens=True) for t in out]
                translated_lines.extend(decoded)
                buffer = []
            translated_lines.append(line)
        else:
            buffer.append(line)

    # Remaining buffered lines
    if buffer:
        encoded = tokenizer(buffer, return_tensors="pt",
                            padding=True, truncation=True).to(device)
        with torch.no_grad():
            out = model.generate(**encoded)
        decoded = [tokenizer.decode(t, skip_special_tokens=True) for t in out]
        translated_lines.extend(decoded)

    # Save translated SRT
    with open(output_path, "w", encoding="utf-8") as f:
        for l in translated_lines:
            f.write(l + "\n")

    return output_path


demo = gr.Interface(
    fn=translate_srt_file,
    inputs=gr.File(label="Upload SRT File", file_types=[".srt"]),
    outputs=gr.File(label="Download Translated File"),  # <- this IS the download button
    title="English → Portuguese SRT Translator",
    description="Upload an .srt subtitle file and download the Portuguese translation.",
    allow_flagging="never",  # <---- disables the Flag button
)

if __name__ == "__main__":
    demo.launch()
