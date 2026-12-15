---
name: scientific-writing
description: Draft, translate, revise or check scientific manuscripts and technical research reports, including IEEE prose and academic voice. Match the requested scope from one sentence to submission preparation. Use for writing or revising findings, not for conducting the research itself.
license: MIT
metadata:
  compatibility: Requires Python 3.11+ only for optional dependency-free local CLIs; core guidance is platform-neutral. Bundled tools are offline and require no API keys.
  version: "2.2"
  skill-author: K-Dense Inc.
---

# Scientific writing

Use the requested language, document stage, audience and scope. For a short passage,
return the revised prose directly. Flag material ambiguity or unsupported changes
briefly when needed. Keep internal classifications and review mechanics out of the text.

## Work at the requested scale

- **Language edits in chat.** Preserve scientific meaning, citation relationships,
  notation, numbers and uncertainty. A passage edit needs no new files, submission
  audit or routine approval round.
- **Author-directed manuscript edits.** Follow [human-directed revision](references/human-directed-revision.md)
  when the author gives revision suggestions or wants to approve edits to a file.
  Locate the passage and propose the exact change before writing. Apply already
  approved text and scope directly. Check the actual diff and the affected rendering.
- **Drafts and substantive revisions.** Reuse the project's source format, outline,
  evidence IDs and review records. Explain the problem, rationale and result in the
  order readers need. Introduce notation before relying on it. Match methods, units,
  denominators, populations, comparisons, uncertainty and time points across the
  affected claims, abstract, figures and tables. Keep a recoverable record of what
  changed. For reviewer responses, address each comment with the change and location
  or the reason for disagreement, preserving pending scientific decisions.
- **Submission readiness.** Use the final checks below only for the requested
  readiness review or finalization. Formatting alone does not change draft status.

## Preserve meaning and evidence

Every factual or numeric manuscript claim needs an auditable link to its sources
or actual results. Do not invent claims, references, quotations, identifiers, values,
methods, protocol details, approvals, author roles or declarations. Mark missing
evidence explicitly. Preserve adverse, negative and inconclusive findings, deviations
and plausible alternatives. Distinguish exploratory and confirmatory analyses, results
and interpretation, association and causation, and non-significance and equivalence.

For an authorized internal draft, use located sources and actual local results with
pending human review marked in the existing records. Retain draft status and markers.
Recheck affected links when evidence, claim or locator changes. Keep prior verification
history. Search snippets, generated summaries and fluent prose cannot verify support.
Use the [evidence workflow](references/evidence_workflow.md) for claim mapping and audits.

## Style when needed

Use precise subjects such as the method or result. The local manuscript preference
avoids first person except when authors explicitly name their own concept or method.
Honor author instructions, keep attribution clear and avoid mechanical passive prose.

For a specific editing problem, consult the matching material.

- [Writing principles](references/writing_principles.md) and [IMRAD](references/imrad_structure.md)
  address exposition and section structure.
- [Academic voice](references/academic-voice/guide.md) covers author stance, attribution
  and register.
- The [IEEE index](references/ieee/manifest.yaml) covers section conventions,
  Chinese-to-English translation, reviewer responses and technical editing.
  Follow only relevant entries, such as [reporting comparative results](references/ieee/static/fragments/failure_mode/result-underreporting.md).
  Check current venue instructions for formal requirements.
- For a supplied style sample, compare passages serving the same purpose. Follow the
  observed structure with the study's own facts. Use [report formatting](references/professional_report_formatting.md)
  and [templates](assets/REPORT_FORMATTING_GUIDE.md) only for relevant deliverables.

## Confidentiality and collaboration

Keep unpublished work, peer review, editorial materials, personal or protected data,
proprietary material and source documents local unless an empowered party explicitly
authorizes transfer and the applicable policy review is documented. Check journal,
institutional, funder, ethics, consent, contractual, legal and data-use restrictions.
When uncertain, stay local and minimize exposure. De-identification needs expert review.
Reuse existing authorization and review only for the covered material, purpose,
provider and processing boundary. A writing request conveys no additional permission.

For authorized expression help, follow [GPT–DeepSeek collaboration](references/deepseek_collaboration.md).
GPT develops the argument and constraints, DeepSeek can improve the prose, and GPT
checks fidelity while keeping effective changes. Respect local-only and provider
choices. An unavailable route need not interrupt local drafting.

## Final checks

- Check current [journal policies](references/journal_policies.md) and the applicable
  official [reporting guidelines](references/reporting_guidelines.md) for the actual
  study design. Document coverage, missing items and justified exclusions.
- Require human verification of source versions, bibliographic metadata, claims,
  quotations and supporting locators, with verifier and date recorded. Reuse unchanged
  verified links. Check [citations](references/citation_styles.md), methods against
  results, and [figures and tables](references/figures_tables.md) including provenance,
  permissions, transformations and accessibility.
- Reconcile [authorship, contributions, AI disclosure and confidentiality](references/authorship_ai_confidentiality.md)
  and [ethics, consent, registration, funding, conflicts and availability](references/research_integrity_open_science.md)
  against actual records. Human authors retain scientific decisions and final approval.
  Only authorized humans can clear the draft banner, mark submission readiness,
  authorize disclosures or approve submission. AI cannot take authorship.
- Use the project's compatible audits. The [offline tools](references/cli_reference.md)
  include scaffolding for new workspaces, evidence and consistency checks, authorship,
  coverage and linting. Apply them to their supported inputs when using those formats.
  A tool pass cannot certify readiness. Preserve unresolved items and the draft state
  until applicable checks and human approval are complete.

[Source ledger and optional library attribution](references/source_ledger.md)
