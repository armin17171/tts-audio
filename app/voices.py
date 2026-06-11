"""
Catalogo lingue/voci Piper + download dei modelli on-demand.

Il catalogo ufficiale (voices.json) viene scaricato da HuggingFace la prima
volta e messo in cache nella cartella dei modelli (volume Docker). I singoli
modelli vocali vengono scaricati solo quando servono e poi riusati.
"""
import json
import os
import threading

import requests

MODELS_DIR = os.environ.get("MODELS_DIR", "/models")
VOICES_JSON_URL = "https://huggingface.co/rhasspy/piper-voices/resolve/main/voices.json"
HF_BASE = "https://huggingface.co/rhasspy/piper-voices/resolve/main/"

_catalog = None
_lock = threading.Lock()


def _catalog_path():
    return os.path.join(MODELS_DIR, "voices.json")


def get_catalog(force=False):
    """Restituisce il catalogo voci (dict). Lo scarica/mette in cache se serve."""
    global _catalog
    with _lock:
        if _catalog is not None and not force:
            return _catalog
        os.makedirs(MODELS_DIR, exist_ok=True)
        path = _catalog_path()
        if force or not os.path.exists(path):
            resp = requests.get(VOICES_JSON_URL, timeout=60)
            resp.raise_for_status()
            with open(path, "wb") as fh:
                fh.write(resp.content)
        with open(path, "r", encoding="utf-8") as fh:
            _catalog = json.load(fh)
        return _catalog


def list_voices():
    """Lista semplificata delle voci, per popolare l'interfaccia."""
    catalog = get_catalog()
    voices = []
    for key, info in catalog.items():
        lang = info.get("language", {})
        voices.append({
            "key": key,
            "name": info.get("name", key),
            "quality": info.get("quality", ""),
            "language_code": lang.get("code", ""),
            "language_native": lang.get("name_native", ""),
            "language_english": lang.get("name_english", ""),
            "country": lang.get("country_english", ""),
            "num_speakers": info.get("num_speakers", 1),
            "downloaded": is_downloaded(key),
        })
    return voices


def _voice_files(key):
    catalog = get_catalog()
    if key not in catalog:
        raise ValueError(f"Voce sconosciuta: {key}")
    return list(catalog[key]["files"].keys())


def _onnx_relpath(key):
    for rel in _voice_files(key):
        if rel.endswith(".onnx"):
            return rel
    return None


def _local_path(relpath):
    return os.path.join(MODELS_DIR, relpath)


def is_downloaded(key):
    try:
        rel = _onnx_relpath(key)
    except ValueError:
        return False
    return rel is not None and os.path.exists(_local_path(rel))


def ensure_voice(key, progress_cb=None):
    """Scarica (se serve) i file della voce e restituisce il path del .onnx."""
    rel_onnx = _onnx_relpath(key)
    if rel_onnx is None:
        raise ValueError(f"Nessun modello .onnx per la voce: {key}")

    targets = [r for r in _voice_files(key)
               if r.endswith(".onnx") or r.endswith(".onnx.json")]
    for rel in targets:
        dst = _local_path(rel)
        if os.path.exists(dst):
            continue
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        url = HF_BASE + rel
        tmp = dst + ".part"
        with requests.get(url, stream=True, timeout=300) as resp:
            resp.raise_for_status()
            total = int(resp.headers.get("content-length", 0))
            done = 0
            with open(tmp, "wb") as fh:
                for chunk in resp.iter_content(chunk_size=1 << 16):
                    if not chunk:
                        continue
                    fh.write(chunk)
                    done += len(chunk)
                    if progress_cb and total:
                        progress_cb(done, total, rel)
        os.replace(tmp, dst)
    return _local_path(rel_onnx)
