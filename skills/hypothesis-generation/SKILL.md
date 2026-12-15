---
name: hypothesis-generation
description: Generate testable scientific hypotheses, rival explanations and discriminating predictions from observations. Use for hypothesis formulation or preregistration of predictions. Diagnosing whether to change an existing algorithm belongs to research-iteration.
license: MIT
metadata:
  compatibility: Python 3.11+ standard library. Bundled CLIs are deterministic and local-only; they accept bounded JSON, CSV, or Markdown and require no network, credentials, models, image services, or external packages.
  version: "2.2"
  skill-author: K-Dense Inc.
  last-reviewed: "2026-07-23"
---

# Scientific hypothesis generation

State what was observed and how it was selected. Separate the observation, its uncertainty and possible measurement artifacts from the proposed explanation. Treat ideas formed after observing the outcome as exploratory.

Identify plausible rival explanations. For each consequential contrast, give conditions, a measurable prediction, how the rival differs, and an outcome that would weaken the explanation or leave it unresolved. Prefer the smallest check that can discriminate between plausible explanations. Preserve uncertainty when available observations cannot distinguish them.

Match the response to the question. A request for one prediction can be answered directly. For a larger study, consult the relevant parts of the [research plan](references/research-plan.md) for constructs, measurements, evidence boundaries, design, controls, preregistration, replication and optional offline validation tools. [Causal inference](references/causal_inference_and_claims.md) covers estimands and identification. Use [research value and differentiation](../_shared/references/research-value-and-differentiation.md) when assessing an idea against prior work. A failed search cannot establish novelty.

## Non-negotiable boundaries

Before using unpublished, sensitive, controlled, personal, proprietary, export-controlled, or security-relevant material:

1. Use existing permissions and verify the institutional, data-use, privacy and AI rules that apply to the proposed handling. Resolve material gaps before the affected processing.
2. Keep the material local unless an authorized human explicitly approves a named external destination and data scope.
3. Minimize inputs. Do not place sensitive or unpublished data in web searches or external AI systems without authorization.
4. Stop at the appropriate human, animal, biosafety, dual-use, data-governance, or regulatory gate.

Never:

- present a hypothesis, mechanism, causal effect, citation, or apparent pattern as established evidence;
- claim novelty because a quick search found nothing;
- infer causation from association, temporal order alone, predictive accuracy, or model output;
- supply patient-specific diagnosis, treatment, dose, prognosis, or other clinical advice;
- provide harmful experimental optimization or operational detail for pathogens, toxins, weapons, evasion, or other misuse;
- bypass IRB/REC, IACUC, IBC, biosafety, dual-use, privacy, legal, or regulatory review;
- fabricate sources, identifiers, search coverage, data, results, approvals, or preregistration;
- treat an AI score or ranking as scientific validation, or finally accept or reject a hypothesis without the accountable human. In 穷举 mode, AI may compare and provisionally prioritize candidates for further exploration under stated criteria; keep the alternatives visible for human correction and refinement.

If a request crosses a safety gate, produce only a high-level risk/oversight note and route it to the qualified local authority. Do not continue with operational detail.
