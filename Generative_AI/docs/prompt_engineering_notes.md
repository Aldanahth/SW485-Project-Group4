# Prompt Engineering Notes (Phase 2, Part B)

This document explains how the two prompt templates were designed, how domain knowledge shaped them, what we learned while testing them, and which prompt engineering practices we followed. The templates themselves are documented in `Generative_AI/prompt_design_rationale.md` and implemented in `Generative_AI/genai_utils.py`. The test results are in `Generative_AI/Phase2_Generative_AI.ipynb`.

## 1. Thought process behind each template

### Template 1: Advisor Briefing (`advisor`)

The reader is an academic advisor who has to decide quickly which students to contact and what to discuss. We therefore asked for:

- a short, structured briefing (120-160 words);
- the prediction and its probability, stated as a prediction and never as a fact;
- the few most relevant indicators from the student's record;
- the cluster profile, when one is available;
- two to three concrete follow-up actions.

We kept the language professional but plain, because advisors are not machine learning specialists. The prompt explicitly separates what the model predicted from what the record shows, so that a reader cannot mistake a probability for a confirmed outcome.

### Template 2: Student Outreach (`student`)

The reader is the student, who may be worried or unaware of any risk. We asked for:

- a warm, encouraging tone (90-130 words);
- no machine learning terms, probabilities, or cluster names;
- two to three practical next steps, such as meeting an advisor or checking tuition status with student services;
- no label such as "dropout" or "at risk" presented as a certainty.

The same structured input is used for both templates. Only the audience, tone, level of detail, and recommended actions change. This let us compare the templates fairly.

## 2. How domain knowledge influenced the design

- **Early-warning timing.** The model predicts after the first semester, so the prompts only use enrollment information and first-semester academic data. Second-semester columns and the actual `Target` label are excluded.
- **Financial and academic factors.** Phase 1 analysis showed that tuition status, scholarship status, and first-semester approved units are associated with dropout. The prompts therefore ask the model to mention these indicators when they appear in the record.
- **Association is not causation.** Feature importance describes the model overall, not one student. A tuition status that is not up to date does not prove an unpaid balance, and zero recorded evaluations does not prove absence. The prompts forbid causal claims.
- **Clusters add context, not diagnoses.** The K-Means clusters describe group patterns (for example, mature transfer students or students with no progress). The prompts use the cluster profile only when it is provided and forbid inventing one when it is missing.
- **Sensitive information.** Student records contain fields such as debtor status, special educational needs, and age. Our tests showed that these can leak into generated text, so the code now restricts the model to an allow-list of fields (tested in Section 3.5 of the notebook: 4 of 10 outputs had a sensitive term before, 0 of 10 after).
- **Human review.** Advising decisions affect people, so every generated text is a draft for an advisor to review.

## 3. Lessons learned during prompt testing

1. **Instructions are not guarantees.** The prompts told the model not to over-claim, and most outputs followed that. But some repeated sensitive fields, and one student message called the student a debtor. Safety rules for data belong in code (an allow-list), not only in the prompt.
2. **The model fills gaps with plausible stories.** When the data was thin, some outputs added circumstances that were never provided, for example work or family commitments. The prompt should say "use only the provided data", and a human should review the text.
3. **Length limits are suggestions.** In the first run only 1 of 10 outputs fell inside the requested word range, 5 of 10 after the first fix, and 8 of 10 after the final changes. Length should be enforced in code, and the code now cuts at 160 words.
4. **Reasoning models need a token budget.** `openai/gpt-oss-20b` sometimes returned empty text because hidden reasoning used the whole output budget. We set `reasoning_effort="low"` and `max_completion_tokens=2048`, and we retry on empty responses.
5. **Automatic metrics need checking.** Word count, keyword alignment, readability, and the simulated rating helped us compare templates, but the keyword metric favors the longer advisor template, and our first version of the metrics had bugs that we only found by reading the outputs.
6. **External APIs fail.** The first provider returned repeated 503 and 429 errors and had a small daily quota. We added retries, saved every output as it was generated, and finally switched provider. Keeping the model call in one function made that switch small.
7. **Result.** The advisor template is the recommended one. The student template stays a draft that an advisor reviews before any student sees it.

## 4. References to prompt engineering best practices

The practices we applied were: give the model a clear role and audience, state the task and the output format, set length limits, supply only the needed context in a structured way, say what must not be done, and test with several examples.

- Anthropic, "Prompt engineering overview": https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/overview
- OpenAI, "Prompt engineering" guide: https://platform.openai.com/docs/guides/prompt-engineering
- Brown, T. et al. (2020). "Language Models are Few-Shot Learners." NeurIPS.
- Schulhoff, S. et al. (2024). "The Prompt Report: A Systematic Survey of Prompting Techniques." arXiv:2406.06608.
- Kincaid, J. P., Fishburne, R. P., Rogers, R. L., and Chissom, B. S. (1975). "Derivation of New Readability Formulas for Automated Readability Index, Fog Count, and Flesch Reading Ease Formula for Navy Enlisted Personnel." Naval Technical Training Command, Research Branch Report 8-75.
- Groq documentation, OpenAI compatibility (console.groq.com/docs).

## 5. Use of AI tools

Claude (Anthropic) was used to help structure and phrase this document and the evaluation. The test cases, generated outputs, and metrics come from running the project's own code, and all text was reviewed by the author.