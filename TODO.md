# TODO — tts-audio

Elenco dettagliato delle task del progetto. Aggiornato man mano: ogni task completata viene spuntata `[x]` con una breve nota.

Legenda: `[ ]` da fare · `[~]` in corso · `[x]` completata

---

## Fase 0 — Setup repository e documentazione
- [x] Verificare ambiente (Docker, ffmpeg, Python, gh) — *Docker ok, ffmpeg da installare nel container, gh installato come binario utente*
- [x] Autenticazione GitHub (`armin17171`)
- [x] Creare `TODO.md`, `README.md`, `CLAUDE.md` iniziali
- [ ] Inizializzare git e creare il repository su GitHub
- [ ] Primo commit + push della documentazione

## Fase 1 — Scheletro del progetto
- [ ] Creare struttura cartelle (`app/`, `app/static/`, `docs/`)
- [ ] `requirements.txt` con le dipendenze Python
- [ ] `.gitignore` e `.dockerignore`

## Fase 2 — Backend TTS (Piper)
- [ ] `voices.py`: catalogo lingue/voci + download modelli on-demand da HuggingFace, con cache su volume
- [ ] `tts.py`: suddivisione del testo in pezzi (chunking per frasi), sintesi con Piper, unione audio
- [ ] Conversione finale in MP3 con ffmpeg
- [ ] `main.py`: API FastAPI (endpoint lingue/voci, avvio job, stato/progresso, download/stream audio)
- [ ] Gestione job lunghi con avanzamento in tempo reale

## Fase 3 — Interfaccia web
- [ ] `index.html`: incolla testo o carica file `.txt`
- [ ] Selezione lingua + voce (popolata dall'API)
- [ ] Pulsante "Genera" + barra di avanzamento
- [ ] Player audio integrato + pulsante download MP3

## Fase 4 — Docker
- [ ] `Dockerfile` (Python + Piper + ffmpeg)
- [ ] `docker-compose.yml` (porta 8000, volume per i modelli)
- [ ] Build dell'immagine

## Fase 5 — Test reali (requisito: tutto provato prima della consegna)
- [ ] Avviare il container con `docker compose up`
- [ ] Test generazione audio in italiano
- [ ] Test generazione audio in un'altra lingua (verifica download on-demand)
- [ ] Test testo lungo (simulazione ~20 pagine) + verifica barra di avanzamento
- [ ] Verifica MP3 valido (riproducibile) e download dal browser
- [ ] Verifica che i modelli scaricati persistano (riavvio container senza ri-download)

## Fase 6 — Documentazione finale e consegna
- [ ] Completare `README.md` (guida passo-passo per amici non tecnici)
- [ ] Aggiornare `CLAUDE.md` con architettura definitiva
- [ ] Commit + push finale
- [ ] Istruzioni di condivisione per gli amici
