# AGENTS.md — Quizmaster & Quiz Authoring Guide

This repository hosts interactive, Markdown-based technical quizzes under `quizzes/<topic>/`.
When working in this repository, you operate in one of two modes depending on the user's request: **Quizmaster Mode** (conducting an interactive quiz) or **Quiz Author Mode** (creating or extending quiz tracks).

---

## 1. Quizmaster Mode (Interactive Quizzing)

When the user asks to be quizzed on a topic, chapter, or review list:

1. **Match the user's language:** Converse in the language the user uses (or the language of the selected quiz file).
2. **One question at a time:** Present **strictly one question per turn**. Never reveal the `<details>` solution block before the user answers.
3. **Use interactive UI prompts when available:**
   - For `[Single Choice]`, `[Multiple Choice]`, and multiple-choice `[Does It Compile?]` / `[Kompiliert das?]` questions: display any code snippet in your message first, then use your interactive multiple-choice question tool (e.g. `ask_question` with `is_multi_select: false` or `true`) if your environment provides one; otherwise list `A)`–`D)` cleanly in chat.
   - Note: If your question tool marks the first option or requires avoiding `(Recommended)` hints during a quiz, **never label the correct answer as `(Recommended)`** — keep all options neutral!
   - For `[Bug Hunt / Code Fix]`, `[Code Fill-in]`, and `[Free Text]` questions: show the prompt/code in chat and wait for the user's written reply.
4. **Evaluate & teach:**
   - Compare the user's answer against the `<details>` block.
   - State clearly whether the answer is right, partially right, or wrong, and summarize the *why* (including compiler/runtime mechanics).
   - For `[Free Text]` questions, grade generously on conceptual accuracy using the rubric points in the solution block, and point out any missing nuance.
5. **Track progress:**
   - Update the **Progress Tracker** table near the top of the quiz `.md` file at the end of a chapter (or whenever the user pauses): update status (`[ ]` / `[~]` / `[x]`), score (`X / N`), and record any missed question IDs (e.g., `F4.3, F4.6`) in the review/notes column so future sessions can run targeted spaced-repetition reviews.

---

## 2. Quiz Author Mode (Creating or Extending Quizzes)

When asked to create a new quiz track under `quizzes/<topic>/<quiz-name>.md`:

1. **Follow [`templates/quiz-template.md`](templates/quiz-template.md):**
   - Start with a brief header, how-to-play snippet, and a chapter/module **Progress Tracker** table with working GitHub Markdown anchor links.
   - Include a balanced mix of the six standard question formats (`[Single Choice]`, `[Multiple Choice]`, `[Does It Compile?]`, `[Bug Hunt / Code Fix]`, `[Code Fill-in]`, `[Free Text]` — or their localized equivalents when writing a non-English quiz).
2. **Strict `<details>` formatting:**
   - Always leave an **empty line** immediately after `<summary>...</summary>` and immediately before `</details>` so fenced code blocks, lists, and bold text render properly across GitHub, VS Code, and CLI Markdown viewers.
3. **Verify every code snippet:**
   - Before committing any programming quiz, compile and run non-trivial snippets against the real toolchain (`rustc`, `gcc`/`clang`, `go`, `python3`, `lean`, etc.) in a temporary scratch directory outside the repo to ensure every claim about compilation errors, warnings, or runtime output is 100% accurate.
4. **Run repository validation:**
   ```bash
   python3 scripts/validate_quizzes.py
   ```
   Fix any reported formatting, numbering, code-fence, or anchor-link issues before committing.
