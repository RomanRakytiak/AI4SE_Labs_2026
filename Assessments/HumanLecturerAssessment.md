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

# Week 05 Designing
- Awarded: 4.5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1.5b
- Commentary: drafting options first, deep diving second is nice, it lead to pretty comprehrensive and readable comparison at the end

## Task 2
- Awarded: 1b
- Commentary: quite detailed and in-depth reiterations on the ADR; the resulting document looks good, but it lacks explicit reasoning behind the decision (the decision drivers indicate the parameters we are looking for, but we need explanation on how the selected architecture meets them, and how it is better than the others - such explanation CAN be inferred from other sections, but the issue is that every person will do this differently); the decision matrix, requirement coverage, component and data flow are great additions; the diagram should follow some formal convetion (Mermail, C4, UML, ...) over ASCII art, but it's great that is featured in the document

## Task 3
- Awarded: 2b
- Commentary: the skill looks great - structured workflows, clear intent and quality checks; the speed gain you observed with skill is great - it should lead to need for less complex prompts and potentially less interactions with the LLM; the shortcomings of output quality can be mitigated by refining the skill; the habit of storing completed (complex) tasks/sessions as skills and reusing them can help you create your own personal toolbox you can rely on

# Week 06 Implementation
- Awarded: 3.5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 0.5b
- Commentary: CLI commands are the most reasonable option here, so nice; nice touch about .git cleanup

## Task 2
- Awarded: 0.5b
- Commentary: for code files, it would have been better to employ AST-based processing; since you are using line-based chunking, it is good that you mitigate context-based information loss by partial chunk overlap; great that you allow also non-python files

## Task 3
- Awarded: 1b
- Commentary: for embedding, identifying tokens in code an hashing them is kind of unusual to me, but it counts as semantics, so it's nice for me - a more common approach was to use TF-IDF; however, and embedder model was the aim here; for storage a vector database would have been prefered over plain JSON

## Task 4
- Awarded: 0.5b
- Commentary: cosine for vector similarity is the default, but usually also the best, so nice

## Task 5
- Awarded: 1b
- Commentary: nice touch about using a prompt framework; good that your setup was able to deal with most test cases; nice that you analyse the failing cases 

## Bonus 1
- Awarded: 0b
- Commentary: nothing submitted

# Week 08 Dissecting
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1 - System prompt
- Awarded: 0.5b

## Task 2 - Slash command
- Awarded: 0.5b

## Task 3 - AGENTS.md
- Awarded: 0.5b

## Task 4 - Profile / mode
- Awarded: 0.5b

## Task 5 - Skill
- Awarded: 0.5b

## Task 6 - Subagents
- Awarded: 0.5b

## Task 7 - MCP tools
- Awarded: 0.5b

## Task 8 - Rules
- Awarded: 0.5b

## Task 9 - Stored configuration
- Awarded: 1b

## Task 10 - Bonus: typical LLM workflow
- Awarded: 0b
