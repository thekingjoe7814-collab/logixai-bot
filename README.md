# Aura - Advanced Unified Reasoning Assistant

**Developed by Logix**

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![No Dependencies](https://img.shields.io/badge/Dependencies-None-green.svg)
![Version](https://img.shields.io/badge/Version-2.0.0-purple.svg)

---

## Overview

**Aura** is a sophisticated AI assistant built entirely in Python with **zero external dependencies**. It features advanced natural language understanding, context-aware conversations, sentiment analysis, a knowledge base, task management, and a modern GUI — all powered by pure Python and tkinter.

---

## Features

### Core Intelligence
- **Natural Language Understanding** — Pattern matching with regex-based intent recognition
- **Sentiment Analysis Engine** — Real-time mood detection with intensifiers and negation handling
- **Context-Aware Memory** — Remembers user preferences, names, and conversation history
- **Knowledge Base** — Built-in facts on science, technology, math, philosophy + learning capability
- **Mathematical Engine** — Safe expression evaluator supporting trig, logarithms, factorial, and more

### Productivity
- **Task Management** — Add, complete, remove, and list tasks with priority levels
- **Session Statistics** — Track conversation metrics, top topics, and session duration
- **Chat Export** — Save conversation history to text files
- **Learning System** — Teach Aura new facts that persist across sessions

### Interface
- **Modern GUI** — Clean, responsive tkinter interface with sidebar quick actions
- **4 Color Themes** — Dark, Light, Cyberpunk, and Ocean themes
- **Typing Indicators** — Simulated thinking animation
- **Keyboard Shortcuts** — Ctrl+L (clear), Ctrl+T (theme), Ctrl+Q (quit)

---

## Requirements

- Python 3.8 or higher
- tkinter (included with standard Python installations)
- **No external packages required**

---

## Installation & Usage

```bash
# Clone the repository
git clone https://github.com/thekingjoe7814-collab/logixai-bot.git
cd logixai-bot

# Run Aura
python3 aura.py
```

That's it — no `pip install`, no virtual environments, no API keys needed.

---

## Commands

| Command | Description |
|---------|-------------|
| `help` | Show all capabilities |
| `tell me about [topic]` | Query knowledge base |
| `calculate [expression]` | Math evaluation |
| `random fact` | Get a random fact |
| `tell me a joke` | Get a programming joke |
| `motivate me` | Get an inspirational quote |
| `add task: [description]` | Add a task |
| `complete task #[id]` | Mark task complete |
| `show tasks` | List all tasks |
| `remember [fact]` | Teach Aura something |
| `my name is [name]` | Introduce yourself |
| `system info` | System information |
| `theme [dark/light/cyberpunk/ocean]` | Change theme |
| `stats` | Session statistics |
| `clear` | Clear chat |

---

## Architecture

```
aura.py
├── Config              — Global configuration
├── Themes              — Color theme definitions (Dark, Light, Cyberpunk, Ocean)
├── SentimentAnalyzer   — Rule-based sentiment analysis engine
├── KnowledgeBase       — Fact storage, retrieval, and learning
├── ConversationMemory  — Context tracking and user preferences
├── MathEngine          — Safe mathematical expression evaluator
├── TaskManager         — Task CRUD with priorities
├── ResponseEngine      — Pattern matching and response generation
└── AuraGUI            — Modern tkinter interface
```

---

## Themes

- **Dark** — Deep navy with cyan accents (default)
- **Light** — Clean white with blue accents
- **Cyberpunk** — Neon magenta/cyan on deep purple
- **Ocean** — Cool blues with seafoam highlights

---

## Data Persistence

Aura stores data in `~/.aura/`:
- `memory.json` — User info and conversation topics
- `knowledge.json` — Learned facts
- `settings.json` — User preferences

---

## License

Copyright (c) 2026 Logix. All rights reserved.

---

*Built with pure Python. No APIs. No external libraries. Just intelligence.*
