# agent-quizzes

An **agent-first, topic-agnostic collection of interactive technical quizzes** designed to be played in two ways:

1. **Interactively with an AI Coding Agent** (Antigravity, Claude Code, Codex, Cursor, etc.) — the agent acts as a tutor/quizmaster, asks one question at a time, uses interactive choice prompts where supported, evaluates code fixes and free-text explanations, and updates your progress tracker.
2. **Self-paced in Markdown / on GitHub** — every question has a folded `<details>` spoiler block containing the solution and an in-depth explanation, so you can read and test yourself directly in a browser or editor without accidental spoilers.

---

## Quiz Catalog

| Topic | Quiz Track | Language | Scope | Questions |
| :--- | :--- | :---: | :--- | :---: |
| **Rust** | [The Rust Programming Language (Ch. 1–21)](quizzes/rust/rust-book-quiz.md) | DE | Edition 2024 (`let...else`, `async`/`await`, Ownership, Lifetimes, Smart Pointers, Concurrency, Unsafe, Macros) | **168** (8 / chapter) |

*(Planned / extensible to C, C++, Go, Python, Linux Kernel, Formal Methods / Lean / TLA+, Distributed Systems, and more — see [Adding a New Quiz Track](#adding-a-new-quiz-track).)*

---

## Standardized Question Formats

To test real understanding rather than surface memorization, quizzes combine six complementary formats:

- **`[Single Choice]`** — Exactly one correct answer (`A`–`D`).
- **`[Multiple Choice]`** — Two or more correct answers (`A`–`D`), explicitly marked.
- **`[Does It Compile?]` / `[Kompiliert das?]`** — Predict whether a tricky snippet compiles, panics, or outputs a specific value, and why.
- **`[Bug Hunt / Code Fix]` / `[Bug-Suche / Code-Fix]`** — Spot the defect in a short snippet and provide the minimal fix.
- **`[Code Fill-in]` / `[Code-Lückentext]`** — Fill in missing types, lifetimes, traits, keywords, or operators (`/* (1) */`, `/* (2) */`, …).
- **`[Free Text]` / `[Freitext]`** — Explain a core concept in 1–2 sentences in your own words (evaluated against rubric points in the solution block).

---

## Playing with an AI Agent

Open this repository in your preferred AI coding agent (it will automatically pick up [`AGENTS.md`](AGENTS.md)) and prompt it naturally:

- *"Quiz me on Chapter 1 of the Rust quiz."*
- *"Continue the Rust quiz where we left off."*
- *"Ask me only the 'Does it compile?' questions from Chapter 4 (Ownership)."*
- *"Run a review round on all missed question IDs recorded in the progress tracker."*

See [`AGENTS.md`](AGENTS.md) for the exact moderation rules the agent follows.

---

## Adding a New Quiz Track

1. Create a topic folder under `quizzes/<topic>/` (e.g., `quizzes/cpp/`, `quizzes/lean/`, `quizzes/linux-kernel/`).
2. Copy [`templates/quiz-template.md`](templates/quiz-template.md) or ask your AI agent:
   > *"Create a new quiz track in `quizzes/<topic>/` covering `<book / spec / chapters>` following `AGENTS.md` and `templates/quiz-template.md`, and verify all code snippets."*
3. Register the new track in the [Quiz Catalog](#quiz-catalog) table above.
4. Validate structure, spoiler blocks, code fences, and internal anchor links:
   ```bash
   python3 scripts/validate_quizzes.py
   ```

---

## License

Released under the [MIT License](LICENSE).
