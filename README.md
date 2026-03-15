# 🤖 ChatBot CLI — Multi-Backend AI

Un chatbot interattivo da terminale con UI colorata, memoria della conversazione e **3 backend AI** tra cui scegliere.

Built con **Python** + **Rich** — nessuna dipendenza pesante.

---

## ✨ Funzionalità

- 🔀 **3 backend AI** — Gemini (gratis), Ollama (locale), Anthropic Claude (premium)
- 💬 **Conversazione con memoria** — il bot ricorda tutto quello che hai detto nella sessione
- 🎭 **3 personalità** — Nova (default), Ghost (hacker), Archimede (professore)
- 🎨 **UI ricca nel terminale** — colori, panel, Markdown renderizzato
- ⚡ **Comandi slash** — `/help`, `/clear`, `/reset`, `/history`, `/stats`, `/persona`, `/backend`, `/exit`
- 📊 **Statistiche sessione** — messaggi, parole, durata

---

## 🔀 Backend disponibili

| Backend | Costo | Requisiti |
|---------|-------|-----------|
| 🔵 **Google Gemini** | ✅ Gratis (1500 req/giorno) | API key gratuita su [aistudio.google.com](https://aistudio.google.com/app/apikey) |
| 🟢 **Ollama** | ✅ Gratis (locale, no internet) | App [Ollama](https://ollama.com) installata sul Mac |
| 🟣 **Anthropic Claude** | 💰 A pagamento ($5 credito gratis) | API key su [console.anthropic.com](https://console.anthropic.com) |

> **Consiglio per iniziare:** usa Gemini — gratuito, veloce, nessuna installazione extra.

---

## 🚀 Setup

### 1. Prerequisiti — Python 3.9+

```bash
python3 --version
# Deve mostrare: Python 3.9.x o superiore
```

Se non ce l'hai:
- **Mac**: `brew install python3` (richiede [Homebrew](https://brew.sh))
- **Windows**: scarica da [python.org](https://www.python.org/downloads/)
- **Linux**: `sudo apt install python3 python3-pip`

---

### 2. Clona il repo

```bash
git clone https://github.com/TUO_USERNAME/chatbot-cli.git
cd chatbot-cli
```

---

### 3. Crea un virtual environment (consigliato)

Isola le librerie del progetto dal sistema — buona pratica sempre.

```bash
# Crea l'ambiente virtuale
python3 -m venv venv

# Attivalo
source venv/bin/activate        # Mac / Linux
venv\Scripts\activate           # Windows
```

Il prompt cambierà così — significa che sei dentro:
```
(venv) mattia@Mac:~/chatbot-cli$
```

> Per disattivarlo quando hai finito: `deactivate`

---

### 4. Installa le dipendenze

```bash
python3 -m pip install -r requirements.txt
```

> ⚠️ **Usa sempre `python3 -m pip`** — non `pip` o `pipx`.  
> Su Mac, `pip` spesso punta a Python 2 o non esiste.  
> `pipx` serve per app globali, non per librerie di progetto.

---

### 5. Configura almeno una API key

```bash
cp .env.example .env
```

Apri `.env` con qualsiasi editor e compila **almeno uno** dei backend:

```bash
# OPZIONE A — Gemini gratis (consigliato)
# Key su: https://aistudio.google.com/app/apikey
GEMINI_API_KEY=la-tua-key-qui

# OPZIONE B — Ollama locale (nessuna key, solo app installata)
# Niente da scrivere qui — vedi sezione Ollama sotto

# OPZIONE C — Anthropic Claude
# Key su: https://console.anthropic.com
ANTHROPIC_API_KEY=sk-ant-...
```

> ⚠️ **Non caricare mai `.env` su GitHub** — contiene le tue chiavi segrete.  
> Il file è già in `.gitignore` e non verrà mai caricato automaticamente.

---

### 6. (Solo per Ollama) Installa il modello locale

Se vuoi usare Ollama, dopo aver installato l'app da [ollama.com](https://ollama.com):

```bash
# Scarica il modello (circa 2GB, solo la prima volta)
ollama pull llama3.2

# Avvia il server (oppure apri l'app Ollama dal menu Mac)
ollama serve
```

---

### 7. Avvia il chatbot

```bash
python3 chatbot.py
```

All'avvio vedrai il selettore backend — scegli il numero del backend che hai configurato:

```
  1.  Google Gemini    ✓ pronto    Gratis · 1500 req/giorno
  2.  Ollama (locale)  ✓ pronto    Gratis · gira sul tuo Mac
  3.  Anthropic Claude ✗ ...       A pagamento
```

---

## 🎭 Personalità disponibili

| Comando | Persona | Descrizione |
|---------|---------|-------------|
| `/persona default` | 🤖 Nova | Assistente amichevole e diretto |
| `/persona hacker` | 💀 Ghost | Esperto di sicurezza e programmazione |
| `/persona prof` | 🎓 Archimede | Professore universitario di informatica |

---

## 📖 Comandi

| Comando | Azione |
|---------|--------|
| `/help` | Mostra i comandi disponibili |
| `/clear` | Pulisce la schermata |
| `/reset` | Azzera la conversazione |
| `/history` | Mostra la cronologia messaggi |
| `/stats` | Statistiche della sessione |
| `/persona <nome>` | Cambia personalità |
| `/backend` | Cambia backend AI a runtime |
| `/exit` | Esce dal chatbot |

---

## 📤 Caricare su GitHub (prima volta)

### Prerequisiti Git

Verifica di avere Git installato:

```bash
git --version
# Deve mostrare: git version 2.x.x
```

Se non ce l'hai:
- **Mac**: `brew install git`
- **Windows**: scarica da [git-scm.com](https://git-scm.com)
- **Linux**: `sudo apt install git`

Configura il tuo nome e email (solo la prima volta in assoluto):

```bash
git config --global user.name "Mattia Lazoi"
git config --global user.email "tua@email.com"
```

---

### Crea il repo su GitHub

1. Vai su [github.com](https://github.com) → login
2. Clicca **"New repository"** (pulsante verde in alto a destra)
3. Dai un nome al repo, es. `chatbot-cli`
4. Lascia **Public** se vuoi che sia visibile nel tuo profilo
5. ⚠️ **NON** spuntare "Add a README" — ce l'abbiamo già noi
6. Clicca **"Create repository"**

---

### Carica il progetto (da terminale, nella cartella del progetto)

```bash
# 1. Inizializza Git nella cartella
git init

# 2. Aggiungi tutti i file al stage (preparali per il commit)
git add .

# 3. Verifica cosa sta per essere caricato — .env NON deve comparire
git status

# 4. Crea il primo commit
git commit -m "🤖 First commit — multi-backend AI chatbot"

# 5. Rinomina il branch in 'main' (standard moderno)
git branch -M main

# 6. Collega il repo locale a GitHub
#    (sostituisci TUO_USERNAME e chatbot-cli con i tuoi dati)
git remote add origin https://github.com/TUO_USERNAME/chatbot-cli.git

# 7. Carica tutto
git push -u origin main
```

Visita `https://github.com/TUO_USERNAME/chatbot-cli` — il tuo progetto è online! 🎉

---

### Aggiornare il repo dopo modifiche

```bash
git add .
git commit -m "descrizione breve di cosa hai cambiato"
git push
```

---

### Cosa viene caricato e cosa no

```
chatbot-cli/
├── chatbot.py          ✅ caricato
├── requirements.txt    ✅ caricato
├── .env.example        ✅ caricato  ← template senza key vere
├── .gitignore          ✅ caricato
├── README.md           ✅ caricato
└── .env                ❌ ignorato  ← contiene le tue key segrete
```

---

## 🧠 Come funziona (spiegazione tecnica)

Il chatbot usa il pattern **polimorfismo** — tutti i backend hanno lo stesso metodo `.chiedi()` e il codice principale non sa quale sta usando:

```python
risposta = backend_attivo.chiedi(messages, system_prompt)
# Funziona uguale per Gemini, Ollama e Anthropic
```

La **memoria** della conversazione è una lista Python passata ad ogni chiamata API:

```python
messages = [
    {"role": "user",      "content": "Ciao!"},
    {"role": "assistant", "content": "Ciao! Come posso aiutarti?"},
    {"role": "user",      "content": "Cosa hai detto prima?"},
    # Il modello "ricorda" perché riceve tutta la lista ad ogni chiamata
]
```

---

## 🖥️ Ambienti testati

| Sistema | Stato | Note |
|---------|-------|------|
| macOS Apple Silicon M4 Pro | ✅ Testato | Usa `python3` e `python3 -m pip` |
| macOS Apple Silicon M1/M2/M3 | ✅ Compatibile | Stesse istruzioni |
| macOS Intel | ✅ Compatibile | Stesse istruzioni |
| Linux Ubuntu/Debian | ✅ Compatibile | `sudo apt install python3 python3-pip` se mancante |
| Windows 10/11 | ✅ Compatibile | PowerShell, `venv\Scripts\activate` per il venv |

---

## 🔧 Troubleshooting

**`command not found: pip`**
```bash
python3 -m pip install -r requirements.txt
```

**`command not found: python3`** su Mac
```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
brew install python3
```

**`No module named 'requests'`** o altri moduli mancanti
```bash
# Sei probabilmente fuori dal venv — riattiva e reinstalla
source venv/bin/activate
python3 -m pip install -r requirements.txt
```

**`Nessun backend configurato`** all'avvio
```bash
# Controlla che .env esista e abbia almeno una key valida
cat .env
```

**Gemini risponde con errore 400 o 403**
Chiave non valida — verifica su aistudio.google.com che la key sia attiva.
Se è nuova, aspetta qualche minuto.

**Ollama non raggiungibile**
```bash
ollama serve
# oppure apri l'app Ollama dalla barra in alto del Mac
```

**Caratteri strani o colori non visualizzati**
```bash
TERM=xterm-256color python3 chatbot.py
```

**Git chiede username e password al push**
Dal 2021 GitHub non accetta più la password — usa un token:
1. GitHub → Settings → Developer settings → Personal access tokens → Generate new token
2. Spunta `repo` tra i permessi
3. Usa il token come "password" quando Git lo chiede

---

## 📦 Stack

- [requests](https://pypi.org/project/requests/) — chiamate HTTP verso le API
- [rich](https://github.com/Textualize/rich) — UI terminale colorata con Markdown
- [python-dotenv](https://pypi.org/project/python-dotenv/) — gestione variabili d'ambiente

---

## 🗺️ Roadmap futura

- [ ] Salvataggio conversazioni su file JSON
- [ ] Modalità agent con strumenti (ricerca web, esecuzione codice)
- [ ] Supporto modelli Ollama configurabile da `.env`
- [ ] Versione web con FastAPI + HTML

---

## 👨‍💻 Autore

**Mattia Lazoi** — studente di Informatica  
Progetto realizzato imparando gli AI Agent da zero 🚀

---

## 📄 Licenza

MIT
