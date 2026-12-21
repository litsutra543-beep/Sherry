# OmniFactory

> A 20-agent automation system for small businesses and solo builders in India.

**Status:** Under Active Development - v1.0 Building

OmniFactory turns one business goal into a coordinated plan, build, research,
growth, operations, and quality workflow. It is designed for Indian founders,
teams, and creators who want to work in clear English, natural Hinglish, or
Hindi.

## Features

- **20 specialised agents** for planning, architecture, building, research,
  growth, finance, support, quality, security, and operations
- **Hindi + English mixed workflow support** for prompts, briefs, and reports
- **Human-in-the-loop execution** so important decisions remain reviewable
- **Structured outputs** that can become tasks, documents, or implementation plans
- **Small-business first** with practical workflows for low-cost, fast execution
- **Open-source foundation** for extensibility and community contributions

## The 20 Agents

OmniFactory coordinates these specialist agents:

1. CEO Planner
2. Architect
3. Full-Stack Builder
4. Web Researcher
5. Growth & SEO Strategist
6. CFO
7. Customer Support
8. QA Engineer
9. Hacker 2.0
10. Jugaad Solver
11. Sales Strategist
12. Content & Copywriter
13. Legal & Compliance
14. Community Manager
15. Data Analyst
16. DevOps Engineer
17. UI/UX Designer
18. Localization Expert
19. Project Manager
20. Training & Enablement

See [agents.md](./agents.md) for every agent's role, inputs, and outputs.

## How It Works

```text
Dashboard -> Task -> Agent select -> Result
```

1. **Dashboard:** The user defines a goal, constraints, budget, and preferred language.
2. **Task:** OmniFactory validates the goal and creates a structured work brief.
3. **Agent select:** A user or orchestrator chooses one or more specialist agents.
4. **Result:** The selected agent returns a reviewable plan or implementation output.

Example: `Landing page banao for a Jaipur-based tutoring studio under INR 20,000`
can be handled by the CEO Planner, Architect, UI/UX Designer, Builder, Growth
Strategist, QA Engineer, and CFO.

## Tech Stack

- **Frontend:** React + Tailwind CSS
- **Backend / Edge:** Cloudflare Workers
- **AI APIs:** Gemini + Claude
- **Automation:** Open-source agent SDK and GitHub Actions
- **License:** MIT

The repository is currently in scaffold and documentation phase. Frontend,
worker, and orchestration implementations are part of active v1.0 development.

## Repository Structure

```text
.
├── frontend/       React + Tailwind application
├── workers/        Cloudflare Workers and API boundaries
├── prompts/        Agent system prompts
├── docs/           Architecture and usage documentation
├── agents.md       Complete 20-agent registry
├── scripts/        Local automation scripts
└── .github/        GitHub Actions workflows
```

## Setup

### Prerequisites

- Git
- Node.js 20 or newer
- Python 3.13 or newer (for repository automation scripts)
- A Gemini API key and/or Claude API key

### Clone

```bash
git clone https://github.com/litsutra543-beep/Sherry.git
cd Sherry
```

### Configure API keys

Do not commit API keys. Copy the example environment file when application
configuration is ready:

```bash
cp .env.example .env
```

Set the provider keys in `.env`:

```dotenv
GEMINI_API_KEY=your-gemini-api-key
CLAUDE_API_KEY=your-claude-api-key
LLM_API_KEY=your-compatible-provider-api-key
LLM_MODEL=anthropic/claude-sonnet-4-5-20250929
```

### Run the repository agent locally

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install openhands-sdk openhands-tools
python scripts/run_openhands.py "Explain the OmniFactory repository structure."
```

Set `LLM_API_KEY` for this script. `LLM_BASE_URL` is optional for providers that
need a custom endpoint.

## Contributing

Contributions are welcome. Please keep prompts deterministic, privacy-aware,
and grounded in clear inputs and outputs. Submit focused pull requests and
include test or example evidence for agent, frontend, or worker changes.

## License

OmniFactory is released under the [MIT License](./LICENSE).
