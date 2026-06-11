from gtts import gTTS
import PyPDF2
import os

def read_pdf(file_name):
    base_path = "/storage/emulated/0/Download/"
    full_path = os.path.join(base_path, file_name)

    if not os.path.exists(full_path):
        print(" File not found.")
        return ""

    with open(full_path, 'rb') as f:
        reader = PyPDF2.PdfReader(f)
        text = ""
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
        return text

print("Enter PDF file name (Example: notes.pdf):")
file_name = input().strip()

text = read_pdf(file_name)

if text:
    print("Converting to MP3...")
    tts = gTTS(text=text, lang='en')

    save_path = "/storage/emulated/0/Download/converted_audio.mp3"
    tts.save(save_path)

    print(f" Audio saved at:\n{save_path}")
    print("Open your File Manager and tap on the MP3 file to play.")
