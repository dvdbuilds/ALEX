# ALEX

ALEX is a personal AI assistant I'm building for myself. It runs completely on my own laptop. The model, speech-to-text and voice are all local, so nothing I say to it goes to a cloud API.

I started it from scratch in October 2026 partly to learn Python properly, so the code is deliberately simple. Each piece does one job and lives in its own file.

## What it can do right now

- **Chat** through a local LLM (Qwen3.6 35B-A3B, running in llama.cpp's server)
- **Use tools**, including tools from any MCP server. The model decides when it needs one and ALEX runs it.
- **Remember things** about me long-term and see them on every message
- **Listen**: push-to-talk speech-to-text with faster-whisper
- **Talk back** in a cloned voice using Chatterbox, which can also laugh, sigh and chuckle
- **Ask before doing anything risky**: every tool has a permission level, and unknown tools are blocked

## How it fits together

```
you (typing or talking)
   │
   ▼
alex.py ──► llama-server (port 8080, the "brain")
   │             │
   │        wants a tool?
   │             ▼
   │        safety.py ── auto / ask me / deny
   │             │
   │             ▼
   │        tools/registry.py
   │          ├─ save_note, remember   (built-in)
   │          └─ mcp_bridge.py ──► MCP servers (calculator, fetch)
   │
   ▼
mouth.py ──► voice server (port 8090, Chatterbox)
```

| File | What it does |
| --- | --- |
| `alex.py` | Main loop. Sends the conversation to the brain, runs any tool calls (up to 5 rounds), saves history |
| `identity.md` | ALEX's personality and rules, loaded as the system prompt |
| `memory.py` | Long-term facts, plus trimming the chat history to fit the context window |
| `safety.py` | Permission level for each tool. Anything not listed is denied |
| `mcp_bridge.py` | Connects to MCP servers, lists their tools and calls them |
| `mcp_servers/calculator_server.py` | My own MCP server: a safe maths evaluator (no `eval()`) |
| `tools/` | Built-in tools and the registry that decides what's allowed to run |
| `ears.py` | Records from the mic and transcribes with faster-whisper |
| `mouth.py` | Cleans up text for speech (emojis become `[laugh]` etc.) and sends it to the voice server |
| `voice/voice_server.py` | Small Flask server running Chatterbox Turbo on the GPU |
| `tests/` | pytest tests for the safety rules, calculator and memory trimming |

## Running it

I run it on Windows on an ASUS ROG Zephyrus G16 (RTX 5080, 32GB RAM). The model is a mixture-of-experts, so some of the experts are pushed onto the CPU (`--n-cpu-moe`) to fit in VRAM.

1. Start the brain: `scripts/start_brain.bat` (runs llama-server with the model from Hugging Face)
2. Start the voice server: `scripts/start_voice.bat` (only needed for voice mode)
3. Create a `data/` folder in the project root. History, notes and facts are saved there, and it's gitignored.
4. Run `python alex.py`

The paths in the `.bat` files point at my own machine, so change them to match yours.

Main Python packages: `requests`, `mcp`, `simpleeval`, `faster-whisper`, `sounddevice`, `numpy`, `flask`, `chatterbox-tts`, `kokoro`, `soundfile`, `pytest`. The fetch MCP server runs through `uvx`.

Start a message with `fast:` to turn off the model's thinking step and get a quicker answer.

Run the tests with:

```
pytest tests
```

## What's next

- Reaching ALEX from my phone and other devices over Tailscale
- Being able to interrupt it while it's talking
- A proper chat UI instead of the terminal
- Moving it onto an always-on home server
