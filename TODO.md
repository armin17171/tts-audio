# TODO — tts-audio

Elenco dettagliato delle task del progetto. Aggiornato man mano: ogni task completata viene spuntata `[x]` con una breve nota.

Legenda: `[ ]` da fare · `[~]` in corso · `[x]` completata

---

## Fase 0 — Setup repository e documentazione
- [x] Verificare ambiente (Docker, ffmpeg, Python, gh) — *Docker ok, ffmpeg da installare nel container, gh installato come binario utente*
- [x] Autenticazione GitHub (`armin17171`)
- [x] Creare `TODO.md`, `README.md`, `CLAUDE.md` iniziali
- [x] Inizializzare git e creare il repository su GitHub — *https://github.com/armin17171/tts-audio*
- [x] Primo commit + push della documentazione

## Fase 1 — Scheletro del progetto
- [x] Creare struttura cartelle (`app/`, `app/static/`)
- [x] `requirements.txt` con le dipendenze Python
- [x] `.gitignore` e `.dockerignore`

## Fase 2 — Backend TTS (Piper)
- [x] `voices.py`: catalogo lingue/voci + download modelli on-demand da HuggingFace, con cache su volume
- [x] `tts.py`: suddivisione del testo in pezzi (chunking per frasi), sintesi con Piper, unione audio
- [x] Conversione finale in MP3 con ffmpeg
- [x] `main.py`: API FastAPI (endpoint lingue/voci, avvio job, stato/progresso, download/stream audio)
- [x] Gestione job lunghi con avanzamento in tempo reale

## Fase 3 — Interfaccia web
- [x] `index.html`: incolla testo o carica file `.txt`
- [x] Selezione lingua + voce (popolata dall'API)
- [x] Pulsante "Genera" + barra di avanzamento
- [x] Player audio integrato + pulsante download MP3

## Fase 4 — Docker
- [x] `Dockerfile` (Python + Piper + ffmpeg)
- [x] `docker-compose.yml` (porta 8000, volume per i modelli)
- [x] Build dell'immagine — *riuscita, python:3.11-slim + piper-tts 1.2.0 + ffmpeg*

## Fase 5 — Test reali (requisito: tutto provato prima della consegna)
- [x] Avviare il container con `docker compose up` — *server attivo su :8000*
- [x] Test generazione audio in italiano — *it_IT-paola-medium, MP3 valido 6,7s*
- [x] Test generazione audio in un'altra lingua (verifica download on-demand) — *en_US-amy-medium, scaricata e generata*
- [x] Test testo lungo (~11.500 caratteri → 15 parti) + verifica barra di avanzamento — *progresso 15→100%, MP3 ~9,5 min*
- [x] Verifica MP3 valido (riproducibile) e download dal browser — *ffprobe ok, endpoint /audio: content-type audio/mpeg*
- [x] Verifica che i modelli scaricati persistano (riavvio container senza ri-download) — *cache nel volume confermata dopo restart*

## Fase 6 — Documentazione finale e consegna
- [x] Completare `README.md` (guida passo-passo per amici non tecnici)
- [x] Aggiornare `CLAUDE.md` con architettura definitiva e risultati dei test
- [x] Commit + push finale
- [ ] Istruzioni di condivisione per gli amici (vedi README)
