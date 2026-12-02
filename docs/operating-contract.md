# Operating contract

Use the repository's prompt engineering standard for every skill handoff.

## Prompt selection

- Use **RTF** for focused requests. Define the **Role**, **Task**, and **Format**.
- Use **CREATE** for complex requests. Define **Character**, **Request**, **Examples**, **Adjustments & Constraints**, **Types of output**, and **Evaluation & Steps**.
- Use reverse interaction when a missing fact could change the decision, scope, risk, or output.
- Use prompt chaining when a task is too broad for one reliable response. Pass verified artifacts between stages and preserve provenance.
- Treat the first response as a draft. Iterate against explicit criteria and keep the revision only when it improves the result.

## Responsible use

Before using AI, assess suitability, expected benefit, complexity, need for human judgment, and privacy, security, bias, legal, regulatory, and operational risks. Record the decision.

Prompts must distinguish facts, observations, assumptions, hypotheses, and recommendations. Require reliable sources for consequential claims, protect confidential and personal data, apply human review when impact or accuracy warrants it, and make uncertainty visible. Model confidence is not verification.

## Evidence

Assign IDs E001 etc. Record source, date, excerpt or observation, permission, and confidence. Mark unsupported claims as hypotheses. Do not equate model agreement with verification.

## Stage gates

- Discovery: identifiable buyer and plausible recurring problem; otherwise research.
- Validation: predeclared behavioral test and observed result; otherwise experiment.
- Product: minimum journey and testable acceptance criteria.
- Build: tested increment, security checks, and rollback evidence.
- Launch: authorized release, honest offer, and measurement.
- Growth: baseline, guardrails, and bounded experiments.

Gates are recommendations, not automatic approvals.

## Handoff

Store artifacts with stage, skill, date, input references, evidence, assumptions, verdict, acceptance checks, and next action. Use a decision log for changes. Never overwrite verified facts with speculation.

## Quality gate

Before handoff, check prompt clarity, context, role, examples, constraints, output format, evaluation steps, evidence, privacy, uncertainty, and reproducibility. If a check fails, revise the prompt or mark the gap explicitly.

## Attribution

Design adapted from the supplied Persian Fanap booklet based on PMI's *Talking to AI: Prompt Engineering for Project Managers* (summer 1404), particularly RTF, CREATE, AI suitability screening, iterative refinement, prompt chaining, reverse interaction, and responsible use. The founder-specific taxonomy, workflows, and examples are original adaptations, not official PMI materials or endorsements.
