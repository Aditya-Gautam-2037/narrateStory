"""Local voice cloning helper using ChatterboxTTS.

Place this file in the same folder as `narrate_storybook.py` and call
`from voice_cloning import generate_voice`.

This mirrors your existing voiceCloning.py but lives in this project folder.
"""

import torch
import torchaudio as ta
from chatterbox.tts import ChatterboxTTS


def generate_voice(text, output_path="output.wav", audio_prompt_path=None, exaggeration=0.5, cfg_weight=0.5, device=None):
    """Generate a WAV file from `text` using ChatterboxTTS.

    Args:
        text (str): Input text to synthesize.
        output_path (str): Path to write the WAV file.
        audio_prompt_path (str|None): Path to voice sample for cloning.
        exaggeration (float): Chatterbox parameter to control expressiveness.
        cfg_weight (float): Chatterbox guidance weight.
        device (str|None): Torch device string; autodetected if None.

    Returns:
        str: output_path
    """
    device = device or ("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Initializing ChatterboxTTS on device: {device}")
    model = ChatterboxTTS.from_pretrained(device=device)

    if audio_prompt_path:
        print(f"Cloning voice from: {audio_prompt_path}")
        wav = model.generate(
            text,
            audio_prompt_path=audio_prompt_path,
            exaggeration=exaggeration,
            cfg_weight=cfg_weight,
        )
    else:
        print("Using default voice")
        wav = model.generate(text)

    # Save using torchaudio
    ta.save(output_path, wav, model.sr)
    print(f"Generated audio saved to {output_path}")
    return output_path
