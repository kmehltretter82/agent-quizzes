# <Topic / Book Title> — Interactive Quiz

Short description of the source material, version/edition, and total question count.

- `[Single Choice]` — Exactly one option (`A`–`D`) is correct.
- `[Multiple Choice]` — Multiple options (`A`–`D`) can be correct.
- `[Does It Compile?]` — Predict compilation success/failure and runtime behavior.
- `[Bug Hunt / Code Fix]` — Identify the bug and provide the corrected code.
- `[Code Fill-in]` — Fill in the numbered placeholders (`/* (1) */`, `/* (2) */`, …).
- `[Free Text]` — Explain the concept in 1–2 sentences in your own words.

---

## Progress Tracker

Status legend: `[ ] Open` · `[~] In Progress` · `[x] Completed`

| Ch. | Topic | Status | Score | Review (Question IDs / Notes) |
| :--- | :--- | :--- | :---: | :--- |
| **1** | [Chapter 1 Title](#chapter-1-chapter-1-title) | `[ ] Open` | `0 / 6` | – |
| **Total** | | | **`0 / 6`** | |

---

## Chapter 1: Chapter 1 Title
> **Source Sections:** §1.1 – §1.3 | **Related Exercises:** `optional`

### Q1.1 `[Single Choice]` — Short Descriptive Title
Question prompt here.

- **A)** First option
- **B)** Second option
- **C)** Third option
- **D)** Fourth option

<details>
<summary>Show solution</summary>

**Correct Answer:** **B**

**Explanation:** Concise explanation referencing the relevant section (§1.1).

</details>

### Q1.2 `[Multiple Choice]` — Short Descriptive Title
Question prompt here. *(Select all that apply)*

- **A)** First option
- **B)** Second option
- **C)** Third option
- **D)** Fourth option

<details>
<summary>Show solution</summary>

**Correct Answers:** **A, C**

**Explanation:** Concise explanation of why A and C hold and why B and D do not.

</details>

### Q1.3 `[Does It Compile?]` — Short Descriptive Title
What happens when compiling and running this program?

```rust
fn main() {
    let x = 42;
    println!("{x}");
}
```

- **A)** Compiles and prints `42`.
- **B)** Compiles, panics at runtime.
- **C)** Fails to compile because ...
- **D)** Fails to compile because ...

<details>
<summary>Show solution</summary>

**Correct Answer:** **A**

**Explanation:** Why the compiler accepts or rejects it.

</details>

### Q1.4 `[Bug Hunt / Code Fix]` — Short Descriptive Title
Spot the bug in the snippet below and provide a minimal fix:

```rust
fn main() {
    let x = 5;
    x = 6;
}
```

<details>
<summary>Show solution</summary>

**Bug:** `x` is immutable by default (`cannot assign twice to immutable variable`).

**Fix:**
```rust
fn main() {
    let mut x = 5;
    x = 6;
}
```

</details>

### Q1.5 `[Code Fill-in]` — Short Descriptive Title
Fill in `/* (1) */` and `/* (2) */` so the function compiles:

```rust
fn first_word</* (1) */>(s: &/* (2) */ str) -> &'a str {
    s.split_whitespace().next().unwrap_or("")
}
```

<details>
<summary>Show solution</summary>

- `/* (1) */`: `'a`
- `/* (2) */`: `'a`

**Explanation:** Why these tokens are required.

</details>

### Q1.6 `[Free Text]` — Short Descriptive Title
Explain in 1–2 sentences the difference between X and Y.

<details>
<summary>Show solution</summary>

**Model Answer:** Concise 1–2 sentence answer.

**Grading Rubric (key points):**
- Mentions key aspect 1.
- Mentions key aspect 2.

</details>
