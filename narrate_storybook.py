import os
from pdf2image import convert_from_path
import pytesseract
from moviepy import ImageClip, AudioFileClip, concatenate_videoclips
from voice_cloning import generate_voice

PDF_PATH = r"TheTaleOfMelonCity.pdf"
VOICE_SAMPLE = r"AnneHathwayVoice.m4a"
OUTPUT_DIR = "storybook_output"
START_PAGE = 2
END_PAGE = 10
DELAY_BEFORE_NARRATION = 1.5  # seconds
VIDEO_OUTPUT = "TheTaleOfMelonCity_narrated.mp4"

os.makedirs(OUTPUT_DIR, exist_ok=True)

# Step 1: Convert PDF pages to images
print("Converting PDF pages to images...")
POPPLER_PATH = r"C:\Users\ORYH1\Downloads\Release-25.07.0-0\poppler-25.07.0\Library\bin"
images = convert_from_path(PDF_PATH, first_page=START_PAGE, last_page=END_PAGE, poppler_path=POPPLER_PATH)

clips = []
for idx, img in enumerate(images, start=START_PAGE):
    img_path = os.path.join(OUTPUT_DIR, f"page_{idx}.png")
    img.save(img_path)
    print(f"Saved image: {img_path}")

    # Step 2: OCR to extract text
    print(f"Extracting text from page {idx}...")
    text = pytesseract.image_to_string(img)
    if not text.strip():
        print(f"No text found on page {idx}, skipping.")
        continue

    # Step 3: Generate narration audio
    audio_path = os.path.join(OUTPUT_DIR, f"page_{idx}_narration.wav")
    generate_voice(
        text,
        output_path=audio_path,
        audio_prompt_path=VOICE_SAMPLE,
        exaggeration=0.10,
        cfg_weight=1.0
    )

    # Step 4: Create video clip for this page
    img_clip = ImageClip(img_path).with_duration(DELAY_BEFORE_NARRATION)
    audio_clip = AudioFileClip(audio_path)
    narration_clip = ImageClip(img_path).with_duration(audio_clip.duration).with_audio(audio_clip)
    # Add transition (fadein) - using cross_fadein for newer moviepy
    try:
        narration_clip = narration_clip.fadein(0.8)
    except AttributeError:
        # Skip fade effect if method doesn't exist in this moviepy version
        pass
    # Concatenate delay and narration
    page_clip = concatenate_videoclips([img_clip, narration_clip])
    clips.append(page_clip)

# Step 5: Concatenate all clips and export
if clips:
    final_video = concatenate_videoclips(clips, method="compose")
    final_video.write_videofile(VIDEO_OUTPUT, fps=24)
    print(f"Video saved as {VIDEO_OUTPUT}")
else:
    print("No clips to combine. Check OCR and page range.")
