"""
╔══════════════════════════════════════════╗
║         AI Chatbot — by Mattia           ║
║   Gemini (free) · Ollama (local) · Claude║
╚══════════════════════════════════════════╝

LEZIONI INTEGRATE IN QUESTO FILE:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
 L1 · Cos'è un'API         → ogni backend fa una chiamata HTTP
 L2 · Variabili d'ambiente → .env per le API key
 L3 · Classi Python (OOP)  → Backend, GeminiBackend, OllamaBackend...
 L4 · Polimorfismo         → tutti i backend hanno lo stesso metodo .chiedi()
 L5 · Memoria conversazione→ la lista `messages`
"""

import os
import sys
import requests
from datetime import datetime
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.prompt import Prompt
from rich.markdown import Markdown
from rich.rule import Rule
from rich.table import Table

# ─────────────────────────────────────────────────────────────
# SETUP GLOBALE
# ─────────────────────────────────────────────────────────────

load_dotenv()
console = Console()

# ─────────────────────────────────────────────────────────────
# LEZIONE OOP — LE CLASSI BACKEND
#
# Problema: Gemini, Ollama e Anthropic hanno API diverse.
# Soluzione: POLIMORFISMO.
#
# Creiamo una classe base "Backend" con un metodo .chiedi()
# Ogni backend specifico sovrascrive quel metodo a modo suo.
# Il resto del codice non sa quale backend sta usando —
# chiama sempre .chiedi() e basta.
#
# È come una presa elettrica: la forma è sempre la stessa
# indipendentemente da cosa c'è dentro.
# ─────────────────────────────────────────────────────────────

class Backend:
    """Classe base. Definisce il contratto che tutti i backend rispettano."""
    nome: str = "Base"
    modello: str = ""
    colore_badge: str = "white"

    def chiedi(self, messages: list, system: str) -> str:
        raise NotImplementedError("Ogni backend deve implementare .chiedi()")

    def is_disponibile(self) -> tuple:
        raise NotImplementedError


# ──────────────────────────────────────────
# BACKEND 1 — GOOGLE GEMINI (GRATIS)
# ──────────────────────────────────────────

class GeminiBackend(Backend):
    """
    API Google Gemini — COMPLETAMENTE GRATIS.
    Limiti free tier: 1500 richieste/giorno, 1M token/giorno.

    Come ottenere la key GRATIS:
    1. Vai su https://aistudio.google.com/app/apikey
    2. Clicca "Create API Key"
    3. Copiala nel tuo .env come GEMINI_API_KEY=...

    COME FUNZIONA L'API:
    Fa una richiesta POST HTTP a:
    https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent
    """
    nome = "Google Gemini"
    modello = "gemini-2.5-flash"
    colore_badge = "blue"   

    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY")
        self.url = (
            f"https://generativelanguage.googleapis.com/v1beta"
            f"/models/{self.modello}:generateContent"
        )

    def is_disponibile(self):
        if not self.api_key:
            return False, "GEMINI_API_KEY non trovata nel file .env"
        return True, ""

    def chiedi(self, messages: list, system: str) -> str:
        # Gemini usa "model" invece di "assistant" — convertiamo
        contents = []
        for msg in messages:
            role = "model" if msg["role"] == "assistant" else "user"
            contents.append({"role": role, "parts": [{"text": msg["content"]}]})

        body = {
            "system_instruction": {"parts": [{"text": system}]},
            "contents": contents,
            "generationConfig": {"maxOutputTokens": 2048, "temperature": 0.9},
        }

        # Chiamata HTTP grezza — questo è esattamente quello che fa qualsiasi SDK!
        r = requests.post(
            url=self.url,
            params={"key": self.api_key},
            headers={"Content-Type": "application/json"},
            json=body,
            timeout=30,
        )
        r.raise_for_status()
        return r.json()["candidates"][0]["content"]["parts"][0]["text"]


# ──────────────────────────────────────────
# BACKEND 2 — OLLAMA (LOCALE, ZERO COSTI)
# ──────────────────────────────────────────

class OllamaBackend(Backend):
    """
    Ollama — LLM che gira sul tuo Mac M4 Pro. Zero costi, zero internet.

    Setup:
    1. Scarica Ollama da https://ollama.com (app per Mac)
    2. Nel terminale: ollama pull llama3.2
    3. Avvia l'app Ollama — gira in background

    COME FUNZIONA:
    Ollama espone un server HTTP su http://localhost:11434
    Stessa API di OpenAI — facciamo una POST a /api/chat
    """
    nome = "Ollama (locale)"
    modello = "llama3.2"
    colore_badge = "green"

    def __init__(self, modello: str = "llama3.2"):
        self.modello = modello
        self.url = "http://localhost:11434/api/chat"

    def is_disponibile(self):
        try:
            r = requests.get("http://localhost:11434/api/tags", timeout=2)
            r.raise_for_status()
            modelli = [m["name"].split(":")[0] for m in r.json().get("models", [])]
            if self.modello not in modelli:
                lista = ", ".join(modelli) if modelli else "nessuno"
                return False, (
                    f"Modello '{self.modello}' non installato.\n"
                    f"Disponibili: {lista}\n"
                    f"Installa con: ollama pull {self.modello}"
                )
            return True, ""
        except requests.exceptions.ConnectionError:
            return False, (
                "Server Ollama non raggiungibile.\n"
                "Apri l'app Ollama sul Mac oppure scrivi: ollama serve"
            )

    def chiedi(self, messages: list, system: str) -> str:
        # Aggiungiamo il system prompt come primo messaggio
        tutti = [{"role": "system", "content": system}] + messages
        body = {
            "model": self.modello,
            "messages": tutti,
            "stream": False,
            "options": {"num_predict": 2048, "temperature": 0.9},
        }
        r = requests.post(self.url, json=body, timeout=120)
        r.raise_for_status()
        return r.json()["message"]["content"]


# ──────────────────────────────────────────
# BACKEND 3 — ANTHROPIC CLAUDE (PREMIUM)
# ──────────────────────────────────────────

class AnthropicBackend(Backend):
    """
    API Anthropic — Claude Sonnet.
    A pagamento, ma hai $5 di credito gratuito alla registrazione.
    Key su: https://console.anthropic.com
    """
    nome = "Anthropic Claude"
    modello = "claude-sonnet-4-20250514"
    colore_badge = "magenta"

    def __init__(self):
        self.api_key = os.getenv("ANTHROPIC_API_KEY")
        self.url = "https://api.anthropic.com/v1/messages"

    def is_disponibile(self):
        if not self.api_key:
            return False, "ANTHROPIC_API_KEY non trovata nel file .env"
        return True, ""

    def chiedi(self, messages: list, system: str) -> str:
        body = {
            "model": self.modello,
            "max_tokens": 2048,
            "system": system,
            "messages": messages,
        }
        r = requests.post(
            url=self.url,
            headers={
                "x-api-key": self.api_key,
                "anthropic-version": "2023-06-01",
                "Content-Type": "application/json",
            },
            json=body,
            timeout=30,
        )
        r.raise_for_status()
        return r.json()["content"][0]["text"]


# ─────────────────────────────────────────────────────────────
# PERSONALITÀ
# ─────────────────────────────────────────────────────────────

PERSONAS = {
    "default": {
        "nome": "Nova", "emoji": "🤖", "colore": "cyan",
        "system": (
            "Sei Nova, un assistente AI amichevole, intelligente e con un po' di umorismo. "
            "Rispondi in italiano. Sei diretto, non usi frasi generiche come 'Certamente!'."
        ),
    },
    "hacker": {
        "nome": "Ghost", "emoji": "💀", "colore": "green",
        "system": (
            "Sei Ghost, un esperto di sicurezza informatica e programmazione. "
            "Parli in modo tecnico ma accessibile. Ami il terminale, Python e Linux. "
            "Rispondi in italiano."
        ),
    },
    "prof": {
        "nome": "Archimede", "emoji": "🎓", "colore": "yellow",
        "system": (
            "Sei Archimede, professore universitario di informatica con 30 anni di esperienza. "
            "Spieghi i concetti con teoria, analogie ed esempi pratici. Rispondi in italiano."
        ),
    },
}

# ─────────────────────────────────────────────────────────────
# STATO GLOBALE
# ─────────────────────────────────────────────────────────────

messages = []
persona_attiva = PERSONAS["default"]
backend_attivo = None
inizio_sessione = datetime.now()

# ─────────────────────────────────────────────────────────────
# UI
# ─────────────────────────────────────────────────────────────

def stampa_benvenuto():
    console.clear()
    console.print()
    console.print(Panel(
        Text.assemble(
            ("  ██████╗██╗  ██╗ █████╗ ████████╗██████╗  ██████╗ ████████╗\n", "cyan bold"),
            (" ██╔════╝██║  ██║██╔══██╗╚══██╔══╝██╔══██╗██╔═══██╗╚══██╔══╝\n", "cyan"),
            (" ██║     ███████║███████║   ██║   ██████╔╝██║   ██║   ██║   \n", "cyan"),
            (" ██║     ██╔══██║██╔══██║   ██║   ██╔══██╗██║   ██║   ██║   \n", "cyan"),
            (" ╚██████╗██║  ██║██║  ██║   ██║   ██████╔╝╚██████╔╝   ██║   \n", "cyan bold"),
            ("  ╚═════╝╚═╝  ╚═╝╚═╝  ╚═╝   ╚═╝   ╚═════╝  ╚═════╝    ╚═╝   \n", "cyan bold"),
            ("\n         Multi-Backend AI · creato da Mattia 🚀", "white dim"),
        ),
        border_style="cyan dim",
        padding=(1, 2),
    ))
    console.print()
    console.print(f"  Persona:  {persona_attiva['emoji']} [bold {persona_attiva['colore']}]{persona_attiva['nome']}[/]")
    console.print(f"  Backend:  [{backend_attivo.colore_badge} bold]{backend_attivo.nome}[/] [dim]({backend_attivo.modello})[/]")
    console.print("  Comandi:  [bold white]/help[/]")
    console.print()


def stampa_selettore_backend():
    console.clear()
    console.print()
    console.print(Panel(
        "[bold cyan]Scegli il backend AI:[/]",
        border_style="cyan dim",
        padding=(0, 3),
    ))
    console.print()

    tutti = [GeminiBackend(), OllamaBackend(), AnthropicBackend()]

    tabella = Table(show_header=False, box=None, padding=(0, 2))
    tabella.add_column(style="bold white", width=4)
    tabella.add_column(width=22)
    tabella.add_column(width=22)
    tabella.add_column()

    costi = {
        "Google Gemini":    "[green]Gratis[/] · 1500 req/giorno",
        "Ollama (locale)":  "[green]Gratis[/] · gira sul tuo Mac",
        "Anthropic Claude": "[yellow]A pagamento[/] · $5 credito gratis",
    }

    disponibili = []
    for i, b in enumerate(tutti, 1):
        ok, _ = b.is_disponibile()
        stato = "[green]✓ pronto[/]" if ok else "[red dim]✗ non configurato[/]"
        if ok:
            disponibili.append((i, b))
        tabella.add_row(f"[dim]{i}.[/]", f"[{b.colore_badge} bold]{b.nome}[/]", stato, costi[b.nome])

    console.print(tabella)
    console.print()

    if not disponibili:
        console.print(Panel(
            "[red bold]Nessun backend configurato![/]\n\n"
            "La cosa più rapida:\n"
            "[cyan]Gemini gratis[/] → vai su aistudio.google.com/app/apikey\n"
            "                   crea key, mettila in .env come GEMINI_API_KEY=...",
            border_style="red",
        ))
        sys.exit(1)

    numeri = [str(n) for n, _ in disponibili]
    while True:
        scelta = Prompt.ask(f"  Numero [{'/'.join(numeri)}]", console=console).strip()
        for n, b in disponibili:
            if scelta == str(n):
                console.print(f"\n  [green]✓[/] Selezionato: [{b.colore_badge} bold]{b.nome}[/]\n")
                return b
        console.print(f"  [red]Inserisci uno tra: {', '.join(numeri)}[/]")


def stampa_messaggio_bot(testo: str):
    colore = persona_attiva["colore"]
    console.print()
    console.print(
        f"  [{colore} bold]{persona_attiva['emoji']} {persona_attiva['nome']}[/] "
        f"[dim]via {backend_attivo.nome}[/]"
    )
    console.print(Panel(Markdown(testo), border_style=colore + " dim", padding=(0, 2)))
    console.print()


def stampa_help():
    console.print(Panel(
        "\n".join([
            "[bold white]Comandi:[/]\n",
            "[cyan]/help[/]             → Questo menu",
            "[cyan]/clear[/]            → Pulisci schermata",
            "[cyan]/reset[/]            → Azzera conversazione",
            "[cyan]/history[/]          → Cronologia messaggi",
            "[cyan]/persona default[/]  → Cambia persona (default|hacker|prof)",
            "[cyan]/backend[/]          → Cambia backend AI",
            "[cyan]/stats[/]            → Statistiche sessione",
            "[cyan]/exit[/]             → Esci",
        ]),
        title="📖 Help",
        border_style="white dim",
        padding=(1, 2),
    ))


def stampa_history():
    if not messages:
        console.print("[dim]  Nessun messaggio ancora.[/]")
        return
    console.print(Rule("[dim]Cronologia[/]", style="dim"))
    for msg in messages:
        if msg["role"] == "user":
            console.print(f"\n  [bold white]Tu:[/] {msg['content']}")
        else:
            preview = msg["content"][:200] + ("..." if len(msg["content"]) > 200 else "")
            console.print(f"\n  [bold {persona_attiva['colore']}]{persona_attiva['emoji']}:[/] {preview}")
    console.print(Rule(style="dim"))


def stampa_stats():
    durata = datetime.now() - inizio_sessione
    m, s = divmod(int(durata.total_seconds()), 60)
    console.print(Panel(
        "\n".join([
            f"[dim]Sessione:[/]  {inizio_sessione.strftime('%H:%M:%S')}",
            f"[dim]Durata:[/]    {m}m {s}s",
            f"[dim]Messaggi:[/]  {len(messages)}",
            f"[dim]Parole:[/]    {sum(len(m['content'].split()) for m in messages)}",
            f"[dim]Backend:[/]   {backend_attivo.nome}",
            f"[dim]Persona:[/]   {persona_attiva['emoji']} {persona_attiva['nome']}",
        ]),
        title="📊 Stats",
        border_style="magenta dim",
        padding=(1, 2),
    ))


# ─────────────────────────────────────────────────────────────
# LOGICA PRINCIPALE
# ─────────────────────────────────────────────────────────────

def chiedi_al_bot(testo: str) -> str:
    """
    CUORE DEL CHATBOT.
    Grazie al polimorfismo, questa funzione è identica
    per Gemini, Ollama e Anthropic. Chiama sempre .chiedi().
    """
    messages.append({"role": "user", "content": testo})
    risposta = backend_attivo.chiedi(messages, persona_attiva["system"])
    messages.append({"role": "assistant", "content": risposta})
    return risposta


def gestisci_comando(cmd: str) -> bool:
    global persona_attiva, messages, backend_attivo

    parti = cmd.strip().lower().split()
    comando = parti[0] if parti else ""

    if comando == "/help":
        stampa_help()
    elif comando == "/clear":
        stampa_benvenuto()
    elif comando == "/reset":
        messages = []
        console.print("\n  [green]✓[/] Conversazione azzerata.\n")
    elif comando == "/history":
        stampa_history()
    elif comando == "/stats":
        stampa_stats()
    elif comando == "/backend":
        backend_attivo = stampa_selettore_backend()
        messages = []
        stampa_benvenuto()
    elif comando == "/persona":
        if len(parti) < 2 or parti[1] not in PERSONAS:
            console.print(f"\n  [red]Scegli tra:[/] [cyan]{', '.join(PERSONAS.keys())}[/]\n")
        else:
            persona_attiva = PERSONAS[parti[1]]
            messages = []
            console.print(f"\n  [green]✓[/] Persona: {persona_attiva['emoji']} [bold]{persona_attiva['nome']}[/]\n")
    elif comando == "/exit":
        stampa_stats()
        console.print("\n  Arrivederci! 👋\n")
        sys.exit(0)
    else:
        console.print(f"\n  [red]Comando sconosciuto.[/] Digita [cyan]/help[/].\n")
        return False
    return True


# ─────────────────────────────────────────────────────────────
# PUNTO DI INGRESSO
# ─────────────────────────────────────────────────────────────

def main():
    global backend_attivo

    backend_attivo = stampa_selettore_backend()
    stampa_benvenuto()

    while True:
        try:
            user_input = Prompt.ask("  [bold white]Tu[/]", console=console).strip()
            if not user_input:
                continue
            if user_input.startswith("/"):
                gestisci_comando(user_input)
                continue

            with console.status(
                f"  [{persona_attiva['colore']}]{persona_attiva['emoji']} sta pensando...[/]",
                spinner="dots",
            ):
                risposta = chiedi_al_bot(user_input)

            stampa_messaggio_bot(risposta)

        except KeyboardInterrupt:
            console.print("\n\n  Arrivederci! 👋\n")
            sys.exit(0)
        except requests.exceptions.HTTPError as e:
            console.print(f"\n  [red bold]Errore API {e.response.status_code}:[/] {e.response.text[:300]}\n")
        except requests.exceptions.ConnectionError:
            console.print("\n  [red bold]Connessione fallita.[/] Controlla internet o che Ollama sia attivo.\n")
        except Exception as e:
            console.print(f"\n  [red bold]Errore:[/] {e}\n")


if __name__ == "__main__":
    main()
