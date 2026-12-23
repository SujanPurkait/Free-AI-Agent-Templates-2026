# Free AI Agent Templates 2026

Free, runnable Python templates to build AI agents — research, support, code review, data and tool-calling agents. No API key needed for demo mode.

⭐ If this helps you, please star the repo — it helps other developers find it.

## Templates
| Template | What it does |
|---|---|
| `templates/research_agent.py` | Plans research and summarises with citations |
| `templates/support_agent.py` | Customer-support intent routing |
| `templates/code_review_agent.py` | Code-review checklist agent |
| `templates/data_agent.py` | CSV analysis agent (stdlib) |
| `templates/tool_agent.py` | Safe tool-calling with allow-list |

## Quick start
```bash
git clone https://github.com/SujanPurkait/Free-AI-Agent-Templates-2026.git
cd Free-AI-Agent-Templates-2026
python templates/research_agent.py
python templates/support_agent.py
```

## Add a real LLM
Keep keys in `.env` (never commit them), call your provider inside `run()`/`reply()`, and keep the allow-list pattern from `tool_agent.py` for safety.

## Roadmap
- [ ] LangGraph example
- [ ] RAG agent with local files
- [ ] Multi-agent debate

## Contributing
PRs welcome: add a template + example output.

## License
MIT — free for personal and commercial use.
