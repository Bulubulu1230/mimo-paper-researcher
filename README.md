# 🔬 mimo-paper-researcher

> AI Research Paper Assistant — Literature reviews, gap analysis, methodology suggestions & citations

![MiMo V2.5](https://img.shields.io/badge/LLM-MiMo%20V2.5-blue)
![Python](https://img.shields.io/badge/Python-3.10+-green)
![Flask](https://img.shields.io/badge/Flask-2.0+-red)
![License](https://img.shields.io/badge/License-MIT-yellow)

## 🏗️ Architecture

```
┌─────────────┐     ┌──────────────┐     ┌──────────────────┐
│  Web UI     │────▶│  Flask App   │────▶│PaperResearcherEng│
│  (HTML/JS)  │     │  (app.py)    │     │  (engine.py)     │
└─────────────┘     └──────────────┘     └────────┬────────┘
                                                  │
                                          ┌───────▼────────┐
                                          │  MiMo V2.5 API │
                                          └────────────────┘
```

## ✨ Features

- 📚 **Literature Review** — Comprehensive reviews on any topic
- 🔍 **Gap Analysis** — Identify research gaps and opportunities
- 🧪 **Methodology Suggestions** — Research design recommendations
- 📝 **Citation Formatter** — APA, MLA, Chicago, IEEE formats
- 🌐 **Topic Explorer** — Discover related research areas
- 📋 **Summary Generator** — Executive summaries of research areas

## 🚀 Quick Start

```bash
git clone https://github.com/Bulubulu1230/mimo-paper-researcher.git
cd mimo-paper-researcher
pip install -r requirements.txt
python src/app.py
# Open http://localhost:5000
```

## ⚙️ Configuration

| Variable | Default | Description |
|----------|---------|-------------|
| `MIMO_API_KEY` | `demo_key` | MiMo API key |
| `MIMO_API_URL` | `https://api.xiaomi.com/v1/chat/completions` | API endpoint |
| `MIMO_MODEL` | `MiMo-V2.5` | Model name |
| `PORT` | `5001` | Server port |

## 📜 License

MIT License © 2025
