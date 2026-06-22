# Stormy

Stormy is a bilingual Korean/English agent skill for source-grounded STORM-style research.

It combines:

- source retrieval before synthesis
- multi-perspective questioning
- a coverage perspective to avoid missing basic subtopics
- contradiction mapping
- confidence review
- optional Obsidian/Markdown report saving

## Install

Copy this repository into your agent's skills directory.

Codex:

```bash
git clone https://github.com/reallygood83/stormy.git ~/.codex/skills/stormy
```

Claude Code:

```bash
git clone https://github.com/reallygood83/stormy.git ~/.claude/skills/stormy
```

## Usage

```text
/stormy <topic>
/stormy quick <topic>
/stormy deep <topic>
/stormy save <topic>
/stormy setup
```

`/stormy setup` configures the default Markdown report directory in:

```text
~/.stormy/config.json
```

When available, Stormy uses `~/Documents/LearningMaster/000-Inbox` as a local Obsidian-friendly default. Otherwise it asks for a report directory.

## License

MIT
