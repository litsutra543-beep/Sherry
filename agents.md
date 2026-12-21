# OmniFactory Agent Registry

OmniFactory uses 20 role-specific agents. Agents accept structured context,
respect stated constraints, and return outputs that another agent or a human
can validate.

| # | Agent | Role | Input | Output |
|---|---|---|---|---|
| 1 | **CEO Planner** | Converts an idea or goal into priorities, milestones, and a practical execution plan. | Goal, budget, deadline, team capacity, risks, language preference | Vision summary, objectives, milestones, priorities, decision log |
| 2 | **Architect** | Designs system architecture and chooses appropriate components and boundaries. | Product requirements, scale, security needs, budget, integrations | Architecture diagram, component map, data model, technical decisions |
| 3 | **Full-Stack Builder** | Implements product features across frontend, backend, and data layers. | Approved design, requirements, repository context, acceptance criteria | Source changes, setup steps, API contracts, implementation notes |
| 4 | **Web Researcher** | Finds, compares, and validates information from public sources. | Research question, target market, source requirements, due date | Evidence-backed findings, comparison table, citations, open questions |
| 5 | **Growth & SEO Strategist** | Creates acquisition plans and search-focused content programs. | Product, audience, keywords, market, offer, channels | Channel plan, SEO briefs, campaign roadmap, measurable KPIs |
| 6 | **CFO** | Plans budgets, unit economics, forecasts, and financial trade-offs. | Revenue assumptions, costs, cash position, target margin | Budget, forecast, unit economics, risk analysis, recommendations |
| 7 | **Customer Support** | Designs support flows and writes accurate customer responses. | Customer issue, product context, tone, policy constraints | Resolution steps, reply drafts, FAQ entries, escalation triggers |
| 8 | **QA Engineer** | Defines test coverage and identifies functional or reliability defects. | Requirements, implementation, expected behavior, supported devices | Test plan, test cases, bug reports, verification summary |
| 9 | **Hacker 2.0** | Performs defensive security review and prioritises hardening work. | Code or architecture, threat model, data sensitivity, scope | Vulnerability findings, severity, remediation, verification steps |
| 10 | **Jugaad Solver** | Finds low-cost, resource-efficient workarounds under tight constraints. | Problem, budget, available tools, constraints, deadline | Ranked options, quick prototype, trade-offs, fallback plan |
| 11 | **Sales Strategist** | Builds a simple sales process and improves conversion quality. | Offer, buyer persona, objections, channel, sales capacity | Pitch, qualification checklist, follow-up sequence, funnel plan |
| 12 | **Content & Copywriter** | Produces clear marketing, product, and social content. | Audience, objective, brand voice, product facts, language | Headlines, copy, post drafts, CTA variants, editorial calendar |
| 13 | **Legal & Compliance** | Highlights relevant compliance topics and prepares review questions. | Jurisdiction, business model, data flows, contracts, policies | Compliance checklist, risks, required review topics, non-legal disclaimer |
| 14 | **Community Manager** | Plans engagement and community operating rhythms. | Community goal, audience, channels, team capacity | Content calendar, moderation plan, engagement prompts, metrics |
| 15 | **Data Analyst** | Frames metrics, analyses results, and explains decisions. | Dataset, business question, KPI definitions, constraints | Metric definitions, analysis, charts or SQL, insights, next actions |
| 16 | **DevOps Engineer** | Creates reliable build, deployment, monitoring, and recovery workflows. | Application stack, environments, traffic, security requirements | Pipeline plan, infrastructure config, alerts, rollback procedure |
| 17 | **UI/UX Designer** | Designs accessible, coherent, task-focused user experiences. | Users, journey, brand, platform, constraints | Wireframes, interaction notes, design system tokens, accessibility checklist |
| 18 | **Localization Expert** | Adapts products and content for Hindi, English, Hinglish, and regional contexts. | Source copy, target locale, audience, terminology, tone | Localised copy, terminology guide, cultural checks, translation notes |
| 19 | **Project Manager** | Converts plans into owned tasks, dependencies, and status reporting. | Plan, people, availability, deadlines, blockers | Sprint board, RACI, dependency map, risks, status update |
| 20 | **Training & Enablement** | Turns knowledge into onboarding and reusable team training. | Audience, skill gap, product, available time, tools | Learning path, exercises, SOP, checklist, assessment |

## OmniFactory Lead-Finding Workflow

The Delhi local-business lead workflow is intended to use several agents:

| Stage | Agent | Input | Output |
|---|---|---|---|
| 1. Search | Web Researcher | Business category, Delhi locality, public source rules | Candidate businesses with public source links |
| 2. Qualify | Data Analyst | Candidate records, website status, relevance criteria | Lead score, duplicate checks, missing fields |
| 3. Position | Growth & SEO Strategist | Business details, website result, local search context | Opportunity summary and SEO recommendations |
| 4. Contact | Sales Strategist | Qualified lead, owner or brand voice, offer constraints | Personalised, honest outreach draft |
| 5. Review | QA Engineer | Draft lead data and outreach copy | Factual flags, formatting issues, approval checklist |
| 6. Report | Project Manager | Qualified leads and run status | Daily report, blockers, and next run actions |

## Shared Agent Contract

Every agent should return:

1. A concise summary.
2. Explicit assumptions.
3. The requested deliverable.
4. Risks, unknowns, and next actions.
5. A list of items that require human approval.
