# agent-marketplace

Multi-harness plugin marketplace for Navist's coding-agent plugins.

Catalog source of truth: [`catalog.json`](catalog.json) (run `scripts/build-catalog.py` to regenerate harness-specific manifests).

## Installing plugins

### Claude Code
```sh
claude plugin marketplace add navistau/claude-marketplace
claude plugin install <name>@navistau
```
Catalog: [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json).

### Antigravity (`agy`)
Install any plugin directly from its repository's `plugin/` subdirectory:
```sh
agy plugin install https://github.com/navistau/<repo>/tree/main/plugin
```

### OpenAI Codex
Catalog: [`.agents/plugins/marketplace.json`](.agents/plugins/marketplace.json).

### Gemini CLI / Pi / Cursor
Each plugin's `plugin/` directory ships native manifests (`gemini-extension.json`, `package.json` for Pi, `.cursor-plugin/plugin.json`) alongside a shared `skills/<name>/SKILL.md`.

## License

MIT, see [LICENSE](LICENSE).
