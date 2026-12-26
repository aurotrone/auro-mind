# AuroMind

A general-purpose AI agent framework. Give it a task in plain language and it plans the work, calls the right tools, and finishes the job: real browser control, file operations, code execution, web search, and a built-in data-analysis agent.

## What it does

- Plan-and-execute agent loop with tool calling, built on pydantic and any OpenAI-compatible LLM API.
- Real browser automation through Browser Use: opens Chrome or Chromium, clicks, types, takes screenshots, and reads pages.
- A DataAnalysis agent with chart visualization for data and plotting tasks.
- MCP support (`run_mcp.py`) and a multi-agent flow mode (`run_flow.py`).
- Web search, crawling, terminal execution, and file tools out of the box.

## Install

Requires Python 3.12+.

```bash
git clone https://github.com/aurotrone/auro-mind.git
cd auro-mind
uv venv --python 3.12
source .venv/bin/activate        # Windows: .venv\Scripts\activate
uv pip install -r requirements.txt
cp config/config.example.toml config/config.toml
```

No `uv` yet?

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

## Configure

Edit `config/config.toml` and point it at your LLM:

```toml
[llm]
model = "gpt-4o"
base_url = "https://api.openai.com/v1"
api_key = "sk-..."
max_tokens = 4096
temperature = 0.0
```

Any OpenAI-compatible endpoint works (OpenAI, Anthropic via its compatible API, Ollama, Azure, Bedrock; commented examples sit inside the example config).

## Run

```bash
python main.py        # single agent, interactive terminal
python run_mcp.py     # MCP tools version
python run_flow.py    # multi-agent flow
```

Type your task, and the agent plans and executes it step by step.

### Browser automation

The agent starts Browser Use CLI 3.0 as its default MCP server and gets the `browser_exec` and `browser_screenshot` tools. Local mode attaches to Chrome or Chromium automatically, no API key needed:

```bash
uvx browser-use --doctor      # diagnostics
uvx browser-use install       # install Chromium
```

Set `AUROMIND_DISABLE_BROWSER_USE=1` to skip the default browser server. BrowserGym still needs its Playwright browser (`playwright install`).

## Project layout

- `app/agent/` — agent implementations (AuroMind, SandboxAuroMind, plus base classes)
- `app/prompt/` — system and next-step prompts
- `app/tool/` — tools (browser, search, terminal, files, crawl, charts)
- `app/mcp/` — MCP server integration
- `protocol/a2a/` — Agent-to-Agent protocol server
- `config/` — configuration examples
- `tests/` — test suite

## License

MIT. See [LICENSE](LICENSE).
