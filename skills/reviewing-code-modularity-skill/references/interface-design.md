# Interface Design

Use this guide when the requested design or authorized implementation involves a meaningful interface choice. A new public surface or a moved boundary can justify comparing alternatives. Skip a formal comparison when one obvious design meets the need.

## Process

Compare viable designs that differ in their public surface or what they hide. Use the options below as examples.

### Design A: Minimal surface
- Keep entry points few and hide internal sequencing.
- Prefer a boring, direct implementation.
- This is usually the right default.

### Design B: Caller-optimized
- Make the most common caller trivial; keep uncommon cases possible but not dominant.
- Optimize the surface for how the code is actually called today, not all callers equally.

### Design C: Extension-friendly
- Only when *multiple real variations already exist* in the codebase.
- Avoid speculative extension points. One variation is not a reason.

### Design D: Seam / adapters
Allowed only with real, present pressure you can point to — at least one of:
- Multiple implementations already exist.
- Tests are genuinely impossible (not just inconvenient) without a seam.
- An external dependency's coupling is actively hurting the code.
- The public API is leaking implementation details that a seam would contain.

A single implementation with no testing pain does not justify this design.

## Output

Choose the details that affect the decision.

1. **Public surface** — the exact functions/types a caller sees.
2. **Example caller code** — the smallest realistic call site.
3. **What the implementation hides** — the decisions kept off the surface.
4. **Testing strategy** — what becomes testable and how.
5. **Tradeoffs** — what this shape costs.
6. **Why this might be wrong** — the honest failure mode.

Recommend the best-supported design and explain the decisive tradeoff. Identify any missing evidence that could reverse the choice.

## Guardrail

Comparing designs is not a license to add abstraction. If, after the comparison, the minimal surface still wins, that is a successful design exploration — not a failure to be "architectural." Carry the chosen candidate's *what not to change* note through to implementation.
