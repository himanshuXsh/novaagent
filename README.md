# NovaAgent

**One unified workbench for five specialized AI agents** — combining streaming chat, code generation with live preview, cited web search, PDF RAG, and text-to-image synthesis under a single workspace.

- **Live App:** [https://novaagent-frontend.onrender.com](https://novaagent-frontend.onrender.com)
- **API Docs:** [https://novaagent-5kyf.onrender.com/docs](https://novaagent-5kyf.onrender.com/docs)

---

## System Architecture

![NovaAgent System Design](docs/images/system-design.jpg)

---

## Agents & Capabilities

| Agent | Capabilities |
| :--- | :--- |
| **AI Chat** | Sub-second SSE streaming via Groq LPUs with Redis-backed conversation memory |
| **Coding Agent** | Code generation & debugging with a split Code / Preview / Explanation artifact panel |
| **Search Agent** | Live web retrieval (Tavily / DuckDuckGo) with Wikipedia & knowledge-base fallbacks and inline citations |
| **RAG Assistant** | Local PDF ingestion (`BAAI/bge-small-en-v1.5` via `fastembed`) + Qdrant vector similarity search |
| **Image Generator** | Text-to-image synthesis with persistent gallery history and regeneration |

---

## Screenshots

### Workspace Overview & Sign-In
| Sign In | Dashboard |
| :---: | :---: |
| ![Login](docs/images/login.png) | ![Dashboard](docs/images/dashboard.jpg) |

### Specialized Agents
| AI Chat | Coding Agent (Live Artifact Preview) |
| :---: | :---: |
| ![AI Chat](docs/images/chat.jpg) | ![Coding Agent](docs/images/coding.jpg) |

| RAG Assistant | Search Agent |
| :---: | :---: |
| ![RAG Assistant](docs/images/rag.png) | ![Search Agent](docs/images/search.jpg) |

| Image Generator |
| :---: |
| ![Image Generator](docs/images/images.jpg) |

---

## Tech Stack

- **Backend:** FastAPI, Python, SQLAlchemy, Alembic, SSE (`sse-starlette`)
- **Frontend:** Streamlit (Graphite + Steel Cobalt UI, Lucide SVG icons)
- **AI & Retrieval:** Groq LPUs (`openai/gpt-oss-120b`, `openai/gpt-oss-20b`), `fastembed` (`BAAI/bge-small-en-v1.5`), Qdrant
- **Data & Auth:** PostgreSQL, Redis, Google OAuth2 + JWT
- **Infrastructure:** Docker, Render

---

## Local Setup

```bash
git clone https://github.com/himanshuXsh/novaagent.git
cd novaagent
cp .env.example .env
docker compose up --build
```
