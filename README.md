# AI Founder OS

30 modular AI agent skills for solo founders building startups, micro-SaaS and digital products. Version 0.1.0.

## Quick start
1. Copy `templates/founder-profile.md` and `templates/startup-context.md` into your working project and fill them in.
2. Load `skills/founder-orchestrator/SKILL.md` in your agent, together with the shared operating contract. Ask it to recommend the next skill.
3. Load the selected SKILL.md and relevant inputs. Save its artifact and use the verdict to decide the next action.
4. For agent platforms with native skills support, install the individual skill folders using your platform's documented installation process. Keep the docs and templates accessible or provide their contents separately. No API credentials or dependencies are required for manual use.

This repository is a library of agent instructions, not a hosted app or autonomous runtime. It does not automatically invoke tools, execute experiments, or publish artifacts.

## Prompt engineering standard
Complex requests use the CREATE frame and focused requests use RTF. The standard also requires AI suitability screening, explicit evidence and uncertainty handling, responsible data use, iterative refinement, prompt chaining, reverse interaction when needed, and a quality gate before handoff.

- [Prompt engineering standard](docs/prompt-engineering-standard.md)
- [Prompt brief template](templates/prompt-brief.md)
- [Prompt quality checklist](evaluations/prompt-quality-checklist.md)
- [Operating contract](docs/operating-contract.md)

## Skill catalog

### Discovery
- [opportunity-discovery](skills/opportunity-discovery/SKILL.md): Find viable product opportunities
- [pain-point-miner](skills/pain-point-miner/SKILL.md): Extract customer pain from interviews, reviews or forums
- [competitor-intelligence](skills/competitor-intelligence/SKILL.md): Analyze alternatives and competitive gaps
- [idea-scoring](skills/idea-scoring/SKILL.md): Choose among candidate startup ideas

### Validation
- [customer-discovery](skills/customer-discovery/SKILL.md): Learn buyer needs through interviews
- [market-validation](skills/market-validation/SKILL.md): Test whether a defined market has demand
- [business-model-designer](skills/business-model-designer/SKILL.md): Design and test a viable business model
- [mvp-experiment-designer](skills/mvp-experiment-designer/SKILL.md): Design low-cost tests before building

### Product
- [product-strategist](skills/product-strategist/SKILL.md): Set product strategy and positioning
- [prd-generator](skills/prd-generator/SKILL.md): Create implementable requirements
- [mvp-scope-designer](skills/mvp-scope-designer/SKILL.md): Define smallest useful release
- [ux-architect](skills/ux-architect/SKILL.md): Design usable accessible user flows
- [feature-prioritizer](skills/feature-prioritizer/SKILL.md): Rank features and backlog items

### Development
- [technical-architect](skills/technical-architect/SKILL.md): Choose a minimal maintainable architecture
- [development-planner](skills/development-planner/SKILL.md): Turn requirements into executable backlog
- [coding-prompt-engineer](skills/coding-prompt-engineer/SKILL.md): Prepare precise implementation instructions for coding agents
- [qa-reviewer](skills/qa-reviewer/SKILL.md): Review product behavior and implementation quality
- [deployment-readiness](skills/deployment-readiness/SKILL.md): Check readiness for production release

### Growth
- [go-to-market-strategist](skills/go-to-market-strategist/SKILL.md): Design a focused launch and acquisition plan
- [landing-page-builder](skills/landing-page-builder/SKILL.md): Create honest conversion-oriented landing page specification
- [content-engine](skills/content-engine/SKILL.md): Build repeatable content marketing system
- [growth-experiment-designer](skills/growth-experiment-designer/SKILL.md): Plan measurable growth experiments
- [conversion-optimizer](skills/conversion-optimizer/SKILL.md): Diagnose and improve funnel conversion

### Business
- [pricing-strategist](skills/pricing-strategist/SKILL.md): Design and test monetization
- [unit-economics-analyzer](skills/unit-economics-analyzer/SKILL.md): Calculate sustainable economics and scenarios
- [risk-manager](skills/risk-manager/SKILL.md): Identify and manage startup risks
- [automation-designer](skills/automation-designer/SKILL.md): Design safe repeatable founder workflows

### Orchestration
- [founder-orchestrator](skills/founder-orchestrator/SKILL.md): Route founder requests to appropriate skills
- [decision-advisor](skills/decision-advisor/SKILL.md): Support consequential founder decisions
- [critical-reviewer](skills/critical-reviewer/SKILL.md): Audit artifacts and decisions for weaknesses

## Quality
Run `python3 scripts/validate.py` for structural checks. `evaluations/cases.json` contains 30 regression scenarios for manual or agent-based evaluation. Use `evaluations/prompt-quality-checklist.md` for the prompt-level gate. Behavioral tests have not been executed.

See [operating contract](docs/operating-contract.md), [workflows](docs/workflows.md), and [templates](templates/). Inspired by PMI prompt-engineering concepts, adapted independently for solo founders; not an official PMI product.
