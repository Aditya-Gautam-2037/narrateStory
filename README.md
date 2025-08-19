KidsStoryBook - Narration scaffold

What this does
- Converts specified PDF pages to images.
- Runs Tesseract OCR to extract text.
- Uses a local `voice_cloning.py` helper (ChatterboxTTS) to generate narration audio.
- Creates an MP4 slideshow (moviepy) with transitions and per-page narration.

Quick setup (Windows, in your Python environment)

1) Install system Tesseract (required by pytesseract):
   - Download from: https://github.com/tesseract-ocr/tesseract
   - Ensure tesseract is on PATH.

2) Install Python dependencies:

```bash
pip install -r requirements.txt
```

Run the example
- Edit `narrate_storybook.py` to set `PDF_PATH`, `VOICE_SAMPLE`, and page range if needed.
- Then run:

```bash
python narrate_storybook.py
```

Notes
- `voice_cloning.py` is placed next to `narrate_storybook.py` so imports are local.
- If you use a different Python interpreter in VS Code, install packages in that environment.
- `chatterbox` may have additional installation steps or model downloads; consult Chatterbox docs if the import fails.
