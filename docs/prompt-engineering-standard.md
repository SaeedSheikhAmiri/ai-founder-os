# Prompt Engineering Standard

This standard makes the repository's founder workflows follow a repeatable, evidence-aware prompt practice. It is an original adaptation of the supplied Persian project-management booklet and is not an official PMI publication.

## 1. Decide whether AI is appropriate

Before writing a prompt, run this seven-question screen:

1. Is the work repetitive, time-consuming, or suitable for an informed assistant?
2. Can a language model perform, improve, or partially automate it?
3. How complex is the problem?
4. Does it require brainstorming, novel ideas, or unusual approaches?
5. What measurable benefit is expected in time, quality, insight, or decision support?
6. What privacy, security, bias, legal, regulatory, or operational risks apply?
7. Based on these answers, should AI be used, used with human review, or avoided?

Record the decision and the reason in the artifact.

## 2. Choose the prompt frame

Use RTF for a focused request:

- **Role**: the expertise and perspective the assistant should use.
- **Task**: one clearly bounded objective.
- **Format**: the required response structure.

Use CREATE for complex work:

- **Character**: persona, expertise, working attitude, and relevant context.
- **Request**: the exact outcome to produce.
- **Examples**: positive examples, counterexamples, schemas, or reference artifacts.
- **Adjustments and constraints**: scope, exclusions, audience, tone, language, tools, time, privacy, and quality limits.
- **Types of output**: the artifacts, fields, tables, decisions, or alternatives required.
- **Evaluation and steps**: method, sequence, acceptance criteria, verification, uncertainty handling, and handoff.

Use a lighter frame only when the task is genuinely simple. The level of structure must match task complexity.

## 3. Make prompts precise

Every non-trivial request should state:

- the objective and intended audience
- relevant context and inputs
- assumptions that may be used
- constraints and exclusions
- the expected output format
- sources or evidence requirements
- how uncertainty, missing data, and conflicting evidence should be handled
- acceptance criteria and next action

Avoid unexplained acronyms, ambiguous pronouns, irrelevant context, and requests that combine unrelated outcomes.

## 4. Require responsible use

Prompts and workflows must:

- request verification and citations for consequential claims
- distinguish facts, observations, assumptions, hypotheses, and recommendations
- avoid exposing confidential, personal, financial, credential, or regulated data to an unsuitable model
- apply access controls, minimization, redaction, and retention limits
- identify bias, safety, legal, and compliance risks
- require human review where the impact or required accuracy warrants it
- record model, source, date, and decision context when reproducibility matters
- make limitations and unresolved uncertainty visible

Never treat model confidence or agreement as proof.

## 5. Use iterative refinement

Treat the first response as a draft. Iterate through this loop:

1. Define the desired result and success criteria.
2. Run the prompt.
3. Inspect the response for accuracy, relevance, completeness, structure, tone, safety, and unsupported claims.
4. Identify the smallest prompt or input change that addresses the gap.
5. Run a controlled revision and compare it with the prior result.
6. Keep the revision only when it improves the criteria without introducing a new failure.
7. Save the final prompt, important inputs, evidence, decision, and next action.

Use prompt chaining when a task is too broad for one reliable response. Pass verified artifacts between stages and preserve their provenance.

## 6. Use reverse interaction when needed

The assistant should ask targeted questions before acting when a missing fact could materially change the recommendation, scope, risk, or output. Questions should be minimal, decision-relevant, and resolved before dependent work proceeds.

## 7. Standard output contract

For complex work, return these sections unless the requester explicitly chooses another format:

1. **Decision or result**
2. **Assumptions**
3. **Evidence and sources**
4. **Risks, limitations, and unresolved questions**
5. **Acceptance checks**
6. **Next action and handoff**

A skill may add domain-specific sections, but it should preserve the same distinction between evidence and inference.

## 8. Quality gate

Before handoff, check:

- Is the prompt accurate, clear, relevant, and sufficiently contextualized?
- Is the role or character appropriate?
- Are examples useful and valid?
- Are constraints and exclusions explicit?
- Are output types and formatting testable?
- Are evaluation steps and acceptance criteria present?
- Were alternatives or iterations compared where useful?
- Are claims supported and sensitive data protected?
- Can another person reproduce the decision from the saved artifact?

If a check fails, revise the prompt or mark the gap explicitly instead of presenting the output as complete.
