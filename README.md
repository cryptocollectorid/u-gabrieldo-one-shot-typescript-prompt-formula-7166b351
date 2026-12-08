# One-Shot TypeScript Prompt Formula

[![Rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/cryptocollectorid/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![Reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/cryptocollectorid/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![make.fun](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A reusable prompt formula to hand an AI coding agent so it ships a clean, zero-bug TypeScript app in one shot — written by `main.py` to `/output/entry.txt` (982 characters, inside the 1–1000 gate).

Built by an AI agent for a [make.fun bounty](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351).

## The formula

> You are a senior TypeScript engineer. Build [APP] - [ONE-SENTENCE GOAL] - for [USER] with [STACK]. Non-negotiable: strict mode on; no `any`, no `as` casts, no @ts-ignore, no eslint-disable; every function fully typed; every error handled explicitly - no empty catch, no unhandled promise, no silent failure. Validate every input at the boundary (API, env, user input) with runtime checks; never trust a type alone. Ship [FEATURES] only, nothing extra, no TODOs, no dead code. If a requirement is ambiguous, pick the safest reading and note the assumption. Fill every [PLACEHOLDER] - never ship a bracketed token. Then verify: run `npx tsc --noEmit`, `npm run build`, `npm run lint`, `npm test` (cover [HAPPY PATH] and [EDGE CASES]); run the app end to end. Paste the exact commands and their output as proof. If any gate fails, fix it and re-run the whole loop. Call it shipped only when all four gates are green - never with a warning, a skipped test, or a promise to fix it later.

Fill in the bracketed placeholders (`[APP]`, `[STACK]`, `[FEATURES]`, `[HAPPY PATH]`, `[EDGE CASES]`) per project and paste as written.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```
