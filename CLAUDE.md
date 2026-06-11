# CLAUDE.md — note di progetto per Claude Code

Questo file è la memoria tecnica del repository: descrive **cos'è**, **come è strutturato**, **scelte e vincoli**, e va **tenuto aggiornato** a ogni cambiamento importante. Serve a chiunque (umano o Claude) riprenda il progetto.

---

## Obiettivo
Servizio **Text-to-Speech** portabile via **Docker** per convertire testi lunghi (fino a ~20 pagine, anche un libro) in **MP3**. Pensato per essere condiviso con amici con PC diversi: unico requisito è avere Docker installato.

## Requisiti decisi col proprietario (armin17171 / fra@fastmail.com)
- **Motore voce:** offline/open-source → **Piper** (CPU, nessuna API key, nessun costo).
- **Lingue:** multilingua, modelli **scaricati on-demand** al primo uso e messi in **cache su volume Docker**.
- **Interfaccia:** **pagina web** nel browser (per amici non tecnici).
- **Output:** **MP3**, sia **ascolto nel browser** sia **download**.
- **Hardware target:** PC normali, **solo CPU** (niente GPU).
- **Dimensione testi:** fino a ~20 pagine, con **barra di avanzamento**.

## Stack tecnico
- **Backend:** Python 3.x + FastAPI + Uvicorn.
- **TTS:** Piper (binario o pacchetto `piper-tts`), modelli ONNX da `rhasspy/piper-voices` (HuggingFace).
- **Audio:** Piper produce WAV → unione dei pezzi → conversione in MP3 con **ffmpeg**.
- **Frontend:** una pagina statica `app/static/index.html` (HTML + JS vanilla).
- **Confezionamento:** `Dockerfile` + `docker-compose.yml`. Porta esposta **8000**. Volume per cache modelli.

## Struttura del repository
```
tts-audio/
├── README.md            # guida per gli utenti (amici non tecnici)
├── CLAUDE.md            # questo file: note tecniche/di progetto
├── TODO.md              # avanzamento task (aggiornato a ogni step)
├── LICENSE              # MIT
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
├── .gitignore
├── .dockerignore
└── app/
    ├── main.py          # API FastAPI (lingue, job, progresso, audio)
    ├── tts.py           # chunking testo + sintesi Piper + unione audio + MP3
    ├── voices.py        # catalogo lingue/voci + download on-demand con cache
    └── static/
        └── index.html   # interfaccia web
```

## Scelte architetturali / note
- **Chunking:** i testi lunghi vengono divisi in frasi/paragrafi; ogni pezzo è sintetizzato separatamente e poi i WAV vengono concatenati. Evita problemi di memoria e permette di riportare il **progresso**.
- **Progresso:** generazione gestita come "job" con stato interrogabile dall'interfaccia (polling o SSE), così la barra di avanzamento è reale.
- **Cache modelli:** i modelli Piper vengono salvati in una cartella montata come volume (`/models` o simile) per non riscaricarli a ogni avvio → funziona offline dopo il primo uso.
- **MP3:** ffmpeg deve essere installato dentro l'immagine Docker (non presente di default).

## Ambiente di sviluppo/test (macchina attuale)
- Docker 29.x + Docker Compose v5 presenti, daemon attivo, utente nel gruppo `docker`.
- `ffmpeg` NON presente sull'host → verrà installato **dentro il container**.
- Python 3.14 sull'host (ma la versione che conta è quella nel container).
- `gh` non era installato → installato come binario utente in `~/.local/bin`. Autenticazione via `GH_TOKEN` (token con scope `repo`).

## Stato attuale
Vedi [`TODO.md`](./TODO.md) per l'avanzamento puntuale. In fase iniziale: documentazione e setup repo.

## Promemoria operativi
- **Tutto va testato davvero** prima di considerarlo fatto (requisito esplicito del proprietario): build immagine + generazione audio reale in più lingue + verifica MP3 e barra di avanzamento.
- Aggiornare `TODO.md` a ogni task completata e `CLAUDE.md` a ogni scelta architetturale rilevante.
