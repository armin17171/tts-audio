"""
API FastAPI del servizio tts-audio.

Endpoint:
  GET  /api/voices              -> elenco lingue/voci disponibili
  POST /api/synthesize          -> avvia un job, restituisce job_id
  GET  /api/jobs/{job_id}       -> stato e avanzamento del job
  GET  /api/jobs/{job_id}/audio -> scarica/ascolta l'MP3 generato
La pagina web è servita su "/".
"""
import os
import shutil
import tempfile
import threading
import uuid

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

import tts
import voices

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
STATIC_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static")
os.makedirs(OUTPUT_DIR, exist_ok=True)

app = FastAPI(title="tts-audio")

jobs = {}
jobs_lock = threading.Lock()


class SynthRequest(BaseModel):
    text: str
    voice: str


def _set_job(job_id, **kwargs):
    with jobs_lock:
        if job_id in jobs:
            jobs[job_id].update(kwargs)


def _run_job(job_id, text, voice_key):
    tmpdir = tempfile.mkdtemp(prefix="tts_")
    try:
        _set_job(job_id, state="running", progress=1, message="Preparazione…")

        def dl_cb(done, total, rel):
            pct = int(done / total * 100) if total else 0
            _set_job(job_id,
                     message=f"Scarico la voce… {pct}%",
                     progress=max(1, int(pct * 0.15)))

        model_path = voices.ensure_voice(voice_key, progress_cb=dl_cb)

        chunks = tts.split_text(text)
        n = len(chunks)
        if n == 0:
            raise ValueError("Il testo è vuoto.")
        _set_job(job_id, total_chunks=n,
                 message=f"Genero l'audio ({n} parti)…", progress=15)

        wavs = []
        for i, chunk in enumerate(chunks):
            wav_path = os.path.join(tmpdir, f"part_{i:05d}.wav")
            tts.piper_synthesize(model_path, chunk, wav_path)
            wavs.append(wav_path)
            progress = 15 + int((i + 1) / n * 75)
            _set_job(job_id, progress=progress,
                     message=f"Genero l'audio… parte {i + 1}/{n}")

        _set_job(job_id, progress=92, message="Unisco l'audio…")
        combined = os.path.join(tmpdir, "combined.wav")
        tts.concat_wavs(wavs, combined)

        _set_job(job_id, progress=96, message="Converto in MP3…")
        mp3_path = os.path.join(OUTPUT_DIR, f"{job_id}.mp3")
        tts.wav_to_mp3(combined, mp3_path)

        _set_job(job_id, state="done", progress=100,
                 message="Completato!", mp3=mp3_path)
    except Exception as exc:  # noqa: BLE001 — vogliamo riportare ogni errore all'utente
        _set_job(job_id, state="error", message=f"Errore: {exc}", error=str(exc))
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


@app.get("/api/voices")
def api_voices():
    try:
        return {"voices": voices.list_voices()}
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(500, f"Impossibile caricare il catalogo voci: {exc}")


@app.post("/api/synthesize")
def api_synthesize(req: SynthRequest):
    if not req.text.strip():
        raise HTTPException(400, "Il testo è vuoto.")
    if not req.voice.strip():
        raise HTTPException(400, "Nessuna voce selezionata.")
    job_id = uuid.uuid4().hex
    with jobs_lock:
        jobs[job_id] = {"state": "queued", "progress": 0,
                        "message": "In coda…", "voice": req.voice}
    thread = threading.Thread(target=_run_job,
                              args=(job_id, req.text, req.voice), daemon=True)
    thread.start()
    return {"job_id": job_id}


@app.get("/api/jobs/{job_id}")
def api_job(job_id):
    with jobs_lock:
        job = jobs.get(job_id)
        if job is None:
            raise HTTPException(404, "Job non trovato.")
        out = {k: v for k, v in job.items() if k != "mp3"}
    out["job_id"] = job_id
    out["ready"] = out.get("state") == "done"
    return out


@app.get("/api/jobs/{job_id}/audio")
def api_audio(job_id):
    with jobs_lock:
        job = jobs.get(job_id)
    if not job or job.get("state") != "done" or not job.get("mp3"):
        raise HTTPException(404, "Audio non ancora pronto.")
    return FileResponse(job["mp3"], media_type="audio/mpeg", filename="audio.mp3")


# La pagina web statica (montata per ultima, così non copre le rotte /api).
app.mount("/", StaticFiles(directory=STATIC_DIR, html=True), name="static")
