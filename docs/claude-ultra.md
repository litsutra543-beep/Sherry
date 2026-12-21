# Using Claude Ultra for OmniFactory

## Purpose

Claude Ultra can serve as the core reasoning and development model for
OmniFactory. Gemini and free or low-cost tools can support lower-cost
non-core tasks.

This document describes the intended development use, not an availability
claim or production performance guarantee.

## Development Workflows

### 1. CEO and Architect Agents

Claude Ultra can help:

- Plan complete workflows
- Break large goals into implementation milestones
- Choose agent handoffs
- Preserve architecture context across long development sessions
- Identify dependencies, risks, and review decisions

### 2. Full-Stack Builder Agent

Claude Ultra can help build and debug:

- React and Tailwind dashboard surfaces
- Cloudflare Workers
- API boundaries and provider routing
- Automation logic
- Tests, documentation, and deployment configuration

### 3. Research and Growth Agents

Claude Ultra can help:

- Research Delhi local-business categories
- Compare candidates and available public sources
- Identify missing, outdated, or slow public websites
- Produce SEO plans
- Draft transparent and non-deceptive sales pitches

### 4. Testing and QA

Claude Ultra can help run higher-volume development review:

- Prompt quality review
- Chaos and edge-case testing
- Bug analysis
- Regression planning
- Cross-agent handoff validation

### 5. Daily Automation

Claude Ultra can support building and validating recurring workflows:

- Six-hour lead scans
- Candidate qualification
- Daily business reports
- Exception summaries
- Human approval queues

## Cost and Reliability Principles

- Use longer-context, higher-capacity Claude workflows for planning and complex
  reasoning.
- Route simple, high-volume tasks to Gemini or free tools where quality permits.
- Cache stable context and avoid resending full repositories unnecessarily.
- Use provider limits, retries, and circuit breakers.
- Keep sensitive API keys in provider secrets or local environment files.
- Maintain human approval for outreach, spending, production deployment, and
  other consequential actions.
