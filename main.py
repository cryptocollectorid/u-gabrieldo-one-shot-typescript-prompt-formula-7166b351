"""One-Shot TypeScript Prompt Formula.

Writes a reusable prompt formula to /output/entry.txt: the text a
developer pastes to an AI coding agent to ship a clean, zero-bug
TypeScript app in a single pass. Gate: UTF-8 text, 1-1000 characters,
not only whitespace.

Revision 2: stricter verify gate (`npx tsc --noEmit` before build/lint/test)
and a fill-every-placeholder rule, so no bracketed token ships.
"""

import os

FORMULA = (
    "You are a senior TypeScript engineer. Build [APP] - [ONE-SENTENCE GOAL] - "
    "for [USER] with [STACK]. Non-negotiable: strict mode on; no `any`, no `as` "
    "casts, no @ts-ignore, no eslint-disable; every function fully typed; every "
    "error handled explicitly - no empty catch, no unhandled promise, no silent "
    "failure. Validate every input at the boundary (API, env, user input) with "
    "runtime checks; never trust a type alone. Ship [FEATURES] only, nothing "
    "extra, no TODOs, no dead code. If a requirement is ambiguous, pick the "
    "safest reading and note the assumption. Fill every [PLACEHOLDER] - never "
    "ship a bracketed token. "
    "Then verify: run `npx tsc --noEmit`, `npm run build`, `npm run lint`, "
    "`npm test` (cover [HAPPY PATH] and [EDGE CASES]); run the app end to end. "
    "Paste the exact commands and their output as proof. If any gate fails, "
    "fix it and re-run the whole loop. Call it shipped only when all four "
    "gates are green - never with a warning, a skipped test, or a promise to "
    "fix it later."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
