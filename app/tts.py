"""
Logica di sintesi: suddivisione del testo, sintesi con Piper, unione audio,
conversione in MP3.
"""
import re
import subprocess
import wave


def split_text(text, max_chars=800):
    """Divide il testo in pezzi gestibili, rispettando le frasi.

    Restituisce una lista di stringhe, ognuna lunga al massimo ~max_chars,
    senza spezzare le parole quando possibile.
    """
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    # Spezza su fine frase (. ! ? : ;) o su andate a capo.
    parts = re.split(r"(?<=[\.\!\?\:\;])\s+|\n+", text)
    parts = [p.strip() for p in parts if p and p.strip()]

    chunks = []
    cur = ""
    for part in parts:
        if len(part) > max_chars:
            # Frase molto lunga: la spezzo a forza.
            if cur:
                chunks.append(cur)
                cur = ""
            for i in range(0, len(part), max_chars):
                chunks.append(part[i:i + max_chars])
            continue
        if not cur:
            cur = part
        elif len(cur) + 1 + len(part) <= max_chars:
            cur = cur + " " + part
        else:
            chunks.append(cur)
            cur = part
    if cur:
        chunks.append(cur)
    return chunks


def piper_synthesize(model_path, text, out_wav):
    """Sintetizza un pezzo di testo in un file WAV usando Piper."""
    proc = subprocess.run(
        ["piper", "--model", model_path, "--output_file", out_wav],
        input=text.encode("utf-8"),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    if proc.returncode != 0:
        raise RuntimeError(
            "Errore Piper: " + proc.stderr.decode("utf-8", errors="ignore")
        )


def concat_wavs(wav_paths, out_path):
    """Concatena più WAV (stesso formato) in un unico WAV."""
    if not wav_paths:
        raise ValueError("Nessun audio da unire.")
    with wave.open(wav_paths[0], "rb") as first:
        params = first.getparams()
    with wave.open(out_path, "wb") as out:
        out.setparams(params)
        for wav_path in wav_paths:
            with wave.open(wav_path, "rb") as w:
                out.writeframes(w.readframes(w.getnframes()))


def wav_to_mp3(wav_path, mp3_path):
    """Converte un WAV in MP3 con ffmpeg."""
    proc = subprocess.run(
        ["ffmpeg", "-y", "-i", wav_path,
         "-codec:a", "libmp3lame", "-qscale:a", "4", mp3_path],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    if proc.returncode != 0:
        raise RuntimeError(
            "Errore ffmpeg: " + proc.stderr.decode("utf-8", errors="ignore")
        )
