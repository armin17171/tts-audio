# 🔊 tts-audio

Trasforma un testo — anche un **libro intero** — in un file audio (**MP3**), direttamente dal tuo browser.
Funziona su **qualsiasi computer** (Windows, Mac, Linux): l'unico requisito è avere **Docker** installato.

- 🆓 **Gratis e offline**: usa il motore vocale open-source [Piper](https://github.com/rhasspy/piper). Nessun account, nessuna chiave API, nessun costo.
- 🌍 **Multilingua**: scegli la lingua e la voce; il modello vocale viene scaricato automaticamente al primo utilizzo e poi riusato (anche senza internet).
- 🖥️ **Semplice**: si usa da una pagina web. Incolli il testo o carichi un file, premi un pulsante, ascolti e scarichi l'MP3.
- 📚 **Pensato per testi lunghi**: fino a ~20 pagine, con barra di avanzamento.

> ⏳ **Stato del progetto:** in costruzione. L'avanzamento dettagliato è in [`TODO.md`](./TODO.md).

---

## ✅ Requisiti

L'unica cosa che devi installare è **Docker**:

- **Windows / Mac:** [Docker Desktop](https://www.docker.com/products/docker-desktop/)
- **Linux:** [Docker Engine](https://docs.docker.com/engine/install/) + il plugin `docker compose`

Per verificare che funzioni, apri un terminale e scrivi:
```bash
docker --version
```

---

## 🚀 Come si usa (in 2 passi)

1. **Scarica il progetto** e avvialo:
   ```bash
   git clone https://github.com/armin17171/tts-audio.git
   cd tts-audio
   docker compose up
   ```
   (La prima volta Docker prepara tutto: può richiedere qualche minuto.)

2. **Apri il browser** all'indirizzo:
   ```
   http://localhost:8000
   ```
   Incolla il testo o carica un file `.txt`, scegli la lingua e la voce, premi **Genera**, poi ascolta e scarica il tuo MP3. 🎧

Per fermarlo: premi `Ctrl+C` nel terminale (oppure `docker compose down`).

---

## ❓ Domande frequenti

**Devo saper programmare?** No. Ti basta installare Docker e copiare i due comandi qui sopra.

**Serve internet?** Solo la prima volta che usi una lingua (per scaricare la voce). Dopo funziona anche offline.

**Dove finiscono gli audio?** Li scarichi direttamente dal browser quando la generazione è finita.

**Serve una scheda grafica potente?** No, funziona su un normale PC con CPU.

---

## 🧩 Come è fatto (per i curiosi)

- **Backend:** Python + [FastAPI](https://fastapi.tiangolo.com/), voce con [Piper](https://github.com/rhasspy/piper), conversione MP3 con [ffmpeg](https://ffmpeg.org/).
- **Frontend:** una semplice pagina web (HTML/JS).
- **Confezionamento:** Docker + Docker Compose.

Dettagli tecnici e note di sviluppo in [`CLAUDE.md`](./CLAUDE.md).

---

## 📄 Licenza

Distribuito con licenza MIT — vedi [`LICENSE`](./LICENSE).
