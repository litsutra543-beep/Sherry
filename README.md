# OmniFactory

Note: Sherry is the repo codename, OmniFactory is the project name.

> A 20-agent automation system for small businesses and solo builders in India.

OmniFactory is the product and system name for the open-source project being
built in this repository, while **Sherry** is the repository and application
codename.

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

## Why OmniFactory

Most AI tools are powerful single-agent chatbots: they can answer, draft, or
generate code, but a real business workflow also needs planning, execution,
research, follow-up, reporting, and quality review.

OmniFactory coordinates 20 specialised agents on one dashboard. It starts with
a goal, assigns work to appropriate agents, keeps outputs reviewable, and builds
repeatable workflows. The system is designed around a low-cost,
0-cost-tools-first approach rather than requiring every business owner to buy
multiple subscriptions.

The target users are small business owners, freelancers, and solo builders in
India who cannot easily afford roughly $20/month per tool or a full specialist
team. Hindi, English, and Hinglish prompts and reports are treated as first-
class workflows.

## Current Reach and Testing

OmniFactory is in the early builder and testing phase. It does not have public
download or production usage numbers yet.

Active development is being validated through real use-cases, including:

- Finding leads for Delhi local businesses such as gyms, dentists, salons, and
  AC repair companies
- Identifying businesses with no, slow, or outdated websites
- Generating practical outreach drafts and local SEO plans
- Producing daily reports and recurring operational summaries
- Running a lead scan every six hours during testing
- Testing agent prompts, failures, and hand-offs under constrained budgets

These are development use-cases, not published traction claims.

## Example Automated Workflow

```text
Local business category -> Lead research -> Website check -> Qualification
-> Growth plan -> Pitch draft -> QA -> Daily report
```

For a Delhi lead-search workflow, the Research agent discovers candidates and
checks website quality. The Data Analyst can add structured scoring, Growth &
SEO creates a local search and outreach plan, Sales prepares a pitch, QA
reviews factual and formatting risks, and the Project Manager produces a concise
daily report.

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
- **AI APIs:** Claude for core reasoning and building; Gemini and other free or
  low-cost tools for supporting tasks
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
