# Assessment by human lecturer

# Week 03 Prompting
- Awarded: 4b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1b
- Commentary: nice choices; ReAct also serves as agentic network topology; PRIME is your unique choice among your classmates; look up also different prompting styles such as CoT, think tags, ToT, few-shot

## Task 2
- Awarded: 1b
- Commentary: run times are discussed; visualisations and results are consired from Task 4; a nice would be violit plot of run times

## Task 3
- Awarded: 1b
- Commentary: sure, once we have accurate SQL generator, we may optimize towards queries that retrieve the same, but are better in some way; token count (heuristic is okay - absolute numbers may not be important, if we just want to compare between different approaches - alternatively, you can use the tiktoken library) directly relates to API costs, so it's a nice idea; alternatives are query complexity (JOIN, Subselect counts) or query execution time

## Task 4
- Awarded: 1b
- Commentary: the visualisations are nice as the interpretations; comments about low token availability but potential need to re-run the experements are good addition; when metrics are not on the same scale, it is usually better to draw them in separate graphs; what is missing here is assessment of statistical significance between prompts (statistical tests - whether parametric or non-parametric)

# Week 04 Requirements
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 5b
- Commentary: deterministic validation before revision is nice; good that you cap iteration count; careful about restricting input file extensions - you might miss important files in a different corpus; per-document extraction is a nice way to prevent document content mixups and naturally identify source documents of extracted requirements; explicitly communicated common scheme for all prompts (RTF) is a nice idea - it eliminates ambiguity in explaining the network's behavior; merged candidate trace and unresolved issues are nice additions to the output document; dropping candidates on revision pass to preview candidate inflation is nice; valid JSON retries is a thoughtful addition; careful about losing IDs across feedback iterations
- Breakdown:

| SPEC | IS_MET | POINTS | COMMENTARY |
|---|---|---|---|
| ANS1. At least 3 agentic (LLM-invoking) nodes | Yes | 0.4 | |
| ANS2. At least 1 deterministic (non-AI) node | Yes | 0.4 | |
| ANS3. At least 1 feedback loop | Yes | 0.4 | |
| ANS4. At least 3 different LLM models | Yes | 0.4 | |
| ANS5. Implemented in Python's LangGraph framework | Yes | 0.4 | |
| OS1. Single structured document | Yes | 0.33 | |
| OS2. Unique identification of each requirement | Yes | 0.33 | |
| OS3. No (semantically) duplicate requirements | Yes | 0.33 | |
| OS4. Tracing - for each requirement, from which input documents was it derived? | Yes | 0.33 | |
| OS5. Each requirement should have a short descriptive name and a paragraph-long explanation | Yes | 0.33 | |
| OS6. Each requirement should have assigned its priority; priority scale should be explained in the document | Yes | 0.33 | |
| OS7. Consistency across requirements - consistent language and vocabulary, no semantically contradictive/conflicting requirements | Yes | 0.33 | |
| OS8. Completeness - Make sure not to ignore requirements from the input documents | Yes | 0.33 | |
| OS9. Blacklist - if an identified requirement is discarded because it is confiting, or nonsensical, it should also be recorded in separate section with explanation why it was discarded | Yes | 0.33 | |
