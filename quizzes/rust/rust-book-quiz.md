# Das große Rust-Buch-Quiz (Kapitel 1–21)

Interaktives Intensiv-Quiz zu **The Rust Programming Language** (aktuelle 21-Kapitel-Ausgabe, passend zu deiner lokalen Rust-Toolchain & Rustlings).
Umfasst **168 Fragen** (8 Fragen pro Kapitel) über fünf Fragetypen:

- `[Single Choice]` — Genau **eine** Antwort (`A`–`D`) ist richtig.
- `[Multiple Choice]` — **Mehrere** Antworten (`A`–`D`) können richtig sein.
- `[Kompiliert das?]` — Borrow-Checker- & Output-Rätsel: Kompiliert das Snippet, und was passiert?
- `[Bug-Suche / Code-Fix]` — Finde den Fehler im Rust-Snippet und gib die Korrektur an.
- `[Code-Lückentext]` — Ergänze die fehlenden Typen, Lifetimes, Traits oder Operatoren (`/* (1) */`, `/* (2) */`, …).
- `[Freitext]` — Erkläre ein Konzept kurz in 1–2 eigenen Sätzen.

---

## So gehst du das Quiz mit dem Agenten durch

Schreib dem Agenten im Chat zum Beispiel:
- *„Frag mich Kapitel 1 aus dem Rust-Quiz ab!“*
- *„Mach mit dem Rust-Quiz weiter, wo wir aufgehört haben.“*
- *„Frag mich nur die `[Kompiliert das?]`-Fragen aus Kapitel 4 (Ownership) ab.“*
- *„Wiederhole alle Fragen, die im Fortschritts-Tracker unter Wiederholen stehen.“*

### Spielregeln für den Agenten (Moderations-Anleitung)
1. **Immer einzeln fragen:** Stelle immer nur **eine Frage auf einmal** und verrate niemals vorab die Lösung aus dem `<details>`-Block.
2. **Passendes Antwortformat nutzen:**
   - Nutze bei `[Single Choice]`, `[Multiple Choice]` sowie Auswahl-Fragen vom Typ `[Kompiliert das?]` bevorzugt das interaktive Auswahl-Tool (`ask_question`), damit direkt geklickt/ausgewählt werden kann (zeige Code-Snippets aus der Frage vorher im Chat-Text an).
   - Stelle `[Bug-Suche / Code-Fix]`, `[Code-Lückentext]` und `[Freitext]` direkt im Chat und warte auf die Antwort.
3. **Auswerten & erklären:** Prüfe die Antwort anhand des `<details>`-Blocks, gib kurzes, konstruktives Feedback (inkl. Erklärung *warum* der Compiler so reagiert) und gehe dann zur nächsten Frage über.
4. **Fortschritt speichern:** Aktualisiere nach jedem abgeschlossenen Kapitel (oder auf Wunsch zwischendurch) die Tabelle im **Fortschritts-Tracker** unten (Status, Score und falsch beantwortete Fragen-IDs unter *Wiederholen*).

---

## Fortschritts-Tracker

Status-Legende: `[ ] Offen` · `[~] Läuft` · `[x] Abgeschlossen`

| Kap. | Thema im Rust-Buch | Passende Rustlings | Status | Score | Wiederholen (Fragen-IDs / Notizen) |
| :--- | :--- | :--- | :--- | :---: | :--- |
| **1** | [Erste Schritte](#kapitel-1-erste-schritte-getting-started) | `00_intro` | `[ ] Offen` | `0 / 8` | – |
| **2** | [Ein Zahlenratespiel programmieren](#kapitel-2-ein-zahlenratespiel-programmieren-programming-a-guessing-game) | – | `[ ] Offen` | `0 / 8` | – |
| **3** | [Allgemeine Programmierkonzepte](#kapitel-3-allgemeine-programmierkonzepte-common-programming-concepts) | `01_variables`, `02_functions`, `03_if`, `04_primitive_types` | `[ ] Offen` | `0 / 8` | – |
| **4** | [Ownership verstehen](#kapitel-4-ownership-verstehen-understanding-ownership) | `06_move_semantics`, `04_primitive_types` | `[ ] Offen` | `0 / 8` | – |
| **5** | [Structs zur Strukturierung zusammengehöriger Daten](#kapitel-5-structs-zur-strukturierung-zusammengehöriger-daten-using-structs-to-structure-related-data) | `07_structs` | `[ ] Offen` | `0 / 8` | – |
| **6** | [Enums und Pattern Matching](#kapitel-6-enums-und-pattern-matching-enums-and-pattern-matching) | `08_enums`, `12_options` | `[ ] Offen` | `0 / 8` | – |
| **7** | [Packages, Crates und Module](#kapitel-7-packages-crates-und-module-packages-crates-and-modules) | `10_modules` | `[ ] Offen` | `0 / 8` | – |
| **8** | [Häufig verwendete Kollektionen](#kapitel-8-häufig-verwendete-kollektionen-common-collections) | `05_vecs`, `09_strings`, `11_hashmaps` | `[ ] Offen` | `0 / 8` | – |
| **9** | [Fehlerbehandlung](#kapitel-9-fehlerbehandlung-error-handling) | `13_error_handling` | `[ ] Offen` | `0 / 8` | – |
| **10** | [Generische Typen, Traits und Lifetimes](#kapitel-10-generische-typen-traits-und-lifetimes-generic-types-traits-and-lifetimes) | `14_generics`, `15_traits`, `16_lifetimes` | `[ ] Offen` | `0 / 8` | – |
| **11** | [Automatisierte Tests schreiben](#kapitel-11-automatisierte-tests-schreiben-writing-automated-tests) | `17_tests` | `[ ] Offen` | `0 / 8` | – |
| **12** | [Ein I/O-Projekt: Kommandozeilenprogramm (`minigrep`)](#kapitel-12-ein-io-projekt-kommandozeilenprogramm-an-io-project-building-a-command-line-program) | – | `[ ] Offen` | `0 / 8` | – |
| **13** | [Funktionale Sprachfeatures: Iteratoren und Closures](#kapitel-13-funktionale-sprachfeatures-iteratoren-und-closures-functional-language-features-iterators-and-closures) | `18_iterators` | `[ ] Offen` | `0 / 8` | – |
| **14** | [Mehr über Cargo und Crates.io](#kapitel-14-mehr-über-cargo-und-cratesio-more-about-cargo-and-cratesio) | – | `[ ] Offen` | `0 / 8` | – |
| **15** | [Smart Pointers](#kapitel-15-smart-pointers-smart-pointers) | `19_smart_pointers` | `[ ] Offen` | `0 / 8` | – |
| **16** | [Furchtlose Nebenläufigkeit](#kapitel-16-furchtlose-nebenläufigkeit-fearless-concurrency) | `20_threads` | `[ ] Offen` | `0 / 8` | – |
| **17** | [Grundlagen der asynchronen Programmierung](#kapitel-17-grundlagen-der-asynchronen-programmierung-fundamentals-of-asynchronous-programming) | – | `[ ] Offen` | `0 / 8` | – |
| **18** | [Objektorientierte Programmierfeatures](#kapitel-18-objektorientierte-programmierfeatures-object-oriented-programming-features) | – | `[ ] Offen` | `0 / 8` | – |
| **19** | [Patterns und Matching](#kapitel-19-patterns-und-matching-patterns-and-matching) | `08_enums` | `[ ] Offen` | `0 / 8` | – |
| **20** | [Fortgeschrittene Features](#kapitel-20-fortgeschrittene-features-advanced-features) | `21_macros` | `[ ] Offen` | `0 / 8` | – |
| **21** | [Abschlussprojekt: Multithreaded-Webserver](#kapitel-21-abschlussprojekt-multithreaded-webserver-final-project-building-a-multithreaded-web-server) | – | `[ ] Offen` | `0 / 8` | – |
| **Gesamt** | **Kapitel 1–21** | | | **`0 / 168`** | |

---

## Kapitel 1: Erste Schritte (*Getting Started*)
> **Buch-Abschnitte:** §1.1 – §1.3 | **Passende Rustlings:** `00_intro`

### F1.1 `[Single Choice]` — Lokale Offline-Dokumentation mit `rustup`
Welcher Befehl öffnet die lokal mit der Rust-Toolchain installierte Dokumentation (einschließlich *The Rust Programming Language*) direkt im Webbrowser, ganz ohne Internetverbindung?

- **A)** `cargo --help --offline`
- **B)** `rustup doc`
- **C)** `rustc --open-book`
- **D)** `rustup manual`

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **B**

**Erklärung:** Bei der Installation von Rust über `rustup` wird eine vollständige lokale Kopie der Dokumentation mitinstalliert, die sich jederzeit per `rustup doc` (bzw. `rustup doc --book` direkt für das Buch) offline im Browser öffnen lässt (§1.1).

</details>

### F1.2 `[Single Choice]` — `cargo check` vs. `cargo build`
Warum führen Rust-Entwickler während der aktiven Programmierung sehr häufig `cargo check` anstelle von `cargo build` aus?

- **A)** `cargo check` formatiert den Quellcode automatisch nach den offiziellen Rust-Stilregeln.
- **B)** `cargo check` lädt automatisch neuere Paketversionen aus dem Internet herunter als `cargo build`.
- **C)** `cargo check` kompiliert das Projekt direkt mit maximalen Release-Optimierungen nach `target/release/`.
- **D)** `cargo check` prüft vollständig, ob der Code kompiliert, überspringt aber den zeitaufwendigen letzten Schritt zur Erzeugung einer ausführbaren Binärdatei und ist dadurch deutlich schneller.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **D**

**Erklärung:** `cargo check` stellt sicher, dass der Quellcode valide ist und fehlerfrei kompilieren würde, verzichtet jedoch auf die Codegenerierung der ausführbaren Datei. Dadurch erhält man beim Bearbeiten von Code viel schnelleres Compiler-Feedback als mit `cargo build` (§1.3).

</details>

### F1.3 `[Multiple Choice]` — Anatomie von „Hello, World!" und `rustc`
Welche Aussagen zu einem mit `rustc main.rs` übersetzten „Hello, World!"-Programm treffen zu? *(Mehrere Antworten sind richtig)*

- **A)** Das Ausrufezeichen `!` in `println!("Hello, world!");` kennzeichnet den Aufruf eines Rust-Makros statt einer gewöhnlichen Funktion.
- **B)** Die Funktion `fn main()` ist besonders: Sie ist in jedem ausführbaren Rust-Programm der erste Code, der beim Programmstart ausgeführt wird.
- **C)** Um die erzeugte Binärdatei auf einem anderen Rechner (gleiches Betriebssystem und gleiche Architektur) auszuführen, muss dort zwingend `rustup` oder `rustc` installiert sein.
- **D)** Rust ist eine *ahead-of-time compiled* Sprache: Man kann ein Programm kompilieren und die fertige Binärdatei weitergeben, ohne dass auf dem Zielsystem Rust installiert sein muss.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antworten:** **A, B, D**

**Erklärung:** `fn main()` bildet den Einstiegspunkt jedes ausführbaren Rust-Programms, und das `!` unterscheidet Makroaufrufe wie `println!` von normalen Funktionsaufrufen `println`. Da Rust *ahead-of-time* in nativen Maschinencode kompiliert, benötigt die resultierende ausführbare Datei im Gegensatz zu Skriptsprachen wie Python oder Ruby keine installierte Rust-Laufzeitumgebung auf dem Zielrechner (§1.2).

</details>

### F1.4 `[Multiple Choice]` — Release-Builds mit `cargo build --release`
Was unterscheidet `cargo build --release` von einem normalen `cargo build`? *(Mehrere Antworten sind richtig)*

- **A)** Der Compiler aktiviert Optimierungen, sodass das erzeugte Programm schneller läuft, die Kompilierung selbst dafür aber länger dauert.
- **B)** Die Datei `Cargo.toml` wird durch `--release` automatisch editiert und die Versionsnummer um eins erhöht.
- **C)** Die erzeugte ausführbare Datei wird unter `target/release/` statt unter `target/debug/` abgelegt.
- **D)** Das `--release`-Profil eignet sich für die finale Auslieferung sowie für aussagekräftige Laufzeit-Benchmarks des Programms.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antworten:** **A, C, D**

**Erklärung:** Standardmäßig baut `cargo build` im unoptimierten Debug-Profil nach `target/debug/`, damit der Entwicklungszyklus schnell bleibt. Mit `--release` kompiliert Cargo mit Optimierungen nach `target/release/` (ohne `Cargo.toml` zu verändern), was für Produktiv-Builds und Performance-Messungen genutzt werden sollte (§1.3).

</details>

### F1.5 `[Kompiliert das?]` — Vergessenes `!` beim Ausgeben auf der Konsole
Was passiert, wenn du versuchst, die folgende Datei mit `rustc` zu kompilieren?

```rust
fn main() {
    println("Hallo aus Kapitel {}!", 1);
}
```

- **A)** Der Code kompiliert und gibt `Hallo aus Kapitel 1!` aus.
- **B)** Der Code kompiliert und gibt wörtlich `Hallo aus Kapitel {}!` aus.
- **C)** Der Code kompiliert nicht, weil ohne das `!` nach einer normalen Funktion `println` gesucht wird, `println!` in Rust aber ein Makro ist.
- **D)** Der Code kompiliert nicht, weil `main` in Rust zwingend `-> i32` als Rückgabetyp angeben muss.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **C**

**Erklärung:** `rustc` bricht mit `error[E0423]: cannot find function println in this scope` (inkl. dem Hinweis `use ! to invoke the macro: println!`) ab. In Rust ruft `name(...)` immer eine Funktion auf, während `name!(...)` ein Makro expandiert (§1.2).

</details>

### F1.6 `[Bug-Suche / Code-Fix]` — Fehlerhaftes Erstprogramm
Ein Einsteiger möchte sein erstes eigenständiges Rust-Programm ohne Cargo mit `rustc hallo.rs` kompilieren, erhält aber Fehlermeldungen:

```rust
fn start() {
    println!("Willkommen bei Rust!")
    println!("Kapitel 1 geschafft!");
}
```

Benenne die **zwei Fehler**, die das Kompilieren verhindern, und gib den korrigierten Code an.

<details>
<summary>Lösung anzeigen</summary>

**Fehler:**
1. **Falscher Name der Einstiegsfunktion:** Jedes ausführbare Rust-Programm benötigt zwingend eine Funktion `fn main()` als Einstiegspunkt (`error[E0601]: main function not found`), nicht `fn start()` (§1.2).
2. **Fehlendes Semikolon:** Am Ende des ersten `println!(...)`-Statements fehlt das abschließende `;`, das die meisten Zeilen in Rust beendet (§1.2).

**Korrigierter Code:**

```rust
fn main() {
    println!("Willkommen bei Rust!");
    println!("Kapitel 1 geschafft!");
}
```

</details>

### F1.7 `[Code-Lückentext]` — Aufbau einer minimalen `Cargo.toml`
Wenn du mit `cargo new hallo_cargo` ein neues Projekt erstellst, legt Cargo eine Konfigurationsdatei `Cargo.toml` im TOML-Format an. Fülle die drei Lücken `/* (1) */`, `/* (2) */` und `/* (3) */` mit den exakten Abschnitts- bzw. Schlüsselnamen aus:

```toml
[/* (1) */]
name = "hallo_cargo"
version = "0.1.0"
/* (2) */ = "2024"

[/* (3) */]
```

<details>
<summary>Lösung anzeigen</summary>

**Lösung:**
- `/* (1) */` = `package`
- `/* (2) */` = `edition`
- `/* (3) */` = `dependencies`

**Vollständige `Cargo.toml`:**

```toml
[package]
name = "hallo_cargo"
version = "0.1.0"
edition = "2024"

[dependencies]
```

**Erklärung:** Unter `[package]` stehen die Paket-Metadaten wie `name`, `version` und die verwendete Rust-`edition` (aktuell `"2024"`). Unter `[dependencies]` werden externe Crates eingetragen, von denen das Projekt abhängt (§1.3).

</details>

### F1.8 `[Freitext]` — Warum Cargo statt reinem `rustc`?
Nenne in 1–2 eigenen Sätzen mindestens zwei konkrete Vorteile, die das Build-System und der Paketmanager **Cargo** gegenüber dem direkten Aufruf von `rustc` bietet, sobald ein Projekt über eine einzelne Datei hinauswächst.

<details>
<summary>Lösung anzeigen</summary>

**Musterantwort:**
Cargo übernimmt automatisch das Herunterladen, Verwalten und Mitkompilieren externer Bibliotheken (*Crates*/Dependencies) und sorgt für eine standardisierte Projektstruktur (`Cargo.toml`, `src/`, `target/`). Außerdem funktionieren Befehle wie `cargo check`, `cargo build` und `cargo run` auf allen Betriebssystemen exakt identisch, ohne dass man komplexe Compiler-Flags manuell an `rustc` übergeben muss (§1.3).

**Stichpunkte für die Bewertung:**
- Automatische Verwaltung und Kompilierung externer Abhängigkeiten (*Dependencies* / Crates).
- Einheitliche, plattformübergreifende Befehle (`cargo build`, `cargo run`, `cargo check`).
- Standardisierte Verzeichnis- und Projektkonventionen (`src/`, `target/`, `Cargo.toml`), die den Einstieg in fremde Rust-Projekte erleichtern.

</details>

---

## Kapitel 2: Ein Zahlenratespiel programmieren (*Programming a Guessing Game*)
> **Buch-Abschnitte:** §2.0 | **Passende Rustlings:** `–`

### F2.1 `[Single Choice]` — Wie `read_line(&mut guess)` mit vorhandenen Strings umgeht
Angenommen, `let mut guess = String::from("Eingabe: ");` wurde **einmalig vor** einer Schleife angelegt, und innerhalb der Schleife ruft das Programm `io::stdin().read_line(&mut guess)` auf. Der Benutzer tippt `42` ein und drückt <kbd>Enter</kbd> (unter Linux/macOS). Welchen Inhalt hat `guess` unmittelbar danach?

- **A)** `"42"`
- **B)** `"42\n"`
- **C)** `"Eingabe: 42\n"`
- **D)** `read_line` gibt `Err` zurück, weil der übergebene `String` leer sein muss.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **C**

**Erklärung:** `read_line` überschreibt den übergebenen `String` **nicht**, sondern hängt die gelesene Zeile einschließlich des Zeilenumbruchs (`\n` bzw. `\r\n` unter Windows) hinten an (§2.0). Genau deshalb wird `let mut guess = String::new();` im Zahlenratespiel *innerhalb* der `loop` bei jedem Durchlauf frisch erzeugt und vor `.parse()` noch `.trim()` aufgerufen.

</details>

### F2.2 `[Single Choice]` — SemVer, `Cargo.lock` und `cargo update`
In deiner `Cargo.toml` steht `rand = "0.10.1"`, und beim ersten Build wurde Version `0.10.1` in `Cargo.lock` festgeschrieben. Kurz darauf erscheinen auf crates.io die neuen Versionen `0.10.2` und `0.11.0`. Was passiert, wenn du nun `cargo update` ausführst?

- **A)** Cargo aktualisiert `rand` in `Cargo.lock` auf `0.10.2`, ignoriert aber `0.11.0`, weil `"0.10.1"` als Kurzform für `^0.10.1` (SemVer-kompatibel `>= 0.10.1` und `< 0.11.0`) gilt.
- **B)** Cargo aktualisiert `rand` in `Cargo.lock` direkt auf `0.11.0`, weil `cargo update` immer die neueste veröffentlichte Version wählt.
- **C)** Cargo ändert automatisch den Eintrag in `Cargo.toml` auf `rand = "0.10.2"`.
- **D)** Cargo verändert `Cargo.lock` überhaupt nicht, solange `Cargo.lock` nicht manuell gelöscht wird.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **A**

**Erklärung:** In `Cargo.toml` steht `"0.10.1"` nach Semantic Versioning für `^0.10.1`, also jede API-kompatible Patch-Version ab `0.10.1` unterhalb von `0.11.0`. `cargo update` ignoriert die bisherige `Cargo.lock` und schreibt die neueste passende Version (`0.10.2`) in `Cargo.lock`; für einen Sprung auf `0.11.0` müsste man `Cargo.toml` selbst anpassen (§2.0).

</details>

### F2.3 `[Multiple Choice]` — Fehlerbehandlung mit `Result` und `.expect()`
Welche Aussagen über den Rückgabewert von `io::stdin().read_line(&mut guess)` und `.expect("...")` treffen zu? *(Mehrere Antworten sind richtig)*

- **A)** `read_line` gibt ein `Result`-Enum zurück, das entweder die Variante `Ok` (Erfolg) oder `Err` (Fehlerinformationen) annimmt.
- **B)** Lässt man `.expect(...)` (und jede andere Behandlung des `Result`) weg, kompiliert das Programm zwar, aber der Compiler warnt vor einem ungenutzten `Result`-Wert.
- **C)** Ist der `Result`-Wert `Ok`, entpackt `.expect(...)` den darin enthaltenen Erfolgswert (bei `read_line` die Anzahl gelesener Bytes) und gibt ihn zurück.
- **D)** Ist der `Result`-Wert `Err`, fängt `.expect(...)` den Fehler lautlos ab und setzt das Programm mit einem leeren String fort.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antworten:** **A, B, C**

**Erklärung:** `Result` kodiert mögliche Fehler über die Varianten `Ok` und `Err`. Ruft man `.expect("Nachricht")` auf einem `Err` auf, stürzt das Programm kontrolliert ab (*Panic*) und gibt die übergebene Fehlermeldung aus – es ignoriert den Fehler also keineswegs lautlos. Lässt man `.expect` ganz weg, mahnt Rust per Compiler-Warnung an, mögliche Fehler nicht unbehandelt zu lassen (§2.0).

</details>

### F2.4 `[Multiple Choice]` — Zufallszahlen, Ranges und Typinferenz im Ratespiel
Welche Aussagen zu `let secret_number = rand::rng().random_range(1..=100);` und dem anschließenden Vergleich `guess.cmp(&secret_number)` treffen zu? *(Mehrere Antworten sind richtig)*

- **A)** Der Bereichsausdruck `1..=100` ist an beiden Grenzen inklusiv, kann also sowohl `1` als auch `100` liefern.
- **B)** Damit `.random_range(...)` verfügbar ist, muss das zugehörige Trait aus dem `rand`-Crate (z. B. via `use rand::prelude::*;`) in den Scope gebracht werden.
- **C)** Die Methode `.cmp(&secret_number)` gibt direkt `true` oder `false` vom Typ `bool` zurück.
- **D)** Weil `guess` später per `let guess: u32 = ...` annotiert und mit `secret_number` verglichen wird, leitet Rusts Typinferenz automatisch ab, dass auch `secret_number` den Typ `u32` (statt des Standard-Integertyps `i32`) haben soll.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antworten:** **A, B, D**

**Erklärung:** `start..=end` beschreibt eine inklusive Range von `1` bis `100`, und Trait-Methoden wie `random_range` (aus `RngExt` in `rand::prelude`) müssen per `use` eingebunden sein. `.cmp(...)` liefert keinen `bool`, sondern eine Variante des Enums `std::cmp::Ordering` (`Less`, `Greater` oder `Equal`), und verknüpft dabei in der Typinferenz den Typ von `secret_number` mit `guess: u32` (§2.0).

</details>

### F2.5 `[Kompiliert das?]` — Shadowing, `trim().parse()` und `Ordering`
Was passiert beim Kompilieren und Ausführen des folgenden Programms?

```rust
use std::cmp::Ordering;

fn main() {
    let secret_number = 42;
    let guess = String::from("  42\n");
    let guess: u32 = guess.trim().parse().expect("Keine Zahl!");

    match guess.cmp(&secret_number) {
        Ordering::Less => println!("Zu klein!"),
        Ordering::Greater => println!("Zu groß!"),
        Ordering::Equal => println!("Gewonnen!"),
    }
}
```

- **A)** Kompiliert, bricht aber zur Laufzeit mit `"Keine Zahl!"` ab, weil Leerzeichen und `\n` im String stehen.
- **B)** Kompiliert und gibt `Gewonnen!` aus.
- **C)** Kompiliert nicht, weil `guess` ohne `mut` angelegt wurde und derselbe Name nicht erneut mit `let guess: u32` vergeben werden darf.
- **D)** Kompiliert nicht, weil `secret_number` fest als `i32` angelegt wird und nicht mit `u32` verglichen werden kann.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **B**

**Erklärung:** Durch *Shadowing* (`let guess: u32 = ...`) darf der Name `guess` für einen neuen Wert eines anderen Typs wiederverwendet werden, auch ohne `mut`. `.trim()` entfernt führende Leerzeichen sowie `\n`, `.parse()` wandelt `"42"` in `42u32` um, und dank Typinferenz wird auch `secret_number` als `u32` abgeleitet – das `match` trifft `Ordering::Equal` und gibt `Gewonnen!` aus (§2.0).

</details>

### F2.6 `[Bug-Suche / Code-Fix]` — Drei typische Stolpersteine beim Einlesen und Parsen
Der folgende Code soll eine Zahl von der Standardeingabe einlesen und als `u32` ausgeben, enthält aber **zwei Compilerfehler** und **einen Laufzeit-Bug** beim normalen Bestätigen mit <kbd>Enter</kbd>:

```rust
use std::io;

fn main() {
    let guess = String::new();
    io::stdin()
        .read_line(&guess)
        .expect("Fehler beim Lesen");

    let nummer = guess.parse().expect("Keine gültige Zahl!");
    println!("Zahl: {nummer}");
}
```

Benenne alle **drei Probleme** und gib den korrigierten Code an.

<details>
<summary>Lösung anzeigen</summary>

**Fehler:**
1. **Fehlende Veränderbarkeit (`mut` und `&mut`):** Variablen und Referenzen sind standardmäßig unveränderbar. Da `read_line` in den String schreibt, muss `let mut guess = String::new();` deklariert und `&mut guess` übergeben werden (§2.0).
2. **Fehlende Typannotation für `.parse()`:** Da `.parse()` in viele verschiedene Zahlentypen konvertieren kann, weiß der Compiler ohne Typangabe (wie `let nummer: u32 = ...`) nicht, welchen Zieltyp er erzeugen soll (§2.0).
3. **Fehlendes `.trim()` vor `.parse()`:** Beim Drücken von <kbd>Enter</kbd> landet `\n` (bzw. `\r\n`) am Ende von `guess`. Ohne `.trim()` schlägt `.parse()` zur Laufzeit selbst bei gültigen Ziffern mit einem `ParseIntError` fehl (§2.0).

**Korrigierter Code:**

```rust
use std::io;

fn main() {
    let mut guess = String::new();
    io::stdin()
        .read_line(&mut guess)
        .expect("Fehler beim Lesen");

    let nummer: u32 = guess.trim().parse().expect("Keine gültige Zahl!");
    println!("Zahl: {nummer}");
}
```

</details>

### F2.7 `[Code-Lückentext]` — Ungültige Eingaben in der `loop` abfangen
Im fertigen Zahlenratespiel soll das Programm bei einer ungültigen Eingabe (wie `"ungueltig"`) nicht mit `.expect()` abstürzen, sondern direkt in den nächsten Schleifendurchlauf springen – und die Schleife erst bei einem Treffer verlassen. Fülle die vier Lücken `/* (1) */` bis `/* (4) */` aus:

```rust
use std::cmp::Ordering;

fn pruefe_eingabe(eingabe: &str, geheimzahl: u32) {
    let eingabe_quellen = [eingabe, "42"];
    let mut idx = 0;

    loop {
        let roh = eingabe_quellen[idx];
        idx += 1;

        let tipp: u32 = match roh.trim().parse() {
            /* (1) */(num) => num,
            /* (2) */(_) => /* (3) */,
        };

        match tipp.cmp(&geheimzahl) {
            Ordering::Less => println!("Zu klein!"),
            Ordering::Greater => println!("Zu groß!"),
            Ordering::Equal => {
                println!("Gewonnen!");
                /* (4) */;
            }
        }
    }
}
```

<details>
<summary>Lösung anzeigen</summary>

**Lösung:**
- `/* (1) */` = `Ok`
- `/* (2) */` = `Err`
- `/* (3) */` = `continue`
- `/* (4) */` = `break`

**Erklärung:** Statt `.expect()` wertet ein `match` das `Result` von `.parse()` aus: Bei `Ok(num)` wird die geparste Zahl zurückgegeben, bei `Err(_)` fängt der Platzhalter `_` jeden beliebigen Parse-Fehler ab und `continue` springt sofort zur nächsten Iteration der `loop`. Bei `Ordering::Equal` beendet `break` die Endlosschleife (§2.0).

</details>

### F2.8 `[Freitext]` — Sinn und Zweck von `Cargo.lock`
Erkläre in 1–2 eigenen Sätzen, welche Aufgabe die Datei `Cargo.lock` im Zusammenspiel mit `Cargo.toml` erfüllt und warum sie für reproduzierbare Builds wichtig ist.

<details>
<summary>Lösung anzeigen</summary>

**Musterantwort:**
Während `Cargo.toml` oft nur kompatible Versionsbereiche (z. B. `"0.10.1"` im Sinne von `^0.10.1`) vorgibt, speichert Cargo beim ersten Build die exakt aufgelösten Versionsnummern aller direkten und indirekten Abhängigkeiten in `Cargo.lock`. Bei allen künftigen Builds – auch auf anderen Rechnern – verwendet Cargo genau diese festgeschriebenen Versionen aus `Cargo.lock`, sodass spätere Paket-Updates keine unerwarteten Verhaltensänderungen oder Regressionen verursachen (§2.0).

**Stichpunkte für die Bewertung:**
- `Cargo.lock` hält die **exakten Versionen** sämtlicher Abhängigkeiten fest, die beim ersten Build ermittelt wurden.
- Folgende Builds orientieren sich an `Cargo.lock` statt neu aufzulösen → garantiert **reproduzierbare Builds**.
- Versionssprünge passieren erst, wenn man sie explizit anstößt (z. B. mit `cargo update` oder durch Ändern der `Cargo.toml`).

</details>

---

## Kapitel 3: Allgemeine Programmierkonzepte (*Common Programming Concepts*)
> **Buch-Abschnitte:** §3.1 – §3.5 | **Passende Rustlings:** `01_variables`, `02_functions`, `03_if`, `04_primitive_types`

### F3.1 `[Single Choice]` — Integer-Overflow in Debug- vs. Release-Builds
Eine Variable vom Typ `u8` enthält zur Laufzeit den Maximalwert `255`, und das Programm addiert `1` hinzu (mit gewöhnlichem `+`, ohne Methoden wie `wrapping_add`). Wie verhält sich Rust standardmäßig?

- **A)** Sowohl im Debug- als auch im Release-Build bricht das Programm garantiert mit einem `panic!` ab.
- **B)** Im Debug-Build prüft Rust auf Integer-Überlauf und löst zur Laufzeit ein `panic!` aus; im Release-Build (`--release`) findet stattdessen ohne Panic ein Zweierkomplement-Wrapping auf `0` statt.
- **C)** Rust weitet den Typ zur Laufzeit automatisch auf `u16` mit dem Wert `256` aus.
- **D)** Sowohl im Debug- als auch im Release-Build bleibt der Wert bei `255` stehen (*Saturating Arithmetic*).

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **B**

**Erklärung:** Im Debug-Modus baut der Compiler Laufzeitprüfungen für Integer-Overflows ein, die bei Überlauf panicken. Bei `--release` werden diese Checks aus Performancegründen weggelassen und es greift Zweierkomplement-Wrapping (`255u8 + 1` wird `0`, `257` würde `1` usw.). Wer dieses Verhalten explizit kontrollieren möchte, nutzt Methoden der Standardbibliothek wie `wrapping_*`, `checked_*`, `overflowing_*` oder `saturating_*` (§3.2).

</details>

### F3.2 `[Single Choice]` — Arrays fester Größe und Out-of-Bounds-Zugriff
Was geschieht, wenn ein Array mit `let a = [3; 5];` initialisiert wird und das Programm mit einem zur Laufzeit berechneten Index `let idx = 5;` auf `a[idx]` zugreift?

- **A)** `a` enthält die beiden Elemente `[3, 5]` und `a[5]` liefert standardmäßig `0`.
- **B)** Das Programm liest uninitialisierten Speicher hinter dem Array aus (*Undefined Behavior* wie in C).
- **C)** Der Code kompiliert grundsätzlich nicht, weil Array-Indizes in Rust nur konstante Literale sein dürfen.
- **D)** `a` enthält fünfmal den Wert `3` (`[3, 3, 3, 3, 3]`, gültige Indizes `0..=4`); beim Zugriff `a[5]` prüft Rust zur Laufzeit die Array-Grenzen und beendet das Programm sofort sicher per `panic!`, ohne fremden Speicher zu lesen.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **D**

**Erklärung:** Die Syntax `[3; 5]` erzeugt ein Array mit 5 Elementen, die alle den Wert `3` haben. Greift man zur Laufzeit mit einem Index `>= 5` darauf zu, schützt Rust die Speichersicherheit durch einen Bounds-Check und löst kontrolliert ein `panic!` (`index out of bounds: the len is 5 but the index is 5`) aus, anstatt ungültigen Speicher auszulesen (§3.2).

</details>

### F3.3 `[Multiple Choice]` — Konstanten (`const`), `let mut` und Shadowing
Welche Aussagen über Variablen, Mutability, `const` und Shadowing in Rust sind korrekt? *(Mehrere Antworten sind richtig)*

- **A)** Bei einer `const`-Deklaration muss der Datentyp **immer** explizit angegeben werden, und `mut` ist bei Konstanten verboten.
- **B)** Beim Shadowing (`let spaces = "   "; let spaces = spaces.len();`) wird mit `let` effektiv eine neue Variable erstellt, die einen **anderen Datentyp** haben darf und danach standardmäßig wieder unveränderbar ist.
- **C)** Mit `let mut spaces = "   "; spaces = spaces.len();` kann man den Typ einer veränderbaren Variablen genauso wechseln wie beim Shadowing.
- **D)** Konstanten dürfen nur auf einen Konstantenausdruck gesetzt werden, nicht auf das Ergebnis eines Wertes, der erst zur Laufzeit ermittelt wird.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antworten:** **A, B, D**

**Erklärung:** Konstanten (`const`) sind immer unveränderbar, verlangen eine Typannotation und müssen zur Compilezeit auswertbar sein. Shadowing mit einem erneuten `let` erzeugt eine neue Bindung unter demselben Namen und erlaubt dadurch auch einen Typwechsel (`&str` → `usize`), während `let mut` zwar Wertänderungen, aber **keinen** Wechsel des Datentyps erlaubt (§3.1).

</details>

### F3.4 `[Kompiliert das?]` — Die Semikolon-Falle in Funktionen
Was passiert beim Kompilieren des folgenden Programms?

```rust
fn verdoppeln(x: i32) -> i32 {
    x * 2;
}

fn main() {
    println!("{}", verdoppeln(21));
}
```

- **A)** Kompiliert und gibt `42` aus.
- **B)** Kompiliert und gibt `0` aus.
- **C)** Kompiliert nicht (`mismatched types`), weil das Semikolon hinter `x * 2` den Ausdruck in ein Statement umwandelt, das implizit den leeren Tupel-/Unit-Typ `()` statt `i32` ergibt.
- **D)** Kompiliert nicht, weil in Rust jeder Rückgabewert zwingend mit dem Schlüsselwort `return` eingeleitet werden muss.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **C**

**Erklärung:** In Rust gibt eine Funktion automatisch den Wert des abschließenden Ausdrucks (*Expression*) ihres Funktionskörpers zurück – aber nur, wenn **kein** Semikolon dahintersteht! Setzt man ein `;` hinter `x * 2`, wird daraus ein *Statement*, das keinen Wert liefert (repräsentiert durch den Unit-Typ `()`), was der Signatur `-> i32` widerspricht (§3.3).

</details>

### F3.5 `[Kompiliert das?]` — Loop-Labels und Rückgabewerte aus `loop`
Was passiert beim Kompilieren und Ausführen dieses Programms mit verschachtelten Schleifen?

```rust
fn main() {
    let mut zaehler = 0;

    let ergebnis = 'aussen: loop {
        let mut innen = 10;
        loop {
            if innen == 9 {
                break;
            }
            if zaehler == 2 {
                break 'aussen zaehler * 10;
            }
            innen -= 1;
        }
        zaehler += 1;
    };

    println!("{ergebnis}");
}
```

- **A)** Kompiliert und gibt `20` aus.
- **B)** Kompiliert und gibt `0` aus, weil das unbenannte `break;` sofort beide Schleifen beendet.
- **C)** Kompiliert nicht, weil `break` nicht gleichzeitig ein Loop-Label und einen Rückgabewert annehmen kann.
- **D)** Kompiliert nicht, weil Loop-Labels mit zwei einfachen Anführungszeichen (`'aussen'`) umschlossen werden müssen.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **A**

**Erklärung:** Loop-Labels beginnen mit einem einzelnen Apostroph (`'aussen: loop`). Ein einfaches `break;` verlässt nur die innerste Schleife (bei `zaehler = 0` und `1`, jeweils nachdem `innen` auf `9` dekrementiert wurde). Sobald `zaehler == 2` erreicht ist, trifft im ersten inneren Schritt (`innen == 10`) die zweite `if`-Bedingung zu: `break 'aussen zaehler * 10;` beendet gezielt die äußere Schleife und gibt `20` als Ergebnis des `loop`-Ausdrucks an `ergebnis` zurück (§3.5).

</details>

### F3.6 `[Bug-Suche / Code-Fix]` — Fehlerhafte `if`-Expression in einer `let`-Anweisung
Der folgende Code soll je nach Punktestand einen Statustext setzen, enthält aber **zwei typische Fehler** im Umgang mit `if`-Ausdrücken in Rust:

```rust
fn main() {
    let punkte = 5;
    let status = if punkte {
        "Punkte vorhanden"
    } else {
        0
    };
    println!("Status: {status}");
}
```

Benenne die **beiden Compilerfehler** und gib den korrigierten Code an (sodass `status` im `else`-Fall den Text `"Keine Punkte"` erhält).

<details>
<summary>Lösung anzeigen</summary>

**Fehler:**
1. **Keine implizite Konvertierung nach `bool`:** Die Bedingung hinter `if` muss in Rust **immer** vom Typ `bool` sein (`expected bool, found integer`). Anders als etwa in C, Python oder JavaScript wandelt Rust Zahlen wie `5` nicht automatisch in `true` um – man muss explizit z. B. `if punkte != 0` schreiben (§3.5).
2. **Inkompatible Typen in den Zweigen:** Da `if` hier als Expression auf der rechten Seite von `let status = ...` steht, müssen der `if`-Block und der `else`-Block Werte **desselben Typs** ergeben (`&str` vs. Integer `0` führt zu `if and else have incompatible types`, §3.5).

**Korrigierter Code:**

```rust
fn main() {
    let punkte = 5;
    let status = if punkte != 0 {
        "Punkte vorhanden"
    } else {
        "Keine Punkte"
    };
    println!("Status: {status}");
}
```

</details>

### F3.7 `[Code-Lückentext]` — Tupel-Indexierung und Countdown mit `for`
Das folgende Programm soll das zweite Element aus dem Tupel `config` auslesen und von dort aus rückwärts bis einschließlich `1` zählen, sodass `3 2 1 Start!` ausgegeben wird. Fülle die drei Lücken `/* (1) */`, `/* (2) */` und `/* (3) */` aus:

```rust
fn main() {
    let config: (char, i32, f64) = ('R', 3, 2.5);
    let start = config./* (1) */;

    for zahl in (/* (2) */)./* (3) */() {
        print!("{zahl} ");
    }
    println!("Start!");
}
```

<details>
<summary>Lösung anzeigen</summary>

**Lösung:**
- `/* (1) */` = `1`
- `/* (2) */` = `1..=start` *(alternativ z. B. `1..start + 1` oder `1..4`)*
- `/* (3) */` = `rev`

**Vollständiger Code:**

```rust
fn main() {
    let config: (char, i32, f64) = ('R', 3, 2.5);
    let start = config.1;

    for zahl in (1..=start).rev() {
        print!("{zahl} ");
    }
    println!("Start!");
}
```

**Erklärung:** Auf Tupel-Elemente greift man mit einem Punkt und ihrem 0-basierten Index zu (`config.1` liefert `3`, §3.2). Mit einer Range wie `1..=start` (bzw. `1..4` wie im Countdown-Beispiel des Buchs) und `.rev()` kehrt man die Reihenfolge der `for`-Schleife auf `3`, `2`, `1` um (§3.5).

</details>

### F3.8 `[Freitext]` — Statements vs. Expressions in Rust
Erkläre in 1–2 eigenen Sätzen den Unterschied zwischen einem *Statement* (Anweisung) und einer *Expression* (Ausdruck) in Rust und gib für beides jeweils ein kurzes Beispiel.

<details>
<summary>Lösung anzeigen</summary>

**Musterantwort:**
*Statements* sind Anweisungen, die eine Aktion ausführen, aber **keinen Wert zurückgeben** – zum Beispiel eine Variablendeklaration wie `let y = 6;` (weshalb `let x = (let y = 6);` in Rust ungültig ist). *Expressions* hingegen werden zu einem **Ergebniswert ausgewertet**, etwa Rechenoperationen (`5 + 6`), Funktionsaufrufe oder Codeblöcke wie `{ let x = 3; x + 1 }` ohne abschließendes Semikolon (§3.3).

**Stichpunkte für die Bewertung:**
- **Statement:** führt Aktion aus, liefert **keinen** Rückgabewert (z. B. `let`-Bindung, `fn`-Definition, Ausdruck *mit* abschließendem `;`).
- **Expression:** wird zu einem **Wert** ausgewertet (z. B. Literal, Mathematik, Funktions-/Makroaufruf, `if`/`loop`/`{ ... }`-Block *ohne* abschließendes `;`).
- Je mindestens ein stimmiges Beispiel genannt.

</details>

---

## Kapitel 4: Ownership verstehen (*Understanding Ownership*)
> **Buch-Abschnitte:** §4.1 – §4.3 | **Passende Rustlings:** `06_move_semantics`, `04_primitive_types`

### F4.1 `[Single Choice]` — Was bei `let s2 = s1;` mit einem `String` im Speicher passiert
Was geschieht in Rust, wenn `let s1 = String::from("rust"); let s2 = s1;` ausgeführt wird?

- **A)** Rust kopiert automatisch sowohl die Metadaten auf dem Stack als auch alle Zeichen auf dem Heap (*Deep Copy*), sodass `s1` und `s2` unabhängig nutzbar bleiben.
- **B)** Rust kopiert nur die Stack-Daten (Zeiger, Länge, Kapazität) nach `s2` und erklärt `s1` ab sofort für ungültig (*Move*), damit beim Verlassen des Scopes nicht beide Variablen versuchen, denselben Heap-Speicher freizugeben (*Double Free*).
- **C)** Rust erhöht zur Laufzeit einen versteckten Referenzzähler im `String`, sodass `s1` und `s2` denselben Heap-Puffer gemeinsam besitzen.
- **D)** `s1` ruft noch in derselben Zeile `drop` auf, löscht den Heap-Speicher und übergibt `s2` einen leeren `String`.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **B**

**Erklärung:** Ein `String` besteht auf dem Stack aus Zeiger, Länge und Kapazität, die auf den Puffer im Heap verweisen. Um ein teures automatisches Kopieren des Heaps ebenso wie einen *Double-Free*-Speicherfehler beim `drop` am Scope-Ende zu verhindern, verschiebt (*moved*) Rust die Ownership auf `s2` und invalidiert `s1`. Für eine echte Heap-Kopie müsste man explizit `s1.clone()` aufrufen (§4.1).

</details>

### F4.2 `[Single Choice]` — Welche Typen implementieren `Copy`?
Bei welchem der folgenden Datentypen löst `let b = a;` **keinen** Move aus, weil der Typ standardmäßig das `Copy`-Trait implementiert und `a` somit weiterhin gültig bleibt?

- **A)** `(i32, bool, char)`
- **B)** `(i32, String)`
- **C)** `String`
- **D)** `&mut i32`

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **A**

**Erklärung:** Reine Stack-Skalartypen wie Integer (`i32`), `bool`, `f64`, `char` sowie Tupel, die **ausschließlich** aus `Copy`-Typen bestehen, implementieren `Copy` (§4.1). Sobald ein Tupel einen Nicht-`Copy`-Typ wie `String` enthält, ist es nicht mehr `Copy`. Auch veränderbare Referenzen (`&mut T`) sind niemals `Copy`, weil es sonst zwei gleichzeitig aktive veränderbare Referenzen auf denselben Speicherort gäbe (§4.2).

</details>

### F4.3 `[Multiple Choice]` — Regeln für Referenzen, Borrowing und Slices
Welche Aussagen über Referenzen (`&T`, `&mut T`) und Slices (`&str`, `&[T]`) in Rust treffen zu? *(Mehrere Antworten sind richtig)*

- **A)** Für bestimmte Daten darf man zu einem Zeitpunkt entweder **genau eine** veränderbare Referenz (`&mut T`) oder **beliebig viele** unveränderbare Referenzen (`&T`) gleichzeitig aktiv nutzen – aber niemals beides zugleich.
- **B)** Eine Funktion kann problemlos eine lokal in ihr angelegte `String`-Variable als Referenz `&String` zurückgeben, weil Rust den Stack-Frame automatisch verlängert.
- **C)** String-Literale wie `"Hallo"` haben den Typ `&str`: Sie sind unveränderbare Slices, die direkt auf eine fest einkompilierte Stelle der Binärdatei verweisen.
- **D)** Ein Array-Slice vom Typ `&[i32]` speichert eine Referenz auf das erste Element des Teilbereichs sowie dessen Länge.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antworten:** **A, C, D**

**Erklärung:** Rusts Borrowing-Regeln verhindern Data Races schon zur Compilezeit (Aliasing XOR Mutability) und verbieten *Dangling References* strikt: Würde eine Funktion eine Referenz auf eine lokale Variable zurückgeben, wäre der Speicher nach Funktionsende freigegeben – der Compiler lehnt Aussage B deshalb ab (§4.2). String-Literale (`&str`) und Array-Slices (`&[i32]`) sind nicht-besitzende Sichten auf zusammenhängende Sequenzen (§4.3).

</details>

### F4.4 `[Kompiliert das?]` — Non-Lexical Lifetimes (NLL): Lebensdauer von Referenzen
Was passiert beim Kompilieren und Ausführen dieses Programms?

```rust
fn main() {
    let mut s = String::from("hallo");

    let r1 = &s;
    let r2 = &s;
    println!("{r1} und {r2}");

    let r3 = &mut s;
    r3.push_str(", welt");
    println!("{r3}");
}
```

- **A)** Kompiliert nicht, weil `r1`, `r2` und `r3` im selben `{ ... }`-Block stehen und `r1` sowie `r2` erst an der schließenden Klammer `}` von `main` enden.
- **B)** Kompiliert und gibt erst `hallo und hallo` und danach `hallo, welt` aus, weil der Gültigkeitsbereich einer Referenz dort endet, wo sie zum **letzten Mal verwendet** wird.
- **C)** Kompiliert nicht, weil man auf eine mit `mut` deklarierte Variable keine zwei unveränderbaren Referenzen gleichzeitig anlegen darf.
- **D)** Kompiliert, aber `println!("{r3}")` gibt nur `, welt` aus.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **B**

**Erklärung:** Der Gültigkeitsbereich (*Scope*) einer Referenz beginnt bei ihrer Einführung und reicht bis zu ihrer **letzten Nutzung** (*Non-Lexical Lifetimes*, §4.2). Da `r1` und `r2` nach dem ersten `println!` nicht mehr verwendet werden, überschneiden sich ihre Scopes nicht mit `let r3 = &mut s;` – der Borrow-Checker akzeptiert den Code problemlos.

</details>

### F4.5 `[Kompiliert das?]` — String-Slice vs. `.clear()` auf dem Quell-String
Was passiert beim Kompilieren dieses Programms aus dem Themenfeld von §4.3?

```rust
fn erstes_wort(s: &str) -> &str {
    let bytes = s.as_bytes();
    for (i, &item) in bytes.iter().enumerate() {
        if item == b' ' {
            return &s[0..i];
        }
    }
    &s[..]
}

fn main() {
    let mut text = String::from("hallo rust");
    let wort = erstes_wort(&text);
    text.clear();
    println!("Das erste Wort ist: {wort}");
}
```

- **A)** Kompiliert und gibt `Das erste Wort ist: hallo` aus.
- **B)** Kompiliert und gibt `Das erste Wort ist: ` (leer) aus.
- **C)** Kompiliert, führt aber zur Laufzeit beim `println!` zu einem Speicherzugriffsfehler.
- **D)** Kompiliert nicht (`cannot borrow text as mutable because it is also borrowed as immutable`), weil `wort` als Slice eine unveränderbare Referenz auf `text` hält, die bis zum `println!` genutzt wird, während `text.clear()` eine veränderbare Referenz benötigt.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **D**

**Erklärung:** Genau hier zeigt sich die Stärke von Slices in Rust (§4.3): `wort` ist als `&str`-Slice direkt an `text` gekoppelt (unveränderbarer Borrow). Weil `text.clear()` den String leeren möchte und dafür `&mut self` borgt, `wort` aber danach noch im `println!` gelesen wird, wären gleichzeitig ein `&`- und ein `&mut`-Borrow aktiv – der Compiler verhindert den Bug zur Compilezeit!

</details>

### F4.6 `[Bug-Suche / Code-Fix]` — Dangling Reference und ungewollter Move
Das folgende Programm soll einen Begrüßungstext erzeugen, die Byte-Länge eines Namens ermitteln und danach sowohl den Namen als auch die Länge ausgeben. Es enthält **zwei Ownership-/Borrowing-Fehler**:

```rust
fn erzeuge_gruss() -> &String {
    let gruss = String::from("Willkommen");
    &gruss
}

fn berechne_laenge(s: String) -> usize {
    s.len()
}

fn main() {
    let titel = erzeuge_gruss();
    let name = String::from("Ferris");
    let laenge = berechne_laenge(name);
    println!("{titel}, {name} (Länge: {laenge})!");
}
```

Erkläre die **beiden Fehler** und gib den idiomatisch korrigierten Code an.

<details>
<summary>Lösung anzeigen</summary>

**Fehler:**
1. **Dangling Reference in `erzeuge_gruss()`:** `gruss` wird innerhalb von `erzeuge_gruss` angelegt und am Funktionsende freigegeben (`drop`). Eine Referenz `&gruss` darauf zurückzugeben scheitert am Compiler (zunächst mit `E0106: missing lifetime specifier` und inhaltlich, weil eine hängende Referenz auf freigegebenen Speicher entstünde). Stattdessen muss der `String` direkt mit Ownership zurückgegeben werden (`-> String`, §4.2).
2. **Ungewollter Move in `berechne_laenge(name)`:** Weil `berechne_laenge` einen eigenen `String` statt einer Referenz entgegennimmt, wird `name` in die Funktion verschoben (Move) und ist im `println!` danach ungültig (`borrow of moved value: name`). Die Funktion sollte den Text stattdessen nur per Referenz (`&str` oder `&String`) ausleihen (§4.1–§4.3).

**Korrigierter Code:**

```rust
fn erzeuge_gruss() -> String {
    let gruss = String::from("Willkommen");
    gruss
}

fn berechne_laenge(s: &str) -> usize {
    s.len()
}

fn main() {
    let titel = erzeuge_gruss();
    let name = String::from("Ferris");
    let laenge = berechne_laenge(&name);
    println!("{titel}, {name} (Länge: {laenge})!");
}
```

</details>

### F4.7 `[Code-Lückentext]` — Array-Slices und String-Slices bilden
Fülle die drei Lücken `/* (1) */`, `/* (2) */` und `/* (3) */` so aus, dass `summe` einen `i32`-Slice entgegennimmt, `mittelteil` den Ausschnitt `&[20, 30, 40]` referenziert und `nachname` den String-Slice `"Lovelace"` aus `"Ada Lovelace"` ausschneidet:

```rust
fn summe(werte: /* (1) */) -> i32 {
    let mut total = 0;
    for &w in werte {
        total += w;
    }
    total
}

fn main() {
    let zahlen = [10, 20, 30, 40, 50];
    let mittelteil = &zahlen[/* (2) */];

    let person = String::from("Ada Lovelace");
    let nachname: &str = &person[/* (3) */];

    assert_eq!(mittelteil, &[20, 30, 40]);
    assert_eq!(summe(mittelteil), 90);
    assert_eq!(nachname, "Lovelace");
}
```

<details>
<summary>Lösung anzeigen</summary>

**Lösung:**
- `/* (1) */` = `&[i32]`
- `/* (2) */` = `1..4` *(alternativ `1..=3`)*
- `/* (3) */` = `4..` *(alternativ `4..12` oder `4..person.len()`)*

**Erklärung:** Ein Slice über ein `i32`-Array hat den Typ `&[i32]`. Bei `&zahlen[1..4]` startet der Slice bei Index `1` (`20`) und endet exklusiv vor Index `4` (umfasst also Indizes `1`, `2`, `3`). Bei `"Ada Lovelace"` beginnt `"Lovelace"` ab Byte-Index `4`; lässt man bei `4..` die obere Grenze weg, reicht der Slice automatisch bis zum Ende des Strings (§4.3).

</details>

### F4.8 `[Freitext]` — Warum `&str` als Funktionsparameter flexibler ist als `&String`
Erkläre in 1–2 eigenen Sätzen, warum man bei einer Funktion, die einen Text nur lesen möchte, als Parametertyp `&str` anstelle von `&String` wählen sollte.

<details>
<summary>Lösung anzeigen</summary>

**Musterantwort:**
Eine Funktion mit der Signatur `fn verarbeite(s: &str)` kann **sowohl** mit `&str`-Werten (wie String-Literalen `"hallo"` oder Teil-Slices `&text[0..5]`) **als auch** direkt mit `&String`-Referenzen (`&mein_string`, dank *Deref Coercion*) aufgerufen werden. Würde der Parameter `&String` verlangen, müsste man für einfache String-Literale oder Teil-Slices unnötig einen neuen `String` auf dem Heap anlegen, ohne irgendeinen Vorteil zu gewinnen (§4.3).

**Stichpunkte für die Bewertung:**
- `&str` akzeptiert String-Literale, Teil-Slices **und** Referenzen auf ganze `String`-Instanzen (`&String` wird flexibel als `&str` nutzbar).
- `&String` wäre unnötig einschränkend (akzeptiert keine reinen `&str`-Slices/Literale ohne Konvertierung/Allokation).

</details>

---

## Kapitel 5: Structs zur Strukturierung zusammengehöriger Daten (*Using Structs to Structure Related Data*)
> **Buch-Abschnitte:** §5.1 – §5.3 | **Passende Rustlings:** `07_structs`

### F5.1 `[Single Choice]` — Veränderbarkeit von Structs und Tuple Structs
Welche Aussage über Structs, Tuple Structs und Unit-Like Structs in Rust ist **korrekt**?

- **A)** In einer `struct`-Definition kann man gezielt einzelne Felder als `mut` markieren (z. B. `struct User { mut aktiv: bool, name: String }`).
- **B)** Zwei Tuple Structs `struct Color(i32, i32, i32);` und `struct Point(i32, i32, i32);` sind für Funktionen austauschbar, weil beide dieselben Feldtypen besitzen.
- **C)** Damit ein Feld einer Struct-Instanz verändert werden darf, muss die **gesamte Instanz** als `mut` deklariert sein; Rust erlaubt es nicht, nur einzelne Felder als veränderbar zu kennzeichnen.
- **D)** Unit-Like Structs wie `struct AlwaysEqual;` dürfen keine Methoden in einem `impl`-Block erhalten.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **C**

**Erklärung:** Veränderbarkeit ist in Rust eine Eigenschaft der Variablenbindung der **gesamten** Struct-Instanz (`let mut user1 = ...`), nicht einzelner Felder in der Typdefinition. Tuple Structs wie `Color` und `Point` bilden trotz identischer Feldtypen eigenständige, inkompatible Typen (§5.1), und auch Unit-Like Structs können problemlos `impl`-Blöcke und Traits erhalten.

</details>

### F5.2 `[Single Choice]` — `dbg!()` im Vergleich zu `println!()`
Worin unterscheidet sich das Debugging-Makro `dbg!()` wesentlich von `println!()`?

- **A)** `dbg!()` übernimmt Ownership des übergebenen Ausdrucks, schreibt Datei, Zeilennummer, Ausdruck und Debug-Wert auf `stderr` und **gibt Ownership des berechneten Wertes wieder zurück**.
- **B)** `dbg!()` nimmt immer automatisch eine Referenz auf sein Argument, schreibt auf `stdout` und gibt `()` zurück.
- **C)** `dbg!()` kann jeden eigenen Struct-Typ auch ohne `#[derive(Debug)]` ausgeben.
- **D)** `dbg!()` funktioniert nur auf primitiven Zahlentypen, niemals auf Referenzen wie `dbg!(&rect1)`.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **A**

**Erklärung:** Im Gegensatz zu `println!()`, das Referenzen entgegennimmt und auf den Standardausgabestrom `stdout` schreibt, gibt `dbg!()` Diagnoseinformationen auf dem Fehlerstrom `stderr` aus. Zudem übernimmt `dbg!(ausdruck)` Ownership des Wertes und gibt genau diesen Wert wieder zurück – deshalb kann man es mitten in Ausdrücken einsetzen (z. B. `width: dbg!(30 * scale)`) oder bei Nicht-`Copy`-Structs gezielt `dbg!(&rect1)` übergeben, wenn man Ownership behalten will (§5.2).

</details>

### F5.3 `[Multiple Choice]` — Methoden, Associated Functions und `impl`-Blöcke
Welche Aussagen zu `impl`-Blöcken eines Structs `Rectangle` treffen zu? *(Mehrere Antworten sind richtig)*

- **A)** `&self` als erster Methodenparameter ist Kurzschreibweise für `self: &Self`, wobei `Self` ein Alias für den Typ des `impl`-Blocks (`Rectangle`) ist.
- **B)** Dank *Automatic Referencing and Dereferencing* fügt Rust bei einem Methodenaufruf wie `rect.area()` automatisch `&`, `&mut` oder `*` passend zur Methodensignatur ein, weshalb kein `->`-Operator wie in C/C++ nötig ist.
- **C)** Assoziierte Funktionen ohne `self`-Parameter (etwa Konstruktoren wie `fn square(size: u32) -> Self`) werden über den Typnamen mit `::` aufgerufen, z. B. `Rectangle::square(10)`.
- **D)** Für ein Struct darf höchstens ein einziger `impl`-Block im gesamten Modul existieren.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antworten:** **A, B, C**

**Erklärung:** `&self` steht für `self: &Self`, Rust referenziert/dereferenziert den Empfänger bei Methodenaufrufen automatisch, und assoziierte Funktionen ohne `self` liegen im Namensraum des Typs (`Typ::funktion(...)`). Mehrere getrennte `impl`-Blöcke für denselben Typ sind in Rust vollkommen gültige Syntax (§5.3).

</details>

### F5.4 `[Kompiliert das?]` — Struct Update Syntax (`..user1`) und Ownership
Was passiert beim Kompilieren des folgenden Programms?

```rust
struct User {
    active: bool,
    username: String,
    email: String,
    sign_in_count: u64,
}

fn main() {
    let user1 = User {
        active: true,
        username: String::from("ferris"),
        email: String::from("ferris@example.com"),
        sign_in_count: 1,
    };

    let user2 = User {
        email: String::from("neu@example.com"),
        ..user1
    };

    println!("{} ({})", user1.username, user2.email);
}
```

- **A)** Kompiliert und gibt `ferris (neu@example.com)` aus, weil `..user1` alle übernommenen Felder automatisch klont.
- **B)** Kompiliert nicht (`borrow of moved value: user1.username`), weil `..user1` wie eine Zuweisung mit `=` wirkt und das Nicht-`Copy`-Feld `username` (`String`) von `user1` in `user2` **verschiebt** (Move).
- **C)** Kompiliert nicht, weil `..user1` in Rust an erster Stelle statt am Ende des Struct-Literals stehen muss.
- **D)** Kompiliert nicht, weil nach `..user1` nicht einmal mehr `user1.email` oder `user1.active` gelesen werden dürften.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **B**

**Erklärung:** Die *Struct Update Syntax* `..user1` muss am Ende stehen und nutzt `=`-Semantik für alle nicht neu angegebenen Felder (§5.1). Da `username` ein `String` (kein `Copy`) ist und aus `user1` übernommen wird, wird `user1.username` nach `user2` verschoben (*moved*) und darf danach nicht mehr verwendet werden. (`user1.email`, das nicht übernommen wurde, sowie die `Copy`-Felder `user1.active` und `user1.sign_in_count` wären hingegen weiterhin nutzbar!)

</details>

### F5.5 `[Kompiliert das?]` — Methode mit `self` (Ownership-Übernahme)
Was passiert beim Kompilieren dieses Programms?

```rust
#[derive(Debug)]
struct Ticket {
    code: String,
}

impl Ticket {
    fn entwerten(self) -> String {
        format!("Entwertet: {}", self.code)
    }
}

fn main() {
    let t = Ticket {
        code: String::from("A-100"),
    };
    let quittung = t.entwerten();
    println!("{quittung}");
    println!("{t:?}");
}
```

- **A)** Kompiliert und gibt `Entwertet: A-100` sowie `Ticket { code: "A-100" }` aus.
- **B)** Kompiliert nicht, weil `#[derive(Debug)]` bei Structs mit `String`-Feldern nicht erlaubt ist.
- **C)** Kompiliert nicht, weil Methoden in einem `impl`-Block zwingend `&self` oder `&mut self` als ersten Parameter besitzen müssen.
- **D)** Kompiliert nicht (`borrow of moved value: t`), weil `fn entwerten(self)` Ownership der Instanz `t` übernimmt und verbraucht, sodass `t` im anschließenden `println!("{t:?}")` nicht mehr existiert.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **D**

**Erklärung:** Methoden dürfen `self` (ohne `&`) als ersten Parameter annehmen. Wie in §5.3 beschrieben, wird diese Technik gezielt eingesetzt, wenn eine Methode die Instanz in etwas anderes umwandelt und zur Compilezeit **verhindern** soll, dass der Aufrufer die ursprüngliche (hier „entwertete") Instanz danach noch weiterverwendet.

</details>

### F5.6 `[Bug-Suche / Code-Fix]` — Drei Fehler bei Struct-Mutation und Debug-Ausgabe
Das folgende Programm soll ein Rechteck anlegen, seine Kantenlängen per Methode verdoppeln und es anschließend im Debug-Format ausgeben. Es enthält **drei Compilerfehler**:

```rust
struct Rechteck {
    breite: u32,
    hoehe: u32,
}

impl Rechteck {
    fn verdoppeln(&self) {
        self.breite *= 2;
        self.hoehe *= 2;
    }
}

fn main() {
    let r = Rechteck { breite: 10, hoehe: 5 };
    r.verdoppeln();
    println!("Rechteck: {r:?}");
}
```

Benenne alle **drei Fehler** und gib den korrigierten Code an.

<details>
<summary>Lösung anzeigen</summary>

**Fehler:**
1. **Unveränderbare Methodenreferenz (`&self` statt `&mut self`):** Da `verdoppeln` die Felder `breite` und `hoehe` modifiziert, benötigt die Methode `&mut self` als ersten Parameter (§5.3).
2. **Unveränderbare Instanz (`let r` statt `let mut r`):** Damit `r.verdoppeln()` einen veränderbaren Borrow aufnehmen kann, muss `r` mit `let mut r = ...` gebunden werden (§5.1, §5.3).
3. **Fehlendes `#[derive(Debug)]`:** Eigene Structs implementieren weder `Display` noch `Debug` automatisch; für den Format-Spezifizierer `{r:?}` muss `#[derive(Debug)]` über `struct Rechteck` ergänzt werden (§5.2).

**Korrigierter Code:**

```rust
#[derive(Debug)]
struct Rechteck {
    breite: u32,
    hoehe: u32,
}

impl Rechteck {
    fn verdoppeln(&mut self) {
        self.breite *= 2;
        self.hoehe *= 2;
    }
}

fn main() {
    let mut r = Rechteck { breite: 10, hoehe: 5 };
    r.verdoppeln();
    println!("Rechteck: {r:?}");
}
```

</details>

### F5.7 `[Code-Lückentext]` — Field Init Shorthand und Associated Function
Ergänze die vier Lücken `/* (1) */` bis `/* (4) */`, sodass die assoziierte Funktion `Konto::neu` per *Field Init Shorthand* eine neue `Konto`-Instanz zurückgibt, `kann_decken` das Guthaben lesend prüft und `main` den Konstruktor korrekt aufruft:

```rust
struct Konto {
    inhaber: String,
    guthaben: u64,
}

impl Konto {
    fn neu(inhaber: String, guthaben: u64) -> /* (1) */ {
        Self {
            /* (2) */,
            guthaben,
        }
    }

    fn kann_decken(/* (3) */, betrag: u64) -> bool {
        self.guthaben >= betrag
    }
}

fn main() {
    let k = Konto/* (4) */neu(String::from("Clara"), 500);
    assert!(k.kann_decken(250));
}
```

<details>
<summary>Lösung anzeigen</summary>

**Lösung:**
- `/* (1) */` = `Self` *(alternativ `Konto`)*
- `/* (2) */` = `inhaber`
- `/* (3) */` = `&self`
- `/* (4) */` = `::`

**Erklärung:** Innerhalb von `impl Konto` steht `Self` als Alias für `Konto`. Weil Parameter und Struct-Feld beide `inhaber` heißen, genügt dank *Field Init Shorthand* `inhaber,` statt `inhaber: inhaber,` (§5.1). `kann_decken` liest nur und nutzt daher `&self`, während die assoziierte Funktion ohne `self` per `Konto::neu(...)` aufgerufen wird (§5.3).

</details>

### F5.8 `[Freitext]` — Wann wählt man `&self`, `&mut self` oder `self`?
Nach welcher Faustregel entscheidet man sich bei einer Methode in einem `impl`-Block zwischen `&self`, `&mut self` und `self`? Antworte in 1–2 eigenen Sätzen.

<details>
<summary>Lösung anzeigen</summary>

**Musterantwort:**
Man wählt standardmäßig `&self`, wenn die Methode die Daten der Instanz nur lesen soll, und `&mut self`, wenn sie Felder auf der Instanz verändern muss – in beiden Fällen behält der Aufrufer die Ownership. `self` (mit Ownership-Übernahme) verwendet man nur selten, und zwar dann, wenn die Methode die Instanz in einen neuen Wert transformiert und verhindern soll, dass der Aufrufer die ursprüngliche Instanz danach weiterbenutzt (§5.3).

**Stichpunkte für die Bewertung:**
- **`&self`:** Nur lesender Zugriff, kein Ownership-Verlust (häufigster Standardfall).
- **`&mut self`:** Verändernder Zugriff auf die Instanz, kein Ownership-Verlust.
- **`self`:** Übernimmt/verbraucht Ownership (seltener Fall, z. B. für Transformationen/Invalidierung der alten Instanz).

</details>

---

## Kapitel 6: Enums und Pattern Matching (*Enums and Pattern Matching*)
> **Buch-Abschnitte:** §6.1 – §6.3 | **Passende Rustlings:** `08_enums`, `12_options`

### F6.1 `[Single Choice]` — Warum `Option<T>` sicherer ist als `null`
Worin liegt laut §6.1 der entscheidende Sicherheitsvorteil von `Option<T>` gegenüber `null`-Werten in anderen Programmiersprachen?

- **A)** `Option<T>` wandelt jeden `None`-Wert zur Laufzeit automatisch in `0` oder einen leeren String um.
- **B)** `T` und `Option<T>` sind zwei verschiedene Typen: Ein Wert vom Typ `T` kann niemals „fehlen", und ein `Option<T>` kann erst wie ein `T` verwendet werden, nachdem man ihn explizit überprüft bzw. konvertiert und den `None`-Fall berücksichtigt hat.
- **C)** `Option<T>` existiert nur für Referenzen und Heap-Typen und muss vor jeder Nutzung mit `use std::option::Option;` importiert werden.
- **D)** `None`-Werte sind in Release-Builds deaktiviert und treten nur im Debug-Modus auf.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **B**

**Erklärung:** Das klassische Problem von `null` entsteht, wenn man versehentlich einen möglicherweise fehlenden Wert so benutzt, als wäre er vorhanden. In Rust kodiert das Typsystem die mögliche Abwesenheit in `Option<T>`: Überall, wo ein reines `T` steht, garantiert der Compiler einen gültigen Wert; wo `Option<T>` steht, erzwingt der Compiler vor der Verwendung die Behandlung von `Some(T)` und `None` (§6.1).

</details>

### F6.2 `[Single Choice]` — Catch-all-Muster in `match`: Variable `other` vs. `_`
Welchen Unterschied macht es im letzten Arm eines `match`-Ausdrucks, ob man den Platzhalter `_` verwendet (z. B. `_ => ()`) statt eines Variablennamens wie `other` (`other => ()`)?

- **A)** `_` passt ausschließlich auf `None`, nicht auf andere Enum-Varianten.
- **B)** `_` muss als erster Arm im `match` stehen, während `other` am Ende steht.
- **C)** `_` schaltet die Erschöpfungsprüfung (*Exhaustiveness Check*) auch für alle anderen `match`-Blöcke der Funktion aus.
- **D)** `_` passt auf jeden verbleibenden Wert, **bindet** ihn aber an keine Variable – dadurch wird weder Ownership verschoben noch eine Compiler-Warnung wegen einer ungenutzten Variable ausgelöst.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **D**

**Erklärung:** Sowohl ein Variablenname (`other`) als auch `_` decken als Catch-all-Muster alle übrigen Fälle ab und erfüllen die Erschöpfungsprüfung von `match`. Wenn man den aufgefangenen Wert im Arm jedoch gar nicht benötigt, vermeidet `_` eine Bindung (kein Move, keine `unused variable`-Warnung, §6.2).

</details>

### F6.3 `[Multiple Choice]` — Varianten und Möglichkeiten von Rust-Enums
Welche Aussagen über Enums in Rust treffen zu? *(Mehrere Antworten sind richtig)*

- **A)** Einzelne Varianten desselben Enums können unterschiedlich viele und verschiedenartige Daten direkt in sich tragen (z. B. gar keine Daten, Tupel-Werte oder benannte Felder wie ein Struct).
- **B)** Genau wie auf Structs lassen sich auch auf Enums eigene Methoden und assoziierte Funktionen über `impl`-Blöcke definieren.
- **C)** Alle Varianten eines Enums müssen zwingend denselben eingebetteten Datentyp besitzen.
- **D)** `Option<T>` sowie seine Varianten `Some` und `None` sind im Standard-Prelude enthalten und stehen ohne explizites `use` oder `Option::`-Präfix direkt bereit.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antworten:** **A, B, D**

**Erklärung:** Ein einziges Rust-Enum (wie das `Message`-Beispiel `Quit`, `Move { x: i32, y: i32 }`, `Write(String)`, `ChangeColor(i32, i32, i32)` aus §6.1) kann völlig unterschiedlich aufgebaute Varianten vereinen und eigene `impl`-Methoden besitzen. Zudem bindet Rust `Option<T>`, `Some` und `None` automatisch über das Prelude in jeden Scope ein (§6.1).

</details>

### F6.4 `[Kompiliert das?]` — Addition von `i8` und `Option<i8>`
Was passiert beim Kompilieren des folgenden Snippets?

```rust
fn main() {
    let x: i8 = 5;
    let y: Option<i8> = Some(5);

    let sum = x + y;
    println!("{sum:?}");
}
```

- **A)** Kompiliert und gibt `Some(10)` aus.
- **B)** Kompiliert und gibt `10` aus, weil `y` sichtbar mit `Some(5)` initialisiert wird.
- **C)** Kompiliert nicht (`cannot add Option<i8> to i8`), weil `i8` und `Option<i8>` unterschiedliche Typen sind und der innere Wert erst sicher aus `Option<i8>` entpackt werden muss.
- **D)** Kompiliert nicht, weil `Option<i8>` nur für 32- oder 64-Bit-Zahlen unterstützt wird.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **C**

**Erklärung:** Selbst wenn `y` hier `Some(5)` ist, hat `y` zur Compilezeit den Typ `Option<i8>` und könnte prinzipiell `None` sein. Rust verbietet daher `x + y` mit `error[E0277]: cannot add Option<i8> to i8`, bis `y` z. B. per `match`, `if let` oder Methoden auf `Option` in ein `i8` überführt wurde (§6.1).

</details>

### F6.5 `[Kompiliert das?]` — Die Divergenz-Regel bei `let...else`
In §6.3 führt das Buch `let...else` ein, um auf dem „Happy Path" zu bleiben. Was passiert beim Kompilieren dieses Programms?

```rust
fn verdopple_falls_vorhanden(wert: Option<i32>) -> i32 {
    let Some(zahl) = wert else {
        0
    };
    zahl * 2
}

fn main() {
    println!("{}", verdopple_falls_vorhanden(None));
}
```

- **A)** Kompiliert nicht (`else clause of let...else does not diverge`), weil der `else`-Block zwingend aus dem aktuellen Kontrollfluss aussteigen muss – z. B. mit `return 0;` (oder `break`, `continue`, `panic!`) –, da `zahl` sonst in der Zeile `zahl * 2` ungebunden wäre.
- **B)** Kompiliert und gibt `0` aus, weil der `else`-Block `0` automatisch an `zahl` bindet.
- **C)** Kompiliert und gibt `0` aus, weil der `else`-Block automatisch die Funktion verlässt.
- **D)** Kompiliert nicht, weil vor `Some(zahl)` das Schlüsselwort `if` stehen muss (`let...else` existiert in Rust nicht).

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **A**

**Erklärung:** `let...else` bindet bei einem Treffer die Muster-Variable (`zahl`) im **äußeren Scope**, damit der nachfolgende Code ohne zusätzliche Verschachtelung weiterarbeiten kann. Passt das Muster nicht, darf die Ausführung niemals hinter das `let...else` fallen, weil `zahl` dort nicht initialisiert wäre. Der `else`-Zweig muss daher divergieren – hier konkret durch `return 0;` statt bloß `0` (§6.3).

</details>

### F6.6 `[Bug-Suche / Code-Fix]` — Fehlerhaftes `match` auf `Option<i32>`
Die folgende Funktion soll (analog zu Listing 6-5) zu einer `Option<i32>` eins addieren, sofern ein Wert vorhanden ist. Sie kompiliert jedoch wegen **zweier Fehler** nicht:

```rust
fn plus_eins(x: Option<i32>) -> Option<i32> {
    match x {
        Some(i) => i + 1,
    }
}

fn main() {
    let fuenf = Some(5);
    println!("{:?}", plus_eins(fuenf));
    println!("{:?}", plus_eins(None));
}
```

Benenne die **beiden Fehler** in `plus_eins` und gib den korrigierten Code an.

<details>
<summary>Lösung anzeigen</summary>

**Fehler:**
1. **Nicht-erschöpfendes `match` (*Non-exhaustive patterns*):** `match`-Ausdrücke in Rust müssen **alle** möglichen Varianten abdecken. Hier fehlt der Arm für `None` (§6.2).
2. **Falscher Rückgabetyp im `Some`-Arm:** Die Funktion verspricht `-> Option<i32>`, aber `i + 1` liefert einen bloßen `i32`. Das Ergebnis muss wieder in `Some(i + 1)` verpackt werden (§6.2).

**Korrigierter Code:**

```rust
fn plus_eins(x: Option<i32>) -> Option<i32> {
    match x {
        None => None,
        Some(i) => Some(i + 1),
    }
}

fn main() {
    let fuenf = Some(5);
    println!("{:?}", plus_eins(fuenf));
    println!("{:?}", plus_eins(None));
}
```

</details>

### F6.7 `[Code-Lückentext]` — Auf dem „Happy Path" bleiben mit `let...else`
Angelehnt an Listing 6-9 aus §6.3 soll `beschreibe_quartal` mithilfe von `let...else` prüfen, ob `muenze` die Variante `Muenze::Quarter(staat)` ist. Falls nicht, kehrt die Funktion sofort mit `None` zurück; andernfalls steht `staat` direkt im äußeren Funktionskörper bereit. Fülle die drei Lücken `/* (1) */`, `/* (2) */` und `/* (3) */` aus:

```rust
#[derive(Debug)]
enum Bundesstaat {
    Alabama,
    Alaska,
}

enum Muenze {
    Penny,
    Dime,
    Quarter(Bundesstaat),
}

fn beschreibe_quartal(muenze: Muenze) -> Option<String> {
    /* (1) */ Muenze::Quarter(staat) = muenze /* (2) */ {
        /* (3) */;
    };

    Some(format!("Quarter aus {staat:?}!"))
}

fn main() {
    assert_eq!(
        beschreibe_quartal(Muenze::Quarter(Bundesstaat::Alaska)),
        Some(String::from("Quarter aus Alaska!"))
    );
    assert_eq!(beschreibe_quartal(Muenze::Penny), None);
}
```

<details>
<summary>Lösung anzeigen</summary>

**Lösung:**
- `/* (1) */` = `let`
- `/* (2) */` = `else`
- `/* (3) */` = `return None`

**Vollständige Funktion:**

```rust
fn beschreibe_quartal(muenze: Muenze) -> Option<String> {
    let Muenze::Quarter(staat) = muenze else {
        return None;
    };

    Some(format!("Quarter aus {staat:?}!"))
}
```

**Erklärung:** Mit `let <Muster> = <Ausdruck> else { return None; };` wird `staat` bei einem Treffer im äußeren Scope gebunden, sodass die Hauptlogik flach auf dem „Happy Path" ohne tiefe `if let`-Verschachtelung weiterlaufen kann (§6.3).

</details>

### F6.8 `[Freitext]` — Abwägung zwischen `match` und `if let`
Welchen Kompromiss (*Trade-off*) geht man laut §6.3 ein, wenn man `if let` anstelle eines `match`-Ausdrucks verwendet? Antworte in 1–2 eigenen Sätzen.

<details>
<summary>Lösung anzeigen</summary>

**Musterantwort:**
Mit `if let` gewinnt man deutlich kürzeren, weniger eingerückten Code ohne Boilerplate wie `_ => ()`, wenn man nur auf ein einziges Muster reagieren und alle übrigen Fälle ignorieren möchte. Im Gegenzug verliert man jedoch die vom Compiler erzwungene **Erschöpfungsprüfung (*exhaustive checking*)** von `match`, die sonst automatisch warnt bzw. fehlschlägt, falls man später neue Enum-Varianten ergänzt und vergisst, sie zu behandeln (§6.3).

**Stichpunkte für die Bewertung:**
- **Vorteil von `if let`:** Weniger Tipparbeit, geringere Einrückung, kein `_ => ()`-Boilerplate für irrelevante Varianten.
- **Nachteil / Preis:** Verzicht auf die automatische **Exhaustiveness-Prüfung** des Compilers, die `match` garantiert.

</details>

---

## Kapitel 7: Packages, Crates und Module (*Packages, Crates, and Modules*)
> **Buch-Abschnitte:** §7.1 – §7.5 | **Passende Rustlings:** `10_modules`

### F7.1 `[Single Choice]` — Regeln für Packages und Crates
Welche Aussage über den Aufbau eines Cargo-Packages und die darin enthaltenen Crates ist korrekt?

- **A)** Ein Package muss immer genau ein Library-Crate (`src/lib.rs`) und mindestens ein Binary-Crate (`src/main.rs`) enthalten.
- **B)** Ein Package darf beliebig viele Binary-Crates, aber höchstens **ein** Library-Crate enthalten (und muss insgesamt mindestens ein Crate besitzen).
- **C)** Jede `.rs`-Datei im Ordner `src/` bildet automatisch ein eigenes Crate mit eigenem Crate-Root.
- **D)** Ein Package kann mehrere Library-Crates enthalten, solange diese im Unterordner `src/lib/` abgelegt werden.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **B**

**Erklärung:** Ein Cargo-Package (definiert durch `Cargo.toml`) muss mindestens ein Crate enthalten. Dabei darf es **maximal ein** Library-Crate (`src/lib.rs` als Crate-Root) besitzen, aber **beliebig viele** Binary-Crates (`src/main.rs` sowie weitere Dateien unter `src/bin/*.rs`). Normale `.rs`-Dateien unter `src/` sind keine eigenen Crates, sondern Module innerhalb des Modulbaums (§7.1).

</details>

### F7.2 `[Multiple Choice]` — Sichtbarkeit von Modulen, `pub struct` und `pub enum`
Welche der folgenden Aussagen zu den Sichtbarkeitsregeln (*Privacy Rules*) in Rust treffen zu? *(Mehrere Antworten sind richtig)*

- **A)** Markiert man ein `struct` mit `pub`, wird zwar der Typ öffentlich sichtbar, seine einzelnen Felder bleiben aber standardmäßig **privat**.
- **B)** Markiert man ein `enum` mit `pub`, sind automatisch **alle** seine Varianten öffentlich, ohne dass `pub` vor jeder Variante stehen muss.
- **C)** Ein Elternmodul darf standardmäßig auf alle privaten Funktionen und Typen seiner direkten Kindmodule zugreifen.
- **D)** Ein Kindmodul darf auf private Elemente seiner Eltern- und Vorfahrenmodule zugreifen.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antworten:** **A, B, D**

**Erklärung:** In Rust sind alle Elemente (Funktionen, Methoden, Structs, Enums, Module, Konstanten) standardmäßig privat gegenüber Elternmodulen: Elternmodule sehen die privaten Implementierungsdetails ihrer Kindmodule **nicht** (daher ist **C** falsch), während Kindmodule den Kontext ihrer Vorfahrenmodule einsehen dürfen (**D**, §7.2). Bei einem `pub struct` muss jedes Feld, das von außen direkt les- oder schreibbar sein soll, einzeln mit `pub` markiert werden (**A**). Ein `pub enum` hingegen wäre ohne zugängliche Varianten kaum nutzbar, weshalb alle Varianten eines öffentlichen Enums automatisch öffentlich sind (**B**, §7.3).

</details>

### F7.3 `[Kompiliert das?]` — Instanziierung eines `pub struct` mit privatem Feld
Kompiliert das folgende Programm, und falls ja, was gibt es aus?

```rust
mod back_of_house {
    pub struct Breakfast {
        pub toast: String,
        seasonal_fruit: String,
    }

    impl Breakfast {
        pub fn summer(toast: &str) -> Breakfast {
            Breakfast {
                toast: String::from(toast),
                seasonal_fruit: String::from("Pfirsiche"),
            }
        }
    }
}

fn main() {
    let mut meal = back_of_house::Breakfast::summer("Roggen");
    meal.toast = String::from("Weizen");
    let direct = back_of_house::Breakfast {
        toast: String::from("Dinkel"),
        seasonal_fruit: String::from("Beeren"),
    };
    println!("{} & {}", meal.toast, direct.toast);
}
```

- **A)** Kompiliert und gibt `Weizen & Dinkel` aus.
- **B)** Kompiliert nicht, weil `meal.toast` außerhalb des Moduls `back_of_house` nicht überschrieben werden darf.
- **C)** Kompiliert nicht, weil `direct` außerhalb von `back_of_house` nicht direkt per Struct-Literal erzeugt werden kann, da das Feld `seasonal_fruit` privat ist.
- **D)** Kompiliert nicht, weil `Breakfast::summer` keinen Zugriff auf das private Feld `seasonal_fruit` hat.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **C**

**Erklärung:** Da `Breakfast` mindestens ein privates Feld (`seasonal_fruit`) besitzt, kann Code außerhalb von `back_of_house` keine Instanz per Struct-Literal (`Breakfast { ... }`) konstruieren – der Compiler bricht mit `error[E0451]: field seasonal_fruit of struct Breakfast is private` ab. Stattdessen **muss** eine öffentliche Konstruktorfunktion wie `Breakfast::summer` bereitgestellt und genutzt werden. Das öffentliche Feld `meal.toast` darf hingegen problemlos gelesen und geändert werden (§7.3).

</details>

### F7.4 `[Single Choice]` — Module in eigene Dateien auslagern
In `src/lib.rs` wird `mod front_of_house;` deklariert. Innerhalb von `front_of_house` soll ein öffentliches Untermodul `hosting` definiert und ebenfalls in eine eigene Datei ausgelagert werden. Welche Dateistruktur (im aktuellen, empfohlenen Rust-Stil) erwartet der Compiler?

- **A)** `src/front_of_house.rs` (enthält `pub mod hosting;`) und `src/front_of_house/hosting.rs`
- **B)** `src/front_of_house.rs` und `src/hosting.rs` (enthält `use super::front_of_house;`)
- **C)** `src/front_of_house/lib.rs` und `src/front_of_house/hosting/lib.rs`
- **D)** Nur `src/front_of_house/hosting.rs`; die Datei `src/front_of_house.rs` darf dann nicht gleichzeitig existieren.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **A**

**Erklärung:** Für ein Modul `front_of_house` im Crate-Root sucht der Compiler nach `src/front_of_house.rs` (oder im älteren Stil `src/front_of_house/mod.rs`). Hat dieses Modul wiederum ein Untermodul `pub mod hosting;`, gehört dessen Code in einen gleichnamigen Unterordner: `src/front_of_house/hosting.rs`. Würde `src/hosting.rs` direkt unter `src/` liegen, wäre `hosting` ein Kindmodul des Crate-Roots statt von `front_of_house` (§7.5).

</details>

### F7.5 `[Kompiliert das?]` — Gültigkeitsbereich (Scope) von `use` bei Untermodulen
Was passiert beim Kompilieren dieses Programms?

```rust
mod front_of_house {
    pub mod hosting {
        pub fn add_to_waitlist() {}
    }
}

use crate::front_of_house::hosting;

mod customer {
    pub fn eat_at_restaurant() {
        hosting::add_to_waitlist();
    }
}

fn main() {
    customer::eat_at_restaurant();
}
```

- **A)** Kompiliert problemlos und ruft `add_to_waitlist()` auf.
- **B)** Kompiliert nicht, weil `mod front_of_house` zwingend als `pub mod front_of_house` deklariert werden muss.
- **C)** Kompiliert nicht, weil absolute Pfade mit `crate::` nur in Library-Crates (`src/lib.rs`), nicht aber in Binary-Crates erlaubt sind.
- **D)** Kompiliert nicht, weil `use crate::front_of_house::hosting;` nur eine Abkürzung in dem Scope erzeugt, in dem `use` steht, und im neuen Untermodul `customer` nicht automatisch sichtbar ist.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **D**

**Erklärung:** Eine `use`-Anweisung gilt nur für den konkreten Scope, in dem sie steht (`error[E0433]: cannot find module or crate hosting in this scope`). Da `mod customer` einen eigenen Kind-Scope öffnet, ist die im Crate-Root definierte `use`-Abkürzung dort nicht direkt gebunden. Lösung: Entweder `use crate::front_of_house::hosting;` direkt **innerhalb** von `mod customer` schreiben oder dort über `super::hosting::add_to_waitlist()` auf das `use`-Binding des Elternmoduls verweisen (§7.4).

</details>

### F7.6 `[Bug-Suche / Code-Fix]` — Relative Pfade und Sichtbarkeit zwischen Eltern- und Kindmodul
Der folgende Code enthält **zwei** Kompilierfehler beim Zusammenspiel von Eltern- und Kindmodul. Benenne beide Fehler und gib den korrigierten Code an.

```rust
fn deliver_order() {}

mod back_of_house {
    fn cook_order() {}

    fn fix_incorrect_order() {
        cook_order();
        deliver_order();
    }
}

fn main() {
    back_of_house::fix_incorrect_order();
}
```

<details>
<summary>Lösung anzeigen</summary>

**Gefundene Fehler:**
1. **Fehlender Pfad zum Elternmodul (`super::`):** Innerhalb von `back_of_house` wird `deliver_order()` ohne Pfadpräfix aufgerufen. Da `deliver_order` im Elternmodul (Crate-Root) definiert ist, muss der Aufruf `super::deliver_order()` (oder `crate::deliver_order()`) lauten (§7.3).
2. **Fehlende Sichtbarkeit (`pub`):** `fix_incorrect_order` ist standardmäßig privat, weshalb `main()` im Elternmodul diese Funktion nicht aufrufen darf. Sie muss als `pub fn fix_incorrect_order()` deklariert werden (§7.2, §7.3).

**Korrigierter Code:**
```rust
fn deliver_order() {}

mod back_of_house {
    fn cook_order() {}

    pub fn fix_incorrect_order() {
        cook_order();
        super::deliver_order();
    }
}

fn main() {
    back_of_house::fix_incorrect_order();
}
```

</details>

### F7.7 `[Code-Lückentext]` — Verschachtelte Pfade, Alias und Re-Export mit `use`
Fülle die drei Lücken `/* (1) */`, `/* (2) */` und `/* (3) */` so aus, dass die Kommentare exakt erfüllt werden und der Code kompiliert:

```rust
// 1. Importiert sowohl `std::io` selbst als auch `std::io::Write` in einer einzigen Zeile:
use std::io::{/* (1) */, Write};

// 2. Importiert `std::io::Result` unter dem lokalen Alias `IoResult`:
use std::io::Result /* (2) */ IoResult;

mod internal {
    pub mod api {
        pub fn connect() -> bool { true }
    }
}

// 3. Re-exportiert `connect`, sodass auch externe Nutzer dieses Moduls direkt darauf zugreifen können:
/* (3) */ internal::api::connect;
```

<details>
<summary>Lösung anzeigen</summary>

**Lösungen für die Lücken:**
- `/* (1) */`: `self`
- `/* (2) */`: `as`
- `/* (3) */`: `pub use`

**Erklärung:** Mit `self` in geschweiften Klammern (`use std::io::{self, Write};`) fasst man `use std::io;` und `use std::io::Write;` kompakt zusammen. Mit `as` vergibt man einen neuen lokalen Namen zur Vermeidung von Namenskonflikten (`Result as IoResult`). Mit `pub use` (*Re-exporting*) bringt man ein Element in den aktuellen Scope und macht es zugleich für externen Code öffentlich verfügbar (§7.4).

</details>

### F7.8 `[Freitext]` — Idiomatische `use`-Pfade und der Nutzen von `pub use`
Warum importiert man in Rust Funktionen idiomatischerweise über ihr Elternmodul (z. B. `use crate::front_of_house::hosting;` mit Aufruf `hosting::add_to_waitlist()`), Structs und Enums dagegen meist direkt (z. B. `use std::collections::HashMap;`), und welchen architektonischen Vorteil bietet `pub use`? *(Antworte in 1–3 eigenen Sätzen.)*

<details>
<summary>Lösung anzeigen</summary>

**Musterantwort:**
Beim Funktionsaufruf über das Elternmodul (`hosting::add_to_waitlist()`) erkennt man am Aufrufort sofort, dass die Funktion **nicht lokal** im aktuellen Modul definiert ist, ohne den kompletten Pfad wiederholen zu müssen; bei Structs und Enums ist der direkte Import bis zum Typnamen üblich (sofern kein Namenskonflikt wie bei zwei `Result`-Typen vorliegt). `pub use` erlaubt es, intern eine tiefe, für die Entwicklung sinnvolle Modulstruktur zu nutzen, nach außen hin aber eine flache, bequeme öffentliche API zu präsentieren.

**Bewertungs-Stichpunkte:**
- Funktionen über Elternmodul importieren macht am Aufrufort deutlich, dass die Funktion nicht lokal definiert ist (§7.4).
- Structs, Enums und andere Items werden idiomatischerweise mit vollem Pfad direkt importiert (Ausnahme: Namensgleichheit zweier Typen, dann Elternmodul oder `as`, §7.4).
- `pub use` (Re-Export) entkoppelt die interne Modulorganisation von der externen öffentlichen API für Bibliotheksnutzer (§7.4).

</details>

---

## Kapitel 8: Häufig verwendete Kollektionen (*Common Collections*)
> **Buch-Abschnitte:** §8.1 – §8.3 | **Passende Rustlings:** `05_vecs`, `09_strings`, `11_hashmaps`

### F8.1 `[Single Choice]` — `&v[i]` vs. `v.get(i)` bei Vektoren
Gegeben sei `let v = vec![10, 20, 30];`. Worin unterscheiden sich `let a = &v[10];` und `let b = v.get(10);` bei einem Index außerhalb der Vektorgrenzen?

- **A)** Beide Ausdrücke geben sicher `Option::None` zurück, ohne das Programm abzubrechen.
- **B)** `&v[10]` löst zur Laufzeit einen `panic!` aus, während `v.get(10)` sicher `None` (vom Typ `Option<&i32>`) zurückgibt.
- **C)** `&v[10]` wird bereits zur Kompilierzeit vom Borrow Checker abgelehnt, während `v.get(10)` kompiliert.
- **D)** `v.get(10)` liefert den Standardwert `&0`, während `&v[10]` `None` zurückgibt.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **B**

**Erklärung:** Rust bietet zwei Wege zum Lesen von Vektorelementen: Der Index-Operator `&v[i]` ist für Fälle gedacht, in denen ein ungültiger Index einen Programmierfehler darstellt und das Programm per `panic!` abbrechen soll. `v.get(i)` hingegen gibt `Option<&T>` zurück (`Some(&element)` oder `None`), sodass Zugriffe außerhalb der Grenzen regulär im Code behandelt werden können (§8.1).

</details>

### F8.2 `[Kompiliert das?]` — Referenzen auf Vektorelemente und `push`
Kompiliert das folgende Programm, und warum (bzw. warum nicht)?

```rust
fn main() {
    let mut v = vec![1, 2, 3];
    let first = &v[0];
    v.push(4);
    println!("Das erste Element ist: {first}");
}
```

- **A)** Kompiliert und gibt `Das erste Element ist: 1` aus.
- **B)** Kompiliert, stürzt aber zur Laufzeit mit einem `panic!` ab, falls der Vektor auf dem Heap neu alloziert wird.
- **C)** Kompiliert nicht, weil `v.push(4)` eine mutierbare Referenz auf `v` benötigt, während die unveränderliche Referenz `first` noch aktiv verwendet wird.
- **D)** Kompiliert nicht, weil `&v[0]` das erste Element aus dem Vektor herausbewegt (*move*).

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **C**

**Erklärung:** Vektoren legen ihre Elemente hintereinander auf dem Heap ab. Wenn `v.push(4)` keinen freien Platz mehr in der aktuellen Kapazität findet, muss ein neuer Speicherbereich alloziert und der gesamte Inhalt dorthin kopiert werden. Dadurch würde `first` auf freigegebenen Speicher zeigen (*Dangling Reference*)! Der Borrow Checker verhindert dies bereits zur Kompilierzeit (`error[E0502]: cannot borrow v as mutable because it is also borrowed as immutable`, §8.1).

</details>

### F8.3 `[Single Choice]` — String-Verkettung mit `+` vs. `format!`
Betrachte folgenden Codeausschnitt:

```rust
let s1 = String::from("Hallo, ");
let s2 = String::from("Welt!");
let s3 = s1 + &s2;
```

Welche Variablen sind **nach** der Zuweisung an `s3` noch gültig und nutzbar?

- **A)** `s2` und `s3` sind gültig, `s1` jedoch nicht mehr, da der `+`-Operator Ownership von `s1` übernimmt.
- **B)** `s1`, `s2` und `s3` sind weiterhin gültig, weil `+` intern beide Strings klont.
- **C)** Nur `s3` ist gültig; sowohl `s1` als auch `s2` wurden verschoben (*moved*).
- **D)** Der Code kompiliert gar nicht, weil `+` rechts ein `&str` erwartet und `&String` (`&s2`) nicht akzeptiert.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **A**

**Erklärung:** Der `+`-Operator ruft die Methode `fn add(self, s: &str) -> String` auf. Da der erste Parameter `self` (ohne `&`) ist, wird `s1` in `add` hineinverschoben (*moved*) und ist danach ungültig – `add` hängt die Bytes von `s2` effizient an den Puffer von `s1` an und gibt Ownership als `s3` zurück. `&s2` (`&String`) wird per *Deref Coercion* automatisch zu `&str` umgewandelt und nur geliehen, bleibt also gültig. Möchte man keinen Operanden verschieben, nutzt man `format!("{s1}{s2}")`, das ausschließlich Referenzen verwendet (§8.2).

</details>

### F8.4 `[Multiple Choice]` — Enums im `Vec`, `String`-Methoden und `HashMap`-Ownership
Welche Aussagen über `Vec<T>`, `String` und `HashMap<K, V>` sind korrekt? *(Mehrere Antworten sind richtig)*

- **A)** Da ein `Vec<T>` nur Werte eines einzigen Typs `T` speichern kann, definiert man ein `enum` mit passenden Varianten, wenn man unterschiedlich typisierte Werte gemeinsam in einem Vektor ablegen möchte.
- **B)** Die Methode `s.push_str(anhang)` übernimmt Ownership ihres Arguments, sodass eine übergebene `&str`-Variable danach nicht mehr verwendet werden kann.
- **C)** Übergibt man eigene `String`-Werte (ohne `Copy`-Trait) als Schlüssel und Wert an `map.insert(key, val)`, werden sie in die `HashMap` verschoben (*moved*) und sind danach nicht mehr nutzbar.
- **D)** Ruft man `map.insert(k, v)` mit einem bereits vorhandenen Schlüssel `k` auf, wird der bisher gespeicherte Wert standardmäßig durch `v` überschrieben.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antworten:** **A, C, D**

**Erklärung:** Alle Varianten eines Enums gehören zum selben Enum-Typ, sodass `Vec<SpreadsheetCell>` problemlos Ganzzahlen, Fließkommazahlen und Texte gemeinsam speichern kann (**A**, §8.1). `push_str` erwartet lediglich ein String-Slice (`&str`) und übernimmt **kein** Ownership (**B** ist falsch; ergänzend nimmt `push` ein einzelnes `char`, §8.2). Bei `HashMap::insert` werden Typen ohne `Copy` (wie `String`) in die Map verschoben (**C**), und ein erneutes `insert` mit gleichem Schlüssel ersetzt den alten Wert (**D**, §8.3).

</details>

### F8.5 `[Kompiliert das?]` — UTF-8-Länge und String-Slicing
Was passiert beim Kompilieren und Ausführen dieses Programms?

```rust
fn main() {
    let s = String::from("Grüße");
    println!("Bytes: {}, Chars: {}", s.len(), s.chars().count());
    let teil = &s[0..3];
    println!("{teil}");
}
```

- **A)** Kompiliert und gibt `Bytes: 5, Chars: 5` sowie `Grü` aus.
- **B)** Kompiliert nicht, weil Rust Bereichs-Slices wie `&s[0..3]` auf `String` grundsätzlich zur Kompilierzeit verbietet.
- **C)** Kompiliert und gibt `Bytes: 7, Chars: 5` sowie `Gr` aus (angebrochene Multi-Byte-Zeichen werden beim Slicing verworfen).
- **D)** Kompiliert, gibt zuerst `Bytes: 7, Chars: 5` aus und bricht dann bei `&s[0..3]` zur Laufzeit mit einem `panic!` ab, weil Byte-Index `3` mitten im 2-Byte-UTF-8-Zeichen `'ü'` liegt.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **D**

**Erklärung:** `String` ist UTF-8-codiert. In `"Grüße"` belegen `'G'`, `'r'` und `'e'` je 1 Byte, `'ü'` (Bytes `2..4`) und `'ß'` (Bytes `4..6`) aber jeweils **2 Bytes** – `s.len()` liefert daher `7` Bytes, während `s.chars().count()` `5` Unicode-Skalarwerte zählt. String-Slicing mittels Byte-Range ist zwar kompilierbar, erfordert aber exakte UTF-8-Zeichengrenzen (`&s[0..4]` ergäbe `"Grü"`). Da Index `3` mitten in `'ü'` schneidet, bricht das Programm zur Laufzeit mit einem `panic!` (`byte index 3 is not a char boundary`) ab (§8.2).

</details>

### F8.6 `[Bug-Suche / Code-Fix]` — Anhängen an `String` und Auslesen des ersten Zeichens
Das folgende Snippet enthält **zwei** typische Kompilierfehler im Umgang mit `String`. Benenne beide Fehler und gib eine funktionierende Korrektur an.

```rust
fn main() {
    let mut word = String::from("ro");
    word.push("st");
    let first = word[0];
    println!("Wort: {word}, Erstes Zeichen: {first}");
}
```

<details>
<summary>Lösung anzeigen</summary>

**Gefundene Fehler:**
1. **`push` statt `push_str`:** `String::push` akzeptiert nur ein einzelnes `char` (z. B. `'s'`). Um ein String-Slice `&str` wie `"st"` anzuhängen, muss `word.push_str("st")` verwendet werden (§8.2).
2. **Direkte Ganzzahl-Indizierung `word[0]`:** Rust erlaubt keinen Indexzugriff mit Ganzzahlen auf `String` (`the type str cannot be indexed by {integer}`). Um den ersten Unicode-Skalarwert (`char`) auszulesen, nutzt man `word.chars().next()` (§8.2).

**Korrigierter Code:**
```rust
fn main() {
    let mut word = String::from("ro");
    word.push_str("st");
    let first = word.chars().next().unwrap();
    println!("Wort: {word}, Erstes Zeichen: {first}");
}
```

</details>

### F8.7 `[Code-Lückentext]` — Häufigkeiten zählen mit der `Entry`-API von `HashMap`
Vervollständige die drei Lücken `/* (1) */`, `/* (2) */` und `/* (3) */`, sodass für jedes Wort der Zähler in der `HashMap` angelegt (Startwert `0`) bzw. um `1` erhöht wird:

```rust
use std::collections::HashMap;

fn main() {
    let text = "hallo welt wunderbare welt";
    let mut map = HashMap::new();

    for word in text.split_whitespace() {
        let count = map./* (1) */(word)./* (2) */(0);
        /* (3) */ += 1;
    }

    assert_eq!(map.get("welt"), Some(&2));
}
```

<details>
<summary>Lösung anzeigen</summary>

**Lösungen für die Lücken:**
- `/* (1) */`: `entry`
- `/* (2) */`: `or_insert`
- `/* (3) */`: `*count`

**Erklärung:** `map.entry(word)` liefert ein `Entry`-Enum, das prüft, ob der Schlüssel bereits existiert. `.or_insert(0)` fügt `0` ein, falls der Schlüssel noch fehlt, und gibt in beiden Fällen eine **mutierbare Referenz** (`&mut V`) auf den Wert in der Map zurück. Um den referenzierten Zähler zu erhöhen, muss `count` mit dem Dereferenzierungsoperator `*count += 1;` dereferenziert werden (§8.3).

</details>

### F8.8 `[Freitext]` — Warum verbietet Rust `s[0]` auf `String`?
Warum lehnt der Rust-Compiler direkten Indexzugriff wie `s[0]` auf einen `String` ab? Gehe kurz auf die interne Darstellung von `String` und die verschiedenen Sichtweisen auf Unicode-Text ein. *(Antworte in 1–3 eigenen Sätzen.)*

<details>
<summary>Lösung anzeigen</summary>

**Musterantwort:**
Ein `String` ist ein Wrapper um einen UTF-8-codierten `Vec<u8>`, bei dem ein Zeichen je nach Unicode-Zeichen zwischen 1 und 4 Bytes belegen kann. Dadurch ist unklar, ob `s[0]` das erste **Byte**, den ersten **Unicode-Skalarwert** (`char`) oder das erste sichtbare Schriftzeichen (**Grapheme Cluster**) liefern sollte – zumal das bloße Zurückgeben eines einzelnen Bytes fast nie das Erwartete ist und das Abzählen von Zeichen keine konstante Laufzeit $O(1)$ garantieren kann. Rust verlangt deshalb explizite Methoden wie `.bytes()` oder `.chars()`.

**Bewertungs-Stichpunkte:**
- Interne Speicherung als UTF-8 mit variabler Byte-Länge pro Zeichen (1 bis 4 Bytes; ein Byte-Index entspricht nicht automatisch einem Buchstaben, §8.2).
- Drei verschiedene Sichtweisen auf UTF-8-Strings in Rust: Bytes (`u8`), Unicode Scalar Values (`char`) und Grapheme Clusters (§8.2).
- Indexoperationen lassen $O(1)$-Komplexität erwarten, die bei UTF-8-Zeichensuche nicht garantiert werden kann, und verhindern subtile Bugs durch unerwartete Roh-Byte-Werte (§8.2).

</details>

---

## Kapitel 9: Fehlerbehandlung (*Error Handling*)
> **Buch-Abschnitte:** §9.1 – §9.3 | **Passende Rustlings:** `13_error_handling`

### F9.1 `[Single Choice]` — Stack Unwinding vs. `panic = 'abort'`
Was bewirkt die Einstellung `panic = 'abort'` unter `[profile.release]` in der `Cargo.toml` im Vergleich zu Rusts Standardverhalten bei einem `panic!`?

- **A)** Alle `panic!`-Aufrufe werden im Release-Build automatisch in `Result::Err`-Werte konvertiert.
- **B)** Statt den Call-Stack Funktion für Funktion rückwärts abzuräumen (*Unwinding*) und Daten aufzuräumen, beendet Rust den Prozess sofort und überlässt die Speicherfreigabe dem Betriebssystem, wodurch die kompilierte Binärdatei kleiner wird.
- **C)** Der Compiler bricht den Build mit einem Fehler ab, falls irgendwo im Code `unwrap()`, `expect()` oder `panic!` verwendet wird.
- **D)** Bei einem Absturz wird auch ohne `RUST_BACKTRACE=1` automatisch ein vollständiger Stack-Backtrace auf die Festplatte geschrieben.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **B**

**Erklärung:** Standardmäßig führt Rust bei einem `panic!` ein *Stack Unwinding* durch: Es wandert den Stack zurück und räumt die Daten jeder aktiven Funktion sauber auf. Das kostet zusätzlichen Code in der Binärdatei. Mit `panic = 'abort'` bricht das Programm sofort ohne Unwinding ab, das Betriebssystem gibt den Prozessspeicher frei und die ausführbare Datei wird kompakter (§9.1).

</details>

### F9.2 `[Single Choice]` — `unwrap()` vs. `expect()` auf `Result<T, E>`
Worin liegt der Unterschied zwischen `File::open("config.toml").unwrap()` und `File::open("config.toml").expect("config.toml konnte nicht geöffnet werden")`?

- **A)** `unwrap()` löst einen `panic!` aus, während `expect()` den Fehler wie der `?`-Operator an die aufrufende Funktion zurückgibt.
- **B)** `expect()` fängt `io::ErrorKind::NotFound` automatisch ab und legt eine leere Datei an, während `unwrap()` abstürzt.
- **C)** `unwrap()` darf nur in `#[test]`-Funktionen verwendet werden, während `expect()` auch in Produktivcode kompiliert.
- **D)** Beide geben im `Ok`-Fall den enthaltenen Wert zurück und lösen im `Err`-Fall einen `panic!` aus, aber `expect()` nutzt die übergebene Nachricht als aussagekräftigen Kontext in der Panic-Meldung.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **D**

**Erklärung:** Sowohl `unwrap()` als auch `expect()` sind Hilfsmethoden auf `Result<T, E>` (und `Option<T>`), die bei `Err` panicken. Während `unwrap()` nur eine generische Standardmeldung mit dem Fehlerwert ausgibt, erlaubt `expect("...")` es zu dokumentieren, *warum* eine Operation erfolgreich sein müsste – in Produktivcode bevorzugen die meisten Rustaceans daher `expect()` gegenüber `unwrap()`, um die Ursache eines Panics sofort lokalisieren zu können (§9.2, §9.3).

</details>

### F9.3 `[Multiple Choice]` — Funktionsweise und Regeln des `?`-Operators
Welche Aussagen zum `?`-Operator zur Fehlerpropagierung treffen zu? *(Mehrere Antworten sind richtig)*

- **A)** Trifft `?` auf ein `Err(e)`, ruft es intern `From::from(e)` auf, um den Fehler automatisch in den Fehlertyp des Rückgabetyps der aktuellen Funktion zu konvertieren (sofern eine passende `From`-Implementierung existiert).
- **B)** Der `?`-Operator existiert ausschließlich für `Result<T, E>` und kann niemals auf `Option<T>` angewendet werden.
- **C)** Der `?`-Operator konvertiert in einer Funktion mit Rückgabetyp `Result<T, E>` ein `Option<U>` **nicht** automatisch; man muss z. B. `.ok_or(...)` nutzen, um beide Typen explizit ineinander zu überführen.
- **D)** Die Funktion `main` darf in Rust niemals ein `Result` zurückgeben, weshalb `?` in `main` grundsätzlich verboten ist.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antworten:** **A, C**

**Erklärung:** Der `?`-Operator nutzt den `From`-Trait zur automatischen Fehlerkonvertierung (**A**). Er funktioniert sowohl auf `Result<T, E>` als auch auf `Option<T>` (daher ist **B** falsch), verlangt aber jeweils einen kompatiblen Rückgabetyp – `Option` und `Result` werden von `?` nicht automatisch gemischt, sondern müssen mit Methoden wie `.ok_or(...)` oder `.ok()` umgewandelt werden (**C**). Zudem darf `main` z. B. `Result<(), Box<dyn std::error::Error>>` zurückgeben, sodass `?` auch direkt in `main` erlaubt ist (**D** ist falsch, §9.2).

</details>

### F9.4 `[Kompiliert das?]` — Der `?`-Operator auf `Option<T>`
Kompiliert das folgende Programm, und falls ja, was gibt es aus?

```rust
fn last_char_of_first_line(text: &str) -> Option<char> {
    text.lines().next()?.chars().last()
}

fn main() {
    println!("{:?}", last_char_of_first_line("\nhi"));
}
```

- **A)** Kompiliert und gibt `Some('i')` aus.
- **B)** Kompiliert und gibt `None` aus, weil die erste Zeile vor `\n` leer (`""`) ist und `.chars().last()` darauf `None` liefert.
- **C)** Kompiliert nicht, weil `?` nicht auf `Option<&str>` angewendet werden darf.
- **D)** Kompiliert, bricht aber zur Laufzeit mit einem `panic!` ab, weil die erste Zeile leer ist.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **B**

**Erklärung:** Da `last_char_of_first_line` selbst `Option<char>` zurückgibt, ist der `?`-Operator auf `text.lines().next()` (`Option<&str>`) vollkommen gültig. Bei `"\nhi"` beginnt der String mit einem Zeilenumbruch: Die erste Zeile existiert also, ist aber leer (`Some("")`). Der `?`-Operator packt `""` aus und reicht es an `.chars().last()` weiter, was auf einem leeren String-Slice `None` ergibt (§9.2).

</details>

### F9.5 `[Kompiliert das?]` — Eigene Validierungstypen und Kapselung von Invarianten
Was passiert beim Kompilieren dieses Programms?

```rust
mod game {
    pub struct Guess {
        value: i32,
    }

    impl Guess {
        pub fn new(value: i32) -> Guess {
            if !(1..=100).contains(&value) {
                panic!("Guess muss zwischen 1 und 100 liegen, war {value}.");
            }
            Guess { value }
        }

        pub fn value(&self) -> i32 {
            self.value
        }
    }
}

fn main() {
    let mut g = game::Guess::new(42);
    g.value = 200;
    println!("{}", g.value());
}
```

- **A)** Kompiliert und gibt `200` aus, weil `g` als `mut` deklariert wurde.
- **B)** Kompiliert, löst aber bei `g.value = 200;` zur Laufzeit automatisch den `panic!` aus `Guess::new` aus.
- **C)** Kompiliert nicht, weil das Feld `value` in `game::Guess` privat ist und externer Code die Invariante (`1..=100`) nicht durch direkten Feldzugriff umgehen darf.
- **D)** Kompiliert nicht, weil eine Getter-Methode (`fn value`) nicht denselben Namen wie ein Struct-Feld (`value: i32`) tragen darf.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **C**

**Erklärung:** Genau darin liegt der Sinn eines eigenen Validierungstyps (§9.3): Indem das Feld `value` privat bleibt, zwingt das Modul `game` jeden Aufrufer, `Guess::new` zu verwenden, wo der Vertrag `1..=100` geprüft wird. Der direkte Schreibzugriff `g.value = 200;` scheitert zur Kompilierzeit mit `error[E0616]: field value of struct Guess is private`. Gleichnamige Getter-Methoden (`pub fn value(&self) -> i32`) sind in Rust idiomatisch und problemlos erlaubt.

</details>

### F9.6 `[Bug-Suche / Code-Fix]` — Fehlerpropagierung mit `?` bei mehreren Fehlerquellen
Die folgende Funktion soll eine Portnummer aus der ersten Zeile einer Datei lesen, enthält aber **zwei** Kompilierfehler beim Einsatz des `?`-Operators. Benenne beide Fehler und gib eine korrigierte Fassung an.

```rust
use std::fs;
use std::num::ParseIntError;

fn read_port_from_file(path: &str) -> Result<u16, ParseIntError> {
    let content = fs::read_to_string(path)?;
    let first_line = content.lines().next()?;
    let port: u16 = first_line.trim().parse()?;
    Ok(port)
}
```

<details>
<summary>Lösung anzeigen</summary>

**Gefundene Fehler:**
1. **Inkompatibler Fehlertyp bei `fs::read_to_string(path)?`:** `read_to_string` liefert im Fehlerfall einen `std::io::Error`, der sich nicht per `From` in `ParseIntError` konvertieren lässt. Als gemeinsamer Fehlertyp eignet sich z. B. `Box<dyn std::error::Error>` (oder ein eigener Fehler-Enum, §9.2).
2. **`?` auf `Option` in einer `Result`-Funktion:** `content.lines().next()` gibt `Option<&str>` zurück. In einer Funktion mit `Result`-Rückgabetyp darf `?` nicht direkt auf `Option` angewendet werden; man muss das `Option` zuvor z. B. mit `.ok_or("Datei ist leer")` in ein `Result` umwandeln (§9.2).

**Korrigierter Code:**
```rust
use std::error::Error;
use std::fs;

fn read_port_from_file(path: &str) -> Result<u16, Box<dyn Error>> {
    let content = fs::read_to_string(path)?;
    let first_line = content.lines().next().ok_or("Datei ist leer")?;
    let port: u16 = first_line.trim().parse()?;
    Ok(port)
}
```

</details>

### F9.7 `[Code-Lückentext]` — Gezieltes Reagieren auf Fehlerarten mit `io::ErrorKind`
Ergänze die drei Lücken `/* (1) */`, `/* (2) */` und `/* (3) */`, sodass die Datei geöffnet oder – ausschließlich falls sie noch nicht existiert – neu angelegt wird, während andere I/O-Fehler unverändert zurückgegeben werden:

```rust
use std::fs::File;
use std::io::{self, /* (1) */};

fn open_or_create(path: &str) -> Result<File, io::Error> {
    match File::open(path) {
        Ok(file) => Ok(file),
        Err(error) => match error./* (2) */() {
            ErrorKind::/* (3) */ => File::create(path),
            _ => Err(error),
        },
    }
}
```

<details>
<summary>Lösung anzeigen</summary>

**Lösungen für die Lücken:**
- `/* (1) */`: `ErrorKind`
- `/* (2) */`: `kind`
- `/* (3) */`: `NotFound`

**Erklärung:** `std::io::Error` besitzt die Methode `.kind()`, die einen Wert des Enums `std::io::ErrorKind` liefert. Mit der Variante `ErrorKind::NotFound` lässt sich gezielt der Fall einer fehlenden Datei abfangen, während etwa fehlende Zugriffsrechte (`PermissionDenied`) im `_`-Zweig als `Err(error)` weitergereicht werden (§9.2).

</details>

### F9.8 `[Freitext]` — Wann `panic!` und wann `Result<T, E>`?
Nach welcher Grundregel entscheidet man beim Entwurf einer Funktion in Rust zwischen der Rückgabe von `Result<T, E>` und dem Auslösen eines `panic!`? Nenne je zwei typische Situationen für beide Entscheidungen. *(Antworte in 2–3 eigenen Sätzen.)*

<details>
<summary>Lösung anzeigen</summary>

**Musterantwort:**
`Result<T, E>` ist die gute Standardwahl für alle erwartbaren, potenziell behebbaren Fehlersituationen (z. B. fehlende Datei, ungültige Benutzereingabe oder Netzwerkfehler), weil so der **Aufrufer** selbst entscheiden kann, ob er den Fehler behandelt oder zum Absturz macht. `panic!` setzt man ein, wenn das Programm in einem ungültigen, korrupten Zustand ist oder ein API-Vertrag durch einen Programmierfehler gebrochen wurde – sowie in Beispielen, schnellem Prototyp-Code, Tests oder wenn man statisch sicher weiß, dass ein `Result` niemals `Err` sein kann (z. B. beim Parsen einer fest einprogrammierten gültigen IP-Adresse mit `.expect(...)`).

**Bewertungs-Stichpunkte:**
- `Result<T, E>` als Standard, wenn ein Fehler erwartbar/behebbar ist und der aufrufende Code die Entscheidungsfreiheit behalten soll (insbesondere in Bibliotheks-APIs, §9.3).
- `panic!` bei nicht behebbaren Fehlern, verletzten Invarianten / gebrochenen Funktionsverträgen (Bugs des Aufrufers) oder Sicherheitsrisiken durch ungültigen Zustand (§9.3).
- `unwrap()`/`expect()`/`panic!` sinnvoll in Tests, Beispielen, Prototypen oder wenn der Mensch mehr statische Information als der Compiler hat (§9.3).

</details>

---

## Kapitel 10: Generische Typen, Traits und Lifetimes (*Generic Types, Traits, and Lifetimes*)
> **Buch-Abschnitte:** §10.1 – §10.3 | **Passende Rustlings:** `14_generics`, `15_traits`, `16_lifetimes`

### F10.1 `[Single Choice]` — Monomorphisierung und Performance von Generics
Welche Auswirkung hat der Einsatz generischer Typparameter (`<T>`) auf die Laufzeitgeschwindigkeit eines kompilierten Rust-Programms?

- **A)** Durch **Monomorphisierung** erzeugt der Compiler bereits zur Kompilierzeit spezialisierten Code für jeden konkret genutzten Typ, sodass gegenüber handgeschriebenem typspezifischem Code **keinerlei Laufzeit-Overhead** (*Zero Runtime Cost*) entsteht.
- **B)** Generische Funktionen sind zur Laufzeit langsamer, weil Rust alle generischen Werte automatisch auf dem Heap verpackt (*Boxing*) und Methoden dynamisch über Vtables auflöst.
- **C)** Monomorphisierung funktioniert nur für primitive Zahlentypen; für eigene Structs und Enums sind Laufzeit-Typprüfungen nötig.
- **D)** Generics verlangsamen zwar nicht den Methodenaufruf, verdoppeln aber zur Laufzeit den Stack-Verbrauch jeder generischen Struktur.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **A**

**Erklärung:** Rust setzt Generics mittels *Monomorphisierung* um: Der Compiler analysiert beim Übersetzen alle Stellen, an denen generischer Code aufgerufen wird, und generiert spezifische Definitionen für die tatsächlich eingesetzten konkreten Typen (aus `Option<T>` werden intern z. B. spezialisierte Varianten für `i32` und `f64`). Zur Laufzeit läuft exakt derselbe schnelle Code, als hätte man jede Variante von Hand dupliziert (§10.1).

</details>

### F10.2 `[Single Choice]` — Die Orphan Rule (Kohärenz) bei Traits
Warum verbietet der Rust-Compiler es in deinem eigenen Anwendungs-Crate, den Standard-Trait `std::fmt::Display` direkt für den Standard-Typ `Vec<T>` zu implementieren?

- **A)** Weil `Vec<T>` Daten auf dem Heap verwaltet und Traits nur für Typen mit fester Stack-Größe implementiert werden dürfen.
- **B)** Weil generische Typen wie `Vec<T>` grundsätzlich keine nicht-generischen Traits implementieren können.
- **C)** Wegen der **Orphan Rule** (Kohärenzregel): Man darf einen Trait nur dann für einen Typ implementieren, wenn **mindestens der Trait oder der Typ** lokal im aktuellen Crate definiert ist.
- **D)** Weil `Display` ein versiegelter (*sealed*) Compiler-Trait ist, der außerhalb von `std` überhaupt nicht für eigene Typen implementiert werden darf.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **C**

**Erklärung:** Die *Orphan Rule* ist Teil der Kohärenzeigenschaft von Rust: Weder `Display` noch `Vec<T>` stammen aus deinem lokalen Crate (beide liegen in der Standardbibliothek). Ohne diese Regel könnten zwei unabhängige Crates denselben externen Trait für denselben externen Typ unterschiedlich implementieren, und Rust wüsste nicht, welche Implementierung gelten soll (§10.2).

</details>

### F10.3 `[Multiple Choice]` — Spezialisierte `impl`-Blöcke, `impl Trait`, Blanket Implementations und `'static`
Welche der folgenden Aussagen zu Generics, Traits und Lifetimes sind korrekt? *(Mehrere Antworten sind richtig)*

- **A)** Definiert man Methoden in einem Block `impl Point<f32>` (ohne `<T>` hinter `impl`), stehen diese Methoden ausschließlich Instanzen von `Point<f32>` zur Verfügung und nicht z. B. `Point<i32>`.
- **B)** Eine Funktion mit der Signatur `fn create(flag: bool) -> impl Summary` darf im `if`-Zweig ein `NewsArticle`-Struct und im `else`-Zweig ein anderes `SocialPost`-Struct zurückgeben, solange beide `Summary` implementieren.
- **C)** Eine *Blanket Implementation* (wie `impl<T: Display> ToString for T` in der Standardbibliothek) implementiert einen Trait bedingt für alle Typen, die bestimmte Trait Bounds erfüllen.
- **D)** Alle String-Literale im Quellcode (z. B. `"Hallo"`) besitzen den Typ `&'static str`, da sie direkt in die Binärdatei eingebettet sind und für die gesamte Programmlaufzeit gültig bleiben.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antworten:** **A, C, D**

**Erklärung:** Man kann Methoden sowohl allgemein über `impl<T> Point<T>` als auch gezielt für einen konkreten Typ wie `impl Point<f32>` implementieren (**A**, §10.1). `-> impl Trait` in Rückgabeposition ist jedoch nur erlaubt, wenn die Funktion intern **einen einzigen konkreten Typ** zurückgibt – zwei unterschiedliche Structs in `if`/`else` führen aufgrund der Funktionsweise von `impl Trait` im Compiler zu einem Kompilierfehler (**B** ist falsch, §10.2). Bedingte Trait-Implementierungen für alle Typen `T` mit einem Trait Bound heißen *Blanket Implementations* (**C**, §10.2), und sämtliche String-Literale haben die `'static`-Lifetime (**D**, §10.3).

</details>

### F10.4 `[Kompiliert das?]` — Lifetimes und Überlappung von Gültigkeitsbereichen bei `longest`
Kompiliert dieses Programm, und falls ja, was gibt es aus?

```rust
fn longest<'a>(x: &'a str, y: &'a str) -> &'a str {
    if x.len() > y.len() { x } else { y }
}

fn main() {
    let string1 = String::from("lange Zeichenkette");
    let result;
    {
        let string2 = String::from("xyz");
        result = longest(string1.as_str(), string2.as_str());
    }
    println!("Längster String: {result}");
}
```

- **A)** Kompiliert und gibt `Längster String: lange Zeichenkette` aus, weil `string1` tatsächlich länger als `string2` ist und bis zum Ende von `main` lebt.
- **B)** Kompiliert, stürzt aber am Ende des inneren Blocks zur Laufzeit mit einem `panic!` ab.
- **C)** Kompiliert nicht, weil `let result;` ohne sofortige Initialisierung in Rust syntaktisch verboten ist.
- **D)** Kompiliert nicht, weil die Signatur von `longest` dem Borrow Checker vorschreibt, dass die Rückgabereferenz nur so lange gültig ist wie die **kleinere** der Lifetimes von `x` und `y` (hier `string2`).

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **D**

**Erklärung:** Der Borrow Checker wertet beim Prüfen von `main` ausschließlich die Funktionssignatur `fn longest<'a>(x: &'a str, y: &'a str) -> &'a str` aus, nicht die konkreten Laufzeitlängen der Strings. Für `'a` setzt Rust die **kürzere** Überlappung der Lebensdauern von `string1` und `string2` ein – also den inneren Block. Da `result` außerhalb des inneren Blocks in `println!` noch gelesen wird, lehnt der Compiler den Code mit `error[E0597]: string2 does not live long enough` ab (§10.3).

</details>

### F10.5 `[Bug-Suche / Code-Fix]` — Fehlende Lifetime in einem Struct und fehlender Trait Bound
Der folgende Code enthält **zwei** Kompilierfehler (einen im `struct Excerpt` und einen in `fn largest`). Benenne beide Fehler und gib den korrigierten Code an.

```rust
struct Excerpt {
    part: &str,
}

fn largest<T>(a: T, b: T) -> T {
    if a > b { a } else { b }
}

fn main() {
    let text = String::from("Hallo Rust");
    let e = Excerpt { part: &text[0..5] };
    println!("{}, {}", e.part, largest(10, 20));
}
```

<details>
<summary>Lösung anzeigen</summary>

**Gefundene Fehler:**
1. **Fehlende Lifetime-Annotation im Struct:** Enthält ein Struct eine Referenz (`part: &str`), **muss** jede Referenz mit einem expliziten Lifetime-Parameter versehen werden (`struct Excerpt<'a> { part: &'a str }`), damit keine `Excerpt`-Instanz länger leben kann als die referenzierten Daten (§10.3).
2. **Fehlender Trait Bound `PartialOrd`:** In `largest<T>` wird der Vergleichsoperator `>` auf Werte vom generischen Typ `T` angewendet. Da nicht jeder Typ vergleichbar ist, benötigt `T` den Trait Bound `T: std::cmp::PartialOrd` (kurz `T: PartialOrd`, im Prelude enthalten, §10.2).

**Korrigierter Code:**
```rust
struct Excerpt<'a> {
    part: &'a str,
}

fn largest<T: PartialOrd>(a: T, b: T) -> T {
    if a > b { a } else { b }
}

fn main() {
    let text = String::from("Hallo Rust");
    let e = Excerpt { part: &text[0..5] };
    println!("{}, {}", e.part, largest(10, 20));
}
```

</details>

### F10.6 `[Kompiliert das?]` — Greifen die Lifetime-Elision-Regeln bei Methoden?
Kompiliert das folgende Programm ohne explizite Lifetime-Annotationen an `announce_and_return_part`?

```rust
struct ImportantExcerpt<'a> {
    part: &'a str,
}

impl<'a> ImportantExcerpt<'a> {
    fn announce_and_return_part(&self, announcement: &str) -> &str {
        println!("Achtung: {announcement}");
        self.part
    }
}

fn main() {
    let novel = String::from("Call me Ishmael. Some years ago...");
    let first = novel.split('.').next().unwrap();
    let excerpt = ImportantExcerpt { part: first };
    println!("{}", excerpt.announce_and_return_part("Kapitel 1"));
}
```

- **A)** Kompiliert nicht, weil die Methode zwei Referenz-Parameter (`&self` und `announcement: &str`) besitzt und der Compiler die Rückgabe-Lifetime nicht ableiten kann.
- **B)** Kompiliert und gibt `Achtung: Kapitel 1` sowie `Call me Ishmael` aus, weil die dritte Lifetime-Elision-Regel bei Methoden dem Rückgabetyp automatisch die Lifetime von `&self` zuweist.
- **C)** Kompiliert nicht, weil `announcement` eine eigene Lifetime-Annotation `'b` benötigt, sobald das Struct selbst `'a` verwendet.
- **D)** Kompiliert nicht, weil die dritte Lifetime-Elision-Regel ausschließlich für `&mut self`, nicht für `&self` gilt.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **B**

**Erklärung:** Hier greifen die Lifetime-Elision-Regeln: Nach Regel 1 erhalten `&self` und `announcement` zunächst jeweils eine eigene Input-Lifetime. Da es mehr als eine Input-Lifetime gibt, greift Regel 2 nicht. Weil es sich jedoch um eine Methode mit `&self` (bzw. `&mut self`) handelt, greift **Regel 3** und weist dem Rückgabetyp `&str` automatisch die Lifetime von `&self` zu – der Code kompiliert daher ohne zusätzliche Annotationen (§10.3).

</details>

### F10.7 `[Code-Lückentext]` — Generics, Trait Bounds (`where`) und Lifetimes kombiniert
Ergänze die drei Lücken `/* (1) */`, `/* (2) */` und `/* (3) */`, sodass diese Funktion einen Lifetime-Parameter `'a` und einen generischen Typparameter `T` (eingeschränkt auf `Display` über eine `where`-Klausel) korrekt kombiniert:

```rust
use std::fmt::Display;

fn longest_with_an_announcement</* (1) */, T>(
    x: &'a str,
    y: &'a str,
    ann: T,
) -> /* (2) */
/* (3) */
    T: Display,
{
    println!("Ankündigung: {ann}");
    if x.len() > y.len() { x } else { y }
}
```

<details>
<summary>Lösung anzeigen</summary>

**Lösungen für die Lücken:**
- `/* (1) */`: `'a`
- `/* (2) */`: `&'a str`
- `/* (3) */`: `where`

**Erklärung:** Lifetime-Parameter sind ebenfalls eine Art von Generics und werden gemeinsam mit Typparametern in den spitzen Klammern nach dem Funktionsnamen deklariert – Lifetimes stehen dabei vor Typparametern (`<'a, T>`). Da `x` und `y` beide zurückgegeben werden können, trägt auch der Rückgabetyp `&'a str`. Die `where`-Klausel vor dem Funktionsrumpf hält die Signatur bei Trait Bounds übersichtlich (§10.2, §10.3).

</details>

### F10.8 `[Freitext]` — Zweck von Lifetimes und die drei Lifetime-Elision-Regeln
Verändern Lifetime-Annotationen in Rust, wie lange ein Wert tatsächlich im Speicher lebt? Erkläre kurz ihren wahren Zweck und nenne die **drei Lifetime-Elision-Regeln**, mit denen der Compiler Lifetimes in Funktionssignaturen automatisch ableitet. *(Antworte in 2–4 eigenen Sätzen.)*

<details>
<summary>Lösung anzeigen</summary>

**Musterantwort:**
Lifetime-Annotationen verändern die tatsächliche Lebensdauer eines Wertes **nicht**, sondern beschreiben lediglich die Beziehungen zwischen den Lebensdauern mehrerer Referenzen, damit der Borrow Checker *Dangling References* ausschließen kann. Bei der Lifetime-Elision wendet der Compiler drei Regeln an: (1) Jeder Referenz-Parameter erhält eine eigene Input-Lifetime; (2) gibt es genau einen Input-Lifetime-Parameter, erhalten alle Output-Referenzen diese Lifetime; (3) ist bei Methoden einer der Parameter `&self` oder `&mut self`, erhalten alle Output-Referenzen die Lifetime von `self`.

**Bewertungs-Stichpunkte:**
- Lifetimes ändern die Laufzeit-Lebensdauer von Werten **nicht**, sondern verknüpfen die Gültigkeitsbereiche von Ein- und Ausgabereferenzen für die statische Prüfung durch den Borrow Checker (§10.3).
- **Regel 1 (Input-Lifetimes):** Jeder Parameter, der eine Referenz ist, bekommt seinen eigenen Lifetime-Parameter (§10.3).
- **Regel 2 (Einzelne Input-Lifetime):** Existiert genau ein Input-Lifetime-Parameter, wird diese Lifetime allen Output-Lifetime-Parametern zugewiesen (§10.3).
- **Regel 3 (Methoden mit `self`):** Gibt es mehrere Input-Lifetimes, aber einer davon ist `&self` oder `&mut self`, wird die Lifetime von `self` allen Output-Lifetime-Parametern zugewiesen (§10.3).

</details>

---

## Kapitel 11: Automatisierte Tests schreiben (*Writing Automated Tests*)
> **Buch-Abschnitte:** §11.1 – §11.3 | **Passende Rustlings:** `17_tests`

### F11.1 `[Single Choice]` — Benötigte Traits für `assert_eq!` und `assert_ne!`
Welche beiden Traits muss ein eigener Datentyp (`struct` oder `enum`) implementieren bzw. per `#[derive(...)]` ableiten, damit Instanzen davon mit `assert_eq!(left, right)` und `assert_ne!(left, right)` geprüft werden können?

- **A)** `Eq` und `Display`
- **B)** `PartialEq` und `Debug`
- **C)** `PartialOrd` und `Clone`
- **D)** `Copy` und `Debug`

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **B**

**Erklärung:** `assert_eq!` und `assert_ne!` vergleichen beide Werte auf Gleichheit bzw. Ungleichheit (wofür `PartialEq` benötigt wird) und geben beide Werte im Fehlerfall per Debug-Formatierung `{:?}` auf der Konsole aus (wofür `Debug` erforderlich ist). Da beide Traits ableitbar sind, genügt in der Regel `#[derive(PartialEq, Debug)]` über der Typdefinition (§11.1).

</details>

### F11.2 `[Single Choice]` — Tests nacheinander und mit Konsolenausgabe ausführen
Standardmäßig führt `cargo test` alle Tests parallel in mehreren Threads aus und fängt Ausgaben von `println!` bei bestandenen Tests ab. Mit welchem Befehl führt man die Tests **seriell in einem einzigen Thread** aus und lässt sich **auch für bestandene Tests** die Standardausgabe anzeigen?

- **A)** `cargo test --threads=1 --verbose`
- **B)** `cargo test --serial --show-stdout`
- **C)** `cargo test -- --test-threads=1 --show-output`
- **D)** `cargo test --single-thread -- --nocapture-only-pass`

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **C**

**Erklärung:** `cargo test` unterscheidet zwischen Argumenten für Cargo selbst (vor `--`) und Argumenten, die an die kompilierte Test-Binärdatei weitergereicht werden (hinter `--`). Sowohl `--test-threads=1` (keine parallele Ausführung, z. B. wenn Tests gemeinsame Dateien verändern) als auch `--show-output` (Ausgabe von `println!` auch bei erfolgreichen Tests anzeigen) sind Optionen der Test-Binärdatei und stehen daher hinter `--` (§11.2).

</details>

### F11.3 `[Multiple Choice]` — Namensfilter, `#[ignore]` und Integrationstests unter `tests/`
Welche Aussagen über die Ausführung und Organisation von Tests in Rust treffen zu? *(Mehrere Antworten sind richtig)*

- **A)** Übergibt man einen Namensteil wie `cargo test add`, führt Cargo alle nicht ignorierten Tests aus, deren Funktions- oder Modulname `add` enthält.
- **B)** Mit `#[ignore]` versehene zeitaufwendige Tests werden bei einem normalen `cargo test` übersprungen und können gezielt mit `cargo test -- --ignored` ausgeführt werden.
- **C)** Integrationstests im Ordner `tests/` können Funktionen aus einem reinen Binary-Crate (`src/main.rs` ohne `src/lib.rs`) direkt per `use` importieren und testen.
- **D)** Legt man gemeinsame Hilfsfunktionen für Integrationstests als `tests/common.rs` an, erkennt Cargo am Dateinamen `common`, dass diese Datei keine eigene Test-Suite ist, und blendet sie in der Testausgabe aus.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antworten:** **A, B**

**Erklärung:** `cargo test <filter>` filtert nach Teilstrings im gesamten Testpfad inkl. Modulnamen (**A**), und `#[ignore]` überspringt langsame Tests bis zum Aufruf mit `-- --ignored` oder `-- --include-ignored` (**B**, §11.2). Hingegen können nur Library-Crates (`src/lib.rs`) Funktionen für externe Crates exportieren – reine Binary-Crates (`src/main.rs`) lassen sich aus `tests/` **nicht** per `use` einbinden (**C** ist falsch, §11.3). Außerdem kompiliert Cargo **jede** Top-Level-Datei `tests/*.rs` als eigenes Test-Crate; für geteilte Helfer ohne eigenen Abschnitt im Test-Report nutzt man deshalb die Unterordner-Konvention `tests/common/mod.rs` statt `tests/common.rs` (**D** ist falsch, §11.3).

</details>

### F11.4 `[Kompiliert das?]` — Kombination aus `#[should_panic]` und `Result<T, E>`
Was passiert, wenn man diesen Test mit `cargo test` kompiliert und ausführt?

```rust
#[cfg(test)]
mod tests {
    #[test]
    #[should_panic]
    fn fails_with_result() -> Result<(), String> {
        Err(String::from("Fehler aufgetreten!"))
    }
}
```

- **A)** Kompiliert und der Test besteht, weil die Rückgabe von `Err(...)` die Erwartung von `#[should_panic]` erfüllt.
- **B)** Kompiliert, aber der Test schlägt zur Laufzeit fehl, weil `Err(...)` keinen echten `panic!` auslöst.
- **C)** Kompiliert nicht, weil Funktionen mit `#[test]` grundsätzlich keinen Rückgabetyp haben dürfen.
- **D)** Kompiliert nicht, weil `#[should_panic]` nicht auf Testfunktionen verwendet werden darf, die `Result<T, E>` zurückgeben (solche Funktionen müssen `()` zurückgeben).

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **D**

**Erklärung:** Testfunktionen dürfen zwar `Result<T, E>` zurückgeben (sodass man darin bequem den `?`-Operator verwenden kann), aber Rust verbietet explizit die Kombination mit `#[should_panic]` zur Kompilierzeit (`error: functions using #[should_panic] must return ()`). Um in einem `Result`-basierten Test zu prüfen, dass eine Operation fehlschlägt, lässt man `#[should_panic]` weg und prüft stattdessen mit `assert!(value.is_err())` (§11.1).

</details>

### F11.5 `[Kompiliert das?]` — Zugriff auf private Funktionen in Unit-Tests
Kompiliert dieser Unit-Test bei `cargo test`, obwohl `internal_adder` **nicht** mit `pub` markiert ist?

```rust
fn internal_adder(a: i32, b: i32) -> i32 {
    a + b
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_private_fn() {
        assert_eq!(internal_adder(2, 2), 4);
    }
}
```

- **A)** Ja, der Code kompiliert und der Test besteht, weil `tests` ein normales Kindmodul ist und Kindmodule in Rust auch auf private Elemente ihrer Elternmodule zugreifen dürfen.
- **B)** Nein, der Compiler bricht ab, weil `internal_adder` nicht als `pub fn` deklariert ist.
- **C)** Nein, weil der Glob-Import `use super::*;` ausschließlich öffentliche (`pub`) Symbole des Elternmoduls importiert.
- **D)** Der Code kompiliert nur bei `cargo build`, schlägt aber bei `cargo test` fehl, weil `#[cfg(test)]` eine separate Crate-Grenze erzeugt.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **A**

**Erklärung:** In Rust erlaubt es das Modulsystem ausdrücklich, private Funktionen direkt in Unit-Tests zu prüfen: Da `mod tests` ein inneres Kindmodul derselben Datei ist, gelten die normalen Sichtbarkeitsregeln aus Kapitel 7, wonach Kindmodule auf alle (auch privaten!) Elemente ihrer Vorfahren zugreifen können und `use super::*;` diese in den Scope des Testmoduls holt (§11.3).

</details>

### F11.6 `[Bug-Suche / Code-Fix]` — Fehlerhafter Unit-Test mit eigenem Struct und `Result`-Rückgabe
Der folgende Testcode kompiliert aus **zwei** Gründen nicht. Benenne beide Fehler und gib den korrigierten Code an.

```rust
struct Ticket {
    id: u32,
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::num::ParseIntError;

    #[test]
    fn parse_ticket() -> Result<(), ParseIntError> {
        let id: u32 = "42".parse()?;
        assert_eq!(Ticket { id }, Ticket { id: 42 });
    }
}
```

<details>
<summary>Lösung anzeigen</summary>

**Gefundene Fehler:**
1. **Fehlende Trait-Implementierungen auf `Ticket`:** `assert_eq!` benötigt sowohl `PartialEq` (für den Vergleich `==`) als auch `Debug` (für die formatierte Fehlerausgabe bei Ungleichheit). Auf `Ticket` fehlt `#[derive(PartialEq, Debug)]` (§11.1).
2. **Fehlender Rückgabewert `Ok(())`:** Da `parse_ticket` den Rückgabetyp `Result<(), ParseIntError>` deklariert (um `?` nutzen zu können), darf die Funktion nicht mit `;` (also `()`) enden, sondern muss im Erfolgsfall `Ok(())` zurückgeben (§11.1).

**Korrigierter Code:**
```rust
#[derive(PartialEq, Debug)]
struct Ticket {
    id: u32,
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::num::ParseIntError;

    #[test]
    fn parse_ticket() -> Result<(), ParseIntError> {
        let id: u32 = "42".parse()?;
        assert_eq!(Ticket { id }, Ticket { id: 42 });
        Ok(())
    }
}
```

</details>

### F11.7 `[Code-Lückentext]` — Bedingte Kompilierung von Unit-Tests und spezifische Panic-Prüfung
Fülle die drei Lücken `/* (1) */`, `/* (2) */` und `/* (3) */` so aus, dass das Modul `tests` nur bei `cargo test` mitkompiliert wird, alle Elemente des Elternmoduls importiert und prüft, dass `divide(10, 0)` mit dem erwarteten Textbestandteil panickt:

```rust
pub fn divide(a: i32, b: i32) -> i32 {
    if b == 0 {
        panic!("Division durch null ist nicht erlaubt");
    }
    a / b
}

#[/* (1) */]
mod tests {
    use /* (2) */;

    #[test]
    #[/* (3) */(expected = "Division durch null")]
    fn divide_by_zero_panics() {
        divide(10, 0);
    }
}
```

<details>
<summary>Lösung anzeigen</summary>

**Lösungen für die Lücken:**
- `/* (1) */`: `cfg(test)`
- `/* (2) */`: `super::*` (alternativ `super::divide`)
- `/* (3) */`: `should_panic`

**Erklärung:** `#[cfg(test)]` weist den Compiler an, das Testmodul nur bei `cargo test` (und nicht bei `cargo build`) zu übersetzen und einzubinden (§11.3). `use super::*;` macht die Items des umgebenden Moduls im `tests`-Modul sichtbar. `#[should_panic(expected = "Division durch null")]` stellt sicher, dass der Test nicht wegen irgendeines beliebigen Panics besteht, sondern die Panic-Nachricht den angegebenen Teilstring enthält (§11.1).

</details>

### F11.8 `[Freitext]` — Unit-Tests vs. Integrationstests und die Rolle von `src/lib.rs`
Worin unterscheiden sich **Unit-Tests** und **Integrationstests** in Rust hinsichtlich Ablageort, Kompilierung und Zugriff auf private Funktionen – und warum lagert man in Rust-Projekten die Hauptlogik oft in `src/lib.rs` aus, während `src/main.rs` nur minimal bleibt? *(Antworte in 2–4 eigenen Sätzen.)*

<details>
<summary>Lösung anzeigen</summary>

**Musterantwort:**
Unit-Tests stehen zusammen mit dem getesteten Code direkt in den Dateien unter `src/` (in einem `#[cfg(test)] mod tests`-Modul), werden als Teil desselben Crates kompiliert und testen einzelne Einheiten isoliert – inklusive **privater** Funktionen. Integrationstests liegen dagegen in einem separaten Ordner `tests/` neben `src/`, werden jeweils als **eigenständiges externes Crate** kompiliert und können die Bibliothek genau wie externe Nutzer ausschließlich über ihre **öffentliche (`pub`) API** aufrufen. Da reine Binary-Crates (`src/main.rs`) nicht in Integrationstests importiert werden können, legt man die eigentliche Logik in `src/lib.rs` ab (wo sie per Integrationstest prüfbar ist) und belässt in `src/main.rs` nur einen dünnen Aufruf-Wrapper.

**Bewertungs-Stichpunkte:**
- **Unit-Tests:** Gleiche Datei unter `src/` (`#[cfg(test)] mod tests`), Teil desselben Crates, Zugriff auch auf private Funktionen (§11.3).
- **Integrationstests:** Eigener Top-Level-Ordner `tests/`, jede Datei wird als separates Crate kompiliert, testet das Zusammenspiel ausschließlich über die öffentliche (`pub`) API (§11.3).
- **Grund für `src/lib.rs` + dünne `src/main.rs`:** Integrationstests unter `tests/` können nur ein Library-Crate (`src/lib.rs`) per `use` einbinden, nicht aber Funktionen aus `src/main.rs` (§11.3).

</details>

---

## Kapitel 12: Ein I/O-Projekt: Kommandozeilenprogramm (*An I/O Project: Building a Command Line Program*)
> **Buch-Abschnitte:** §12.1 – §12.6 | **Passende Rustlings:** `–`

### F12.1 `[Single Choice]` — Kommandozeilenargumente mit `std::env::args()`
Was steht nach `let args: Vec<String> = std::env::args().collect();` im ersten Element `args[0]`, und wie verhält sich `std::env::args()`, falls eines der übergebenen Argumente ungültiges Unicode enthält?

- **A)** `args[0]` enthält das erste vom Benutzer übergebene Argument; ungültiges Unicode wird stillschweigend durch das Unicode-Ersatzzeichen (`U+FFFD`) ersetzt.
- **B)** `args[0]` enthält den Namen bzw. Pfad der ausgeführten Binärdatei; enthält ein Argument ungültiges Unicode, bricht `std::env::args()` mit `panic!` ab (für `OsString`-Werte ohne Panic nutzt man `std::env::args_os()`).
- **C)** `args[0]` enthält das aktuelle Arbeitsverzeichnis; bei ungültigem Unicode gibt `std::env::args()` ein `Err(VarError)` zurück.
- **D)** `args[0]` enthält den Crate-Namen aus `Cargo.toml`; ungültige Unicode-Argumente werden vom Iterator automatisch übersprungen.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **B**

**Erklärung:** Wie in C und vielen anderen Sprachen belegt der Name/Pfad des aufgerufenen Programms den Index `args[0]`, sodass eigentliche Benutzerargumente erst ab `args[1]` beginnen (§12.1). Da `String` in Rust gültiges UTF-8 garantiert, löst `env::args()` bei ungültigem Unicode einen `panic!` aus; wer beliebige Betriebssystem-Strings verarbeiten muss, greift stattdessen auf `env::args_os()` zurück, das `OsString`-Werte liefert (§12.1).

</details>

### F12.2 `[Single Choice]` — `println!` vs. `eprintln!` bei Ausgabeumleitung
Ein Kommandozeilenprogramm gibt reguläre Suchtreffer mit `println!` und Fehlermeldungen mit `eprintln!` aus. Was passiert, wenn es mit `cargo run -- needle nicht_vorhanden.txt > output.txt` aufgerufen wird und die Datei fehlt?

- **A)** Sowohl Treffer als auch Fehlermeldungen werden in `output.txt` geschrieben; im Terminal erscheint nichts.
- **B)** `eprintln!` bricht das Programm automatisch mit Exit-Code `1` ab, noch bevor die Shell `output.txt` anlegt.
- **C)** Die Fehlermeldung landet sowohl in `output.txt` als auch als Kopie im Terminal.
- **D)** Die Fehlermeldung erscheint im Terminal (auf `stderr`), während `output.txt` leer bleibt bzw. keine Fehlermeldungen enthält, da `>` standardmäßig nur `stdout` umleitet.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **D**

**Erklärung:** Die Umleitung `> output.txt` leitet in gängigen Shells den Standardausgabestrom (`stdout`, bedient durch `println!`) in die Datei um, lässt den Standardfehlerstrom (`stderr`, bedient durch `eprintln!`) jedoch auf dem Terminal sichtbar (§12.6). Dadurch werden Ergebnisdateien nicht mit Fehlermeldungen verschmutzt, und der Benutzer sieht Fehler sofort auf dem Bildschirm.

</details>

### F12.3 `[Multiple Choice]` — Separation of Concerns & Fehlerbehandlung in `minigrep`
Welche Aussagen zur Strukturierung und Fehlerbehandlung eines Rust-Binärprojekts entsprechen den Leitlinien aus Kapitel 12? *(Mehrere Antworten sind richtig)*

- **A)** `main.rs` sollte schlank bleiben (Argumente einlesen, Konfiguration erstellen, `run` aufrufen, Fehler behandeln), während die eigentliche Fachlogik in `lib.rs` liegt und dort direkt mit automatisierten Tests geprüft werden kann.
- **B)** `std::fs::read_to_string(path)` öffnet die angegebene Datei, liest ihren gesamten Inhalt in einen `String` und gibt ein `io::Result<String>` zurück.
- **C)** Ein Konstruktor, der bei fehlenden Argumenten ein `Result<Config, &'static str>` zurückgibt, sollte idiomatisch `Config::new` heißen, da Rust-Entwickler von `new` stets ein `Result` erwarten.
- **D)** `std::process::exit(1)` beendet den Prozess sofort mit einem Fehler-Statuscode, ohne den für Endanwender unübersichtlichen Stack-Unwinding-Backtrace und die `panicked at ...`-Meldung von `panic!` auszugeben.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antworten:** **A, B, D**

**Erklärung:** Da `fn main()` nicht direkt aus Integrationstests aufgerufen werden kann, lagert man testbare Programmlogik nach `src/lib.rs` aus und hält `main.rs` so kompakt, dass man ihre Korrektheit durch bloßes Lesen prüfen kann (§12.3). `fs::read_to_string` kapselt Öffnen und Einlesen bequem in einem Aufruf (§12.2), und `process::exit(1)` sorgt für benutzerfreundliche CLI-Fehlerausgaben (§12.3). Aussage **C** ist falsch: Von Funktionen namens `new` erwarten Rust-Programmierer in der Regel, dass sie nicht fehlschlagen – deshalb benennt das Buch den Konstruktor bewusst in `Config::build` um (§12.3).

</details>

### F12.4 `[Multiple Choice]` — Test-Driven Development (TDD) und Umgebungsvariablen
Welche Aussagen zu TDD und der Groß-/Kleinschreibungs-Option über Umgebungsvariablen in `minigrep` treffen zu? *(Mehrere Antworten sind richtig)*

- **A)** Im TDD-Zyklus schreibt man zuerst einen fehlschlagenden Test und prüft, dass er kompiliert und genau aus dem erwarteten Grund fehlschlägt, bevor man den Produktionscode implementiert.
- **B)** `env::var("IGNORE_CASE").is_ok()` ergibt `true`, sobald die Umgebungsvariable `IGNORE_CASE` überhaupt gesetzt ist – selbst wenn ihr Wert `"0"` oder `"false"` lautet.
- **C)** `env::var("IGNORE_CASE")` gibt direkt einen `bool` zurück (`true` falls gesetzt, `false` falls nicht gesetzt).
- **D)** `query.to_lowercase()` gibt einen geborgten String-Slice `&str` auf den Originaltext zurück, ohne neuen Speicher zu allokieren.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antworten:** **A, B**

**Erklärung:** TDD folgt dem Zyklus *Red → Green → Refactor*: Test schreiben und scheitern sehen, minimalen Code zum Bestehen schreiben, anschließend aufräumen (§12.4). `env::var("IGNORE_CASE")` liefert ein `Result<String, VarError>` (daher ist **C** falsch); prüft man lediglich `.is_ok()`, zählt nur, *ob* die Variable gesetzt ist, nicht welchen Wert sie hat (§12.5). Aussage **D** ist falsch, weil `to_lowercase()` neue UTF-8-Zeichen erzeugt und daher einen eigenen `String` statt eines `&str`-Slices zurückgibt (§12.5).

</details>

### F12.5 `[Kompiliert das?]` — Lifetimes in der Signatur von `search`
Was passiert beim Kompilieren und Ausführen des folgenden Programms?

```rust
pub fn search<'a>(query: &'a str, contents: &str) -> Vec<&'a str> {
    let mut results = Vec::new();
    for line in contents.lines() {
        if line.contains(query) {
            results.push(line);
        }
    }
    results
}

fn main() {
    let text = "Rust:\nsafe, fast, productive.";
    println!("{:?}", search("fast", text));
}
```

- **A)** Kompiliert und gibt `["safe, fast, productive."]` aus.
- **B)** Kompiliert, gibt aber `[]` aus, weil `contents.lines()` den Zeilenumbruch `\n` am Ende jeder Zeile beibehält.
- **C)** Kompiliert **nicht**, weil die zurückgegebenen Slices (`line`) aus `contents` stammen, der Lifetime-Parameter `'a` des Rückgabewerts in der Signatur aber an `query` statt an `contents` gebunden ist.
- **D)** Kompiliert **nicht**, weil `Vec::new()` innerhalb einer Funktion mit expliziten Lifetimes eine Typannotation `Vec::<&'a str>::new()` erzwingt.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **C**

**Erklärung:** Der Compiler bricht mit `error[E0621]: explicit lifetime required in the type of contents` ab. Die in `results` gespeicherten Zeilen-Slices referenzieren Speicher aus `contents`, nicht aus `query`. Daher muss die Signatur zwingend `pub fn search<'a>(query: &str, contents: &'a str) -> Vec<&'a str>` lauten (§12.4).

</details>

### F12.6 `[Bug-Suche / Code-Fix]` — Fehlerpropagierung mit `?` in `run`
Die folgende `run`-Funktion soll Dateifehler flexibel mit dem `?`-Operator nach oben weiterreichen, kompiliert aber nicht:

```rust
use std::error::Error;
use std::fs;

struct Config {
    file_path: String,
}

fn run(config: Config) -> Result<(), &'static str> {
    let contents = fs::read_to_string(config.file_path)?;
    println!("Text:\n{contents}");
    Ok(())
}
```

**Aufgabe:** Benenne den Kompilierfehler und gib die korrigierte, idiomatische Funktionssignatur von `run` aus Kapitel 12 an.

<details>
<summary>Lösung anzeigen</summary>

**Fehlerursache:** `fs::read_to_string` gibt bei einem Fehler einen `std::io::Error` zurück. Der `?`-Operator versucht diesen Fehler über das `From`-Trait in den deklarierten Fehlertyp `&'static str` zu konvertieren, wofür keine Implementierung existiert (`error[E0277]: '?' couldn't convert the error to '&str'`).

**Korrigierter Code:** Als Fehlertyp wird das Trait-Objekt `Box<dyn Error>` verwendet, in das sich jeder Standard-Fehlertyp per `?` umwandeln lässt (§12.3):

```rust
use std::error::Error;
use std::fs;

struct Config {
    file_path: String,
}

fn run(config: Config) -> Result<(), Box<dyn Error>> {
    let contents = fs::read_to_string(config.file_path)?;
    println!("Text:\n{contents}");
    Ok(())
}
```

</details>

### F12.7 `[Code-Lückentext]` — `Config::build` und Fehlerbehandlung ohne Panic
Ergänze die vier Lücken `/* (1) */` bis `/* (4) */`, sodass `Config::build` die Argumentanzahl prüft und `main` bei einem Fehler sauber mit Statuscode `1` abbricht:

```rust
use std::env;
use std::process;

struct Config {
    query: String,
    file_path: String,
}

impl Config {
    fn build(args: &[String]) -> /* (1) */<Config, &'static str> {
        if args.len() < 3 {
            return /* (2) */("not enough arguments");
        }
        Ok(Config {
            query: args[1].clone(),
            file_path: args[2].clone(),
        })
    }
}

fn main() {
    let args: Vec<String> = env::args().collect();
    let _config = Config::build(&args)./* (3) */(|err| {
        eprintln!("Problem parsing arguments: {err}");
        process::/* (4) */(1);
    });
}
```

<details>
<summary>Lösung anzeigen</summary>

**Lösungen für die Lücken:**
- `/* (1) */`: `Result`
- `/* (2) */`: `Err`
- `/* (3) */`: `unwrap_or_else`
- `/* (4) */`: `exit`

**Erklärung:** `Config::build` liefert ein `Result<Config, &'static str>` zurück. Mit `unwrap_or_else` lässt sich im `Err`-Fall eine Closure ausführen, die die Fehlermeldung per `eprintln!` auf `stderr` schreibt und das Programm sofort per `process::exit(1)` beendet (§12.3, §12.6).

</details>

### F12.8 `[Freitext]` — Warum hängt `'a` an `contents` und nicht an `query`?
Erkläre in 1–2 eigenen Sätzen, warum in der Signatur `pub fn search<'a>(query: &str, contents: &'a str) -> Vec<&'a str>` nur `contents` (und nicht `query`) denselben Lifetime-Parameter `'a` wie der Rückgabevektor trägt.

<details>
<summary>Lösung anzeigen</summary>

**Musterantwort:**
Lifetime-Parameter verknüpfen die Lebensdauer von Funktionsparametern mit der Lebensdauer zurückgegebener Referenzen. Da der zurückgegebene Vektor String-Slices enthält, die direkt auf Zeilen innerhalb von `contents` verweisen (`query` wird nur während des Vergleichs gelesen), müssen die Treffer genau so lange gültig bleiben wie `contents` – unabhängig davon, wann `query` ungültig wird (§12.4).

**Stichpunkte für die Bewertung:**
- Die zurückgegebenen `&str`-Slices zeigen auf Daten aus `contents` (nicht aus `query`).
- `query` wird nur zum Suchen innerhalb der Funktion benötigt; nach Rückgabe verweist nichts im Ergebnis auf `query`.
- Daher muss der Borrow-Checker nur sicherstellen, dass `contents` mindestens so lange lebt wie das `Vec<&'a str>`-Ergebnis.

</details>

---

## Kapitel 13: Funktionale Sprachfeatures: Iteratoren und Closures (*Functional Language Features: Iterators and Closures*)
> **Buch-Abschnitte:** §13.1 – §13.4 | **Passende Rustlings:** `18_iterators`

### F13.1 `[Single Choice]` — Die Closure-Traits `FnOnce`, `FnMut` und `Fn`
Welche Aussage über die Implementierung der drei `Fn`-Traits durch Closures in Rust ist korrekt?

- **A)** **Jede** Closure implementiert mindestens `FnOnce`; bewegt sie keine erfassten Werte aus ihrem Body heraus, implementiert sie zusätzlich `FnMut`, und verändert sie erfasste Werte auch nicht, implementiert sie darüber hinaus `Fn`.
- **B)** Sobald eine Closure mit dem Schlüsselwort `move` definiert wird, implementiert sie ausschließlich `FnOnce` und niemals `FnMut` oder `Fn`.
- **C)** Jede Closure implementiert `Fn`, aber nur Closures ohne Parameter implementieren `FnOnce`.
- **D)** `FnOnce` ist ein Subtrait von `Fn`, sodass ein Trait-Bound `T: FnOnce()` strenger ist als `T: Fn()`.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **A**

**Erklärung:** Da jede Closure zumindest ein einziges Mal aufgerufen werden kann, implementieren **alle** Closures `FnOnce` (§13.1). Ob eine Closure darüber hinaus `FnMut` und `Fn` implementiert, richtet sich danach, *was der Body mit den erfassten Werten tut* (Herausbewegen vs. Mutieren vs. nur Lesen) – **nicht** danach, ob `move` vor der Closure steht! Eine `move`-Closure, die ihren per Move übernommenen Wert im Body nur liest, implementiert weiterhin alle drei Traits (`FnOnce`, `FnMut` und `Fn`) (§13.1).

</details>

### F13.2 `[Single Choice]` — Iteratoren als *Zero-Cost Abstraction*
Was ist damit gemeint, dass Iteratoren und Closures in Rust eine *Zero-Cost Abstraction* darstellen?

- **A)** Iterator-Ketten speichern nach jedem Adapter (`map`, `filter`) eine Kopie der Daten in einem vorallokierten Cache, sodass keine erneuten Berechnungen nötig sind.
- **B)** High-Level-Iteratorketten werden vom Compiler (z. B. durch Inlining, Wegoptimieren von Bounds-Checks und Loop-Unrolling) zu Maschinencode übersetzt, der keinen zusätzlichen Laufzeit-Overhead gegenüber einer handgeschriebenen Low-Level-Schleife verursacht.
- **C)** Alle Iteratoren werden bereits zur Kompilierzeit vollständig ausgewertet, sodass zur Laufzeit keine Schleife mehr ausgeführt wird.
- **D)** Iteratoren belegen zur Laufzeit null Bytes auf dem Stack, da ihr Zustand ausschließlich in CPU-Flags abgelegt wird.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **B**

**Erklärung:** Gemäß Bjarne Stroustrups Prinzip kosten ungenutzte Features nichts, und genutzte Abstraktionen lassen sich handgeschrieben nicht besser implementieren: `rustc` und LLVM optimieren verschachtelte Adapter und Closures zu extrem kompaktem Maschinencode herunter, der genauso schnell (oder durch entfallende Array-Bounds-Checks sogar schneller) läuft als manuelle `for`-Schleifen (§13.4).

</details>

### F13.3 `[Multiple Choice]` — Das `Iterator`-Trait, `iter()`-Methoden und Laziness
Welche Aussagen über Iteratoren in Rust sind zutreffend? *(Mehrere Antworten sind richtig)*

- **A)** Das `Iterator`-Trait besitzt einen assoziierten Typ `type Item;` und verlangt von Implementierern im Kern nur die Methode `fn next(&mut self) -> Option<Self::Item>`.
- **B)** Ruft man `.next()` direkt auf einer Iterator-Variablen auf, muss diese als `mut` deklariert sein, da jeder Aufruf den internen Fortschrittszustand des Iterators verändert.
- **C)** Auf einem Vektor `Vec<T>` liefert `.iter()` unveränderliche Referenzen (`&T`), `.iter_mut()` veränderliche Referenzen (`&mut T`) und `.into_iter()` übernimmt Ownership des Vektors und produziert besessene Werte (`T`).
- **D)** Eine Anweisung wie `v.iter().map(|x| x + 1);` ohne abschließenden Consuming Adapter berechnet sofort alle inkrementierten Werte und verwirft sie anschließend.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antworten:** **A, B, C**

**Erklärung:** `next(&mut self)` nimmt eine veränderliche Referenz auf den Iterator entgegen und gibt `Some(item)` bzw. am Ende `None` zurück (§13.2). Die drei Methoden `.iter()`, `.iter_mut()` und `.into_iter()` spiegeln exakt Rusts drei Zugriffsformen (`&T`, `&mut T`, `T`) wider (§13.2). Aussage **D** ist falsch: Iteratoren in Rust sind *lazy* (träge) – `v.iter().map(|x| x + 1);` erzeugt lediglich eine unbenutzte `Map`-Struktur (inklusive Compiler-Warnung) und führt die Closure kein einziges Mal aus (§13.2).

</details>

### F13.4 `[Kompiliert das?]` — Typinferenz bei Closures
Was passiert beim Kompilieren und Ausführen des folgenden Codes?

```rust
fn main() {
    let id = |x| x;
    let s = id(String::from("hello"));
    let n = id(42);
    println!("{s}, {n}");
}
```

- **A)** Kompiliert und gibt `hello, 42` aus, weil Closures ohne explizite Typannotation automatisch generisch über alle Typen sind.
- **B)** Kompiliert **nicht**, weil Closures in Rust grundsätzlich explizite Typannotationen für ihre Parameter verlangen.
- **C)** Kompiliert **nicht**, weil der Compiler den Parameter- und Rückgabetyp von `id` beim ersten Aufruf dauerhaft auf `String` festlegt und der zweite Aufruf mit `42` daher einen Typfehler (`mismatched types`) erzeugt.
- **D)** Kompiliert, löst aber beim zweiten Aufruf `id(42)` zur Laufzeit einen `panic!` aus.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **C**

**Erklärung:** Anders als Funktionen kommen Closures meist ohne Typannotationen aus, sind aber **nicht** implizit polymorph: Beim ersten Aufruf `id(String::from("hello"))` leitet der Compiler den konkreten Typ `fn(String) -> String` her und friert ihn für `id` ein (§13.1). Der nachfolgende Aufruf `id(42)` scheitert zur Kompilierzeit mit `error[E0308]: mismatched types (expected String, found integer)`.

</details>

### F13.5 `[Kompiliert das?]` — Veränderliches Erfassen (`&mut`) durch eine Closure
Was passiert beim Kompilieren und Ausführen dieses Programms?

```rust
fn main() {
    let mut list = vec![1, 2, 3];
    let mut borrows_mutably = || list.push(7);

    println!("Vorher: {list:?}");
    borrows_mutably();
    println!("Nachher: {list:?}");
}
```

- **A)** Kompiliert und gibt `Vorher: [1, 2, 3]` gefolgt von `Nachher: [1, 2, 3, 7]` aus.
- **B)** Kompiliert und gibt zweimal `[1, 2, 3, 7]` aus, weil `list.push(7)` bereits bei der Definition der Closure ausgeführt wird.
- **C)** Kompiliert **nicht**, weil eine Closure niemals eine äußere Variable verändern darf, ohne `move` zu verwenden.
- **D)** Kompiliert **nicht**, weil `borrows_mutably` bereits ab ihrer Definition eine veränderliche Referenz (`&mut list`) hält, bis sie aufgerufen wurde – das erste `println!` darf `list` dazwischen nicht unveränderlich borgen.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **D**

**Erklärung:** Da der Body der Closure `list.push(7)` aufruft, erfasst `borrows_mutably` schon zum Zeitpunkt der **Definition** eine exklusive veränderliche Referenz `&mut list`. Diese Ausleihe endet erst nach dem letzten Aufruf `borrows_mutably()`. Zwischen Definition und Aufruf ist daher kein unveränderlicher Borrow durch `println!("Vorher: {list:?}")` erlaubt (`error[E0502]: cannot borrow 'list' as immutable because it is also borrowed as mutable`), wohl aber *nach* `borrows_mutably()` (§13.1).

</details>

### F13.6 `[Bug-Suche / Code-Fix]` — Die `sort_by_key`-Falle mit `FnMut`
Das folgende Beispiel aus Kapitel 13 versucht mitzuzählen, wie oft `sort_by_key` die übergebene Closure aufruft, kompiliert aber nicht:

```rust
#[derive(Debug)]
struct Rectangle {
    width: u32,
    height: u32,
}

fn main() {
    let mut list = [
        Rectangle { width: 10, height: 1 },
        Rectangle { width: 3, height: 5 },
        Rectangle { width: 7, height: 12 },
    ];

    let mut sort_operations = vec![];
    let value = String::from("closure called");

    list.sort_by_key(|r| {
        sort_operations.push(value);
        r.width
    });
    println!("{list:#?}");
}
```

**Aufgabe:** Erkläre anhand der `Fn*`-Traits, warum der Compiler diesen Code ablehnt, und gib eine korrigierte Fassung an, die die Anzahl der Closure-Aufrufe ohne Klonen von Strings zählt.

<details>
<summary>Lösung anzeigen</summary>

**Fehlerursache:** `Slice::sort_by_key` muss die Closure mehrfach aufrufen (mindestens einmal pro Element) und verlangt daher den Trait-Bound `FnMut(&T) -> K`. Im Body verschiebt `sort_operations.push(value)` jedoch den `String` `value` (der nicht `Copy` ist) aus der Umgebung der Closure in den Vektor. Weil `value` danach nicht mehr verfügbar wäre, implementiert diese Closure lediglich `FnOnce`, nicht aber `FnMut` (`error[E0507]: cannot move out of 'value', a captured variable in an 'FnMut' closure`, §13.1).

**Korrigierter Code:** Statt einen `String` aus der Umgebung herauszubewegen, erfasst die Closure einen ganzzahligen Zähler per veränderlicher Referenz (`&mut usize`), womit sie `FnMut` erfüllt (§13.1):

```rust
#[derive(Debug)]
struct Rectangle {
    width: u32,
    height: u32,
}

fn main() {
    let mut list = [
        Rectangle { width: 10, height: 1 },
        Rectangle { width: 3, height: 5 },
        Rectangle { width: 7, height: 12 },
    ];

    let mut num_sort_operations = 0;

    list.sort_by_key(|r| {
        num_sort_operations += 1;
        r.width
    });
    println!("{list:#?}, Operationen: {num_sort_operations}");
}
```

</details>

### F13.7 `[Code-Lückentext]` — `.clone()` in `Config::build` durch einen Iterator ersetzen
Ergänze die vier Lücken `/* (1) */` bis `/* (4) */`, sodass `Config::build` direkt Ownership eines beliebigen `String`-Iterators (z. B. `env::args()`) entgegennimmt und ohne `.clone()` auskommt:

```rust
pub struct Config {
    pub query: String,
    pub file_path: String,
}

impl Config {
    pub fn build(
        /* (1) */ args: /* (2) */ Iterator</* (3) */ = String>,
    ) -> Result<Config, &'static str> {
        args./* (4) */(); // Programmname überspringen

        let query = match args.next() {
            Some(arg) => arg,
            None => return Err("Didn't get a query string"),
        };

        let file_path = match args.next() {
            Some(arg) => arg,
            None => return Err("Didn't get a file path"),
        };

        Ok(Config { query, file_path })
    }
}
```

<details>
<summary>Lösung anzeigen</summary>

**Lösungen für die Lücken:**
- `/* (1) */`: `mut`
- `/* (2) */`: `impl`
- `/* (3) */`: `Item`
- `/* (4) */`: `next`

**Erklärung:** Mit `mut args: impl Iterator<Item = String>` akzeptiert `Config::build` jeden Typ, der das `Iterator`-Trait mit dem assoziierten Typ `Item = String` implementiert, und mutiert ihn beim Durchlaufen. Der erste `args.next()`-Aufruf verwirft den Programmnamen, die nächsten beiden übertragen die `String`-Werte direkt ohne Speicher-Klonen in `Config` (§13.3).

</details>

### F13.8 `[Freitext]` — Lazy Iterators: Iterator Adapter vs. Consuming Adapter
Erkläre in 1–2 eigenen Sätzen, was es bedeutet, dass Iteratoren in Rust *lazy* (träge) sind, und worin sich *Iterator Adapter* (wie `map` oder `filter`) von *Consuming Adaptern* (wie `collect` oder `sum`) unterscheiden.

<details>
<summary>Lösung anzeigen</summary>

**Musterantwort:**
*Lazy* bedeutet, dass ein Iterator und darauf aufgerufene *Iterator Adapter* (wie `map` oder `filter`) noch keinerlei Berechnungen ausführen, sondern lediglich einen neuen, konfigurierten Iterator-Typ zurückgeben. Erst wenn ein *Consuming Adapter* (wie `collect` oder `sum`) aufgerufen wird, zieht dieser intern wiederholt Werte per `next()`, wodurch die gesamte Kette tatsächlich ausgewertet und der Iterator verbraucht wird (§13.2).

**Stichpunkte für die Bewertung:**
- *Laziness*: Iteratoren tun nichts, solange sie nicht konsumiert/abgefragt werden.
- *Iterator Adapter* (`map`, `filter`, …) transformieren einen Iterator in einen anderen Iterator, ohne `next()` anzustoßen.
- *Consuming Adapter* (`collect`, `sum`, …) rufen `next()` bis `None` auf, treiben die Berechnung an und verbrauchen den Iterator.

</details>

---

## Kapitel 14: Mehr über Cargo und Crates.io (*More about Cargo and Crates.io*)
> **Buch-Abschnitte:** §14.1 – §14.5 | **Passende Rustlings:** `–`

### F14.1 `[Single Choice]` — Release-Profile (`dev` vs. `release`)
Welche Standard-Optimierungsstufen (`opt-level`) verwendet Cargo für `[profile.dev]` (`cargo build`) und `[profile.release]` (`cargo build --release`), und aus welchem Grund?

- **A)** `dev` verwendet `opt-level = 1` und `release` verwendet `opt-level = 2`, da `opt-level = 3` die Speichersicherheit von Rust lockert.
- **B)** `dev` verwendet `opt-level = 0` (keine Optimierungen für schnelle Kompilierzyklen in der Entwicklung) und `release` verwendet `opt-level = 3` (maximale Code-Optimierung für schnelle Laufzeit auf Kosten längerer Kompilierzeit).
- **C)** Beide Profile nutzen standardmäßig `opt-level = 2`, unterscheiden sich aber ausschließlich darin, ob Debug-Symbole eingebettet werden.
- **D)** `dev` verwendet `opt-level = 0` und `release` verwendet `opt-level = 1`; höhere Stufen müssen stets explizit in `Cargo.toml` freigeschaltet werden.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **B**

**Erklärung:** Während der Entwicklung kompiliert man Code sehr häufig und möchte kurze Wartezeiten (`[profile.dev]` hat standardmäßig `opt-level = 0`). Ein Release-Build wird hingegen meist einmal gebaut und oft ausgeführt, weshalb `[profile.release]` standardmäßig `opt-level = 3` wählt (§14.1). In `Cargo.toml` lassen sich diese Voreinstellungen pro Profil überschreiben.

</details>

### F14.2 `[Single Choice]` — `cargo install` und eigene Cargo-Subcommands
Welche Aussage über `cargo install` und benutzerdefinierte Cargo-Befehle ist richtig?

- **A)** Mit `cargo install` lassen sich beliebige reine Library-Crates systemweit vorinstallieren, sodass sie ohne Eintrag in `Cargo.toml` mit `use` importiert werden können.
- **B)** Eigene Cargo-Subcommands müssen als dynamische Bibliothek (`.so`/`.dylib`) gebaut und in einer globalen `~/.cargo/plugins.toml` registriert werden.
- **C)** `cargo install` installiert ausschließlich Pakete mit Binary-Targets (z. B. mit `src/main.rs`, Ablage standardmäßig in `$HOME/.cargo/bin`), und jede ausführbare Datei namens `cargo-etwas` im `$PATH` lässt sich direkt per `cargo etwas` aufrufen.
- **D)** `cargo install` baut Binärdateien standardmäßig im unoptimierten `dev`-Profil.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **C**

**Erklärung:** `cargo install` ist gezielt zum lokalen Installieren ausführbarer Rust-Werkzeuge im `release`-Modus gedacht und funktioniert nur für Crates, die mindestens ein Binary-Target besitzen (§14.4). Zudem ist Cargo so entworfen, dass jede im `$PATH` liegende Binärdatei `cargo-something` nahtlos als Subcommand `cargo something` ausgeführt werden kann und auch in `cargo --list` auftaucht (§14.5).

</details>

### F14.3 `[Multiple Choice]` — Veröffentlichen auf Crates.io: `publish`, SemVer und `yank`
Welche Aussagen zum Veröffentlichen und Verwalten von Crates auf *crates.io* treffen zu? *(Mehrere Antworten sind richtig)*

- **A)** Ein `cargo publish` ist **permanent**: Eine veröffentlichte Version kann niemals überschrieben und ihr Code nicht gelöscht werden, damit abhängige Builds dauerhaft reproduzierbar bleiben.
- **B)** `cargo yank --vers 1.0.1` löscht die Version `1.0.1` von *crates.io*, sodass auch bestehende Projekte, die `1.0.1` bereits in ihrer `Cargo.lock` stehen haben, sofort nicht mehr kompilieren.
- **C)** Ein Zurückziehen per `yank` verhindert lediglich, dass *neue* Projekte/Abhängigkeitsauflösungen diese Version auswählen, und kann mit `cargo yank --vers 1.0.1 --undo` rückgängig gemacht werden.
- **D)** Für eine Veröffentlichung auf *crates.io* verlangt Cargo in `[package]` unter anderem einen eindeutigen Namen, eine Beschreibung (`description`) sowie eine Lizenzangabe (`license` oder `license-file`).

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antworten:** **A, C, D**

**Erklärung:** *crates.io* dient als permanentes Archiv (§14.2). `cargo yank` löscht **keinen** Code (daher ist **B** falsch): Alle bestehenden Projekte mit einer `Cargo.lock`, die auf die zurückgezogene Version verweist, laden und bauen sie weiterhin problemlos; nur neue `Cargo.lock`-Auflösungen ignorieren sie, und `--undo` hebt den Yank wieder auf (§14.2). Ebenso sind Metadaten wie `description` und `license` vor `cargo publish` Pflicht (§14.2).

</details>

### F14.4 `[Multiple Choice]` — Cargo Workspaces
Welche Aussagen über Cargo Workspaces mit mehreren zusammengehörigen Packages sind korrekt? *(Mehrere Antworten sind richtig)*

- **A)** Ein Workspace besitzt nur eine einzige gemeinsame `Cargo.lock`-Datei im Workspace-Root, wodurch alle enthaltenen Crates garantiert exakt dieselbe Version gemeinsamer Abhängigkeiten verwenden.
- **B)** Alle Member-Crates teilen sich ein einziges `target/`-Verzeichnis im Workspace-Root, was unnötiges doppeltes Kompilieren verhindert.
- **C)** Sobald eine externe Abhängigkeit wie `rand` in der `Cargo.toml` eines Workspace-Members steht, können alle übrigen Workspace-Member `rand` in ihrem Rust-Code nutzen, ohne es in ihrer eigenen `Cargo.toml` aufzuführen.
- **D)** Mit dem Flag `-p` (z. B. `cargo run -p adder` oder `cargo test -p add_one`) kann man aus dem Workspace-Root gezielt ein bestimmtes Member-Package starten oder testen.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antworten:** **A, B, D**

**Erklärung:** Workspaces bündeln mehrere Packages unter einer gemeinsamen `Cargo.lock` und einem gemeinsamen `target/`-Ordner im Root-Verzeichnis; einzelne Packages spricht man über `-p <name>` an (§14.3). Aussage **C** ist ein häufiger Irrtum: Cargo macht Abhängigkeiten eines Members **nicht** implizit für andere Member verfügbar – jedes Package im Workspace muss alle Crates, die es direkt importiert, explizit in seiner eigenen `Cargo.toml` unter `[dependencies]` angeben (§14.3).

</details>

### F14.5 `[Kompiliert das?]` — Öffentliche API-Gestaltung mit `pub use`
Was passiert beim Kompilieren und Ausführen dieses Programms?

```rust
mod art {
    mod kinds {
        #[derive(Debug)]
        pub enum PrimaryColor {
            Red,
            Yellow,
            Blue,
        }
    }

    pub use self::kinds::PrimaryColor;
}

fn main() {
    let c = art::PrimaryColor::Red;
    println!("{c:?}");
}
```

- **A)** Kompiliert und gibt `Red` aus, weil `pub use` den Typ `PrimaryColor` öffentlich auf der Ebene von `art` re-exportiert – obwohl das interne Untermodul `kinds` privat bleibt.
- **B)** Kompiliert **nicht**, weil ein Element aus einem privaten Untermodul (`mod kinds` ohne `pub`) niemals mit `pub use` re-exportiert werden darf.
- **C)** Kompiliert **nicht**, weil `mod art` ebenfalls als `pub mod art` deklariert sein müsste, damit `main` in derselben Datei darauf zugreifen kann.
- **D)** Kompiliert nur, wenn in `main` der vollständige Pfad `art::kinds::PrimaryColor::Red` verwendet wird.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **A**

**Erklärung:** Genau darin liegt die Stärke von `pub use` (§14.2): Die interne Modulstruktur (`kinds`) kann für Bibliotheksautoren sauber gekapselt und privat bleiben, während Aufrufer von außen den Typ bequem und flach über `art::PrimaryColor` importieren (und in `cargo doc` direkt auf der Übersichtsseite präsentiert bekommen). Da `main` und `mod art` Geschwister im selben Wurzelmodul sind, darf `main` ohne Weiteres auf `art` und dessen öffentliche Exporte zugreifen.

</details>

### F14.6 `[Bug-Suche / Code-Fix]` — Dokumentationskommentare (`///` vs. `//!`) und Doc-Tests
Die folgende Datei `src/lib.rs` eines Library-Crates namens `my_math` enthält **zwei** Fehler – einer verhindert bereits `cargo build`, der andere lässt `cargo test` beim Ausführen des Doc-Tests scheitern:

```rust
// Datei: src/lib.rs (Crate-Name: my_math)

pub mod basics {
    /// Dieses Modul stellt mathematische Basisfunktionen bereit.
}

/// Addiert 1 zur übergebenen Zahl.
///
/// # Examples
///
/// ```
/// let result = add_one(5);
/// assert_eq!(6, result);
/// ```
pub fn add_one(x: i32) -> i32 {
    x + 1
}
```

**Aufgabe:** Benenne beide Fehler und gib den korrigierten Code für `src/lib.rs` an.

<details>
<summary>Lösung anzeigen</summary>

**Fehlerursachen:**
1. **Kompilierfehler (`///` statt `//!`):** `///` dokumentiert immer das *nachfolgende* Element. Da innerhalb von `pub mod basics { ... }` kein Element mehr folgt, bricht `rustc` mit `error: expected item after doc comment` ab. Um das *umschließende* Modul (oder Crate) selbst zu dokumentieren, muss `//!` verwendet werden (§14.2).
2. **Doc-Test-Fehler (fehlender Crate-Pfad):** `cargo test` kompiliert jeden Markdown-Codeblock in `///` wie ein eigenständiges externes Crate. Ohne `my_math::add_one(5)` (oder `use my_math::add_one;`) findet der Doc-Test die Funktion `add_one` nicht im Scope (§14.2).

**Korrigierter Code:**

```rust
// Datei: src/lib.rs (Crate-Name: my_math)

pub mod basics {
    //! Dieses Modul stellt mathematische Basisfunktionen bereit.
}

/// Addiert 1 zur übergebenen Zahl.
///
/// # Examples
///
/// ```
/// let result = my_math::add_one(5);
/// assert_eq!(6, result);
/// ```
pub fn add_one(x: i32) -> i32 {
    x + 1
}
```

</details>

### F14.7 `[Code-Lückentext]` — Crate-Doku, Funktions-Doku mit Doc-Test und Re-Export
Ergänze die vier Lücken `/* (1) */` bis `/* (4) */` in `src/lib.rs` des Crates `calc`, sodass sowohl die Crate- und Funktionsdokumentation samt Doc-Test gültig sind als auch `double` direkt auf oberster Crate-Ebene öffentlich verfügbar ist:

```rust
// Datei: src/lib.rs (Crate-Name: calc)
/* (1) */ Eine kleine Rechenbibliothek als Beispiel-Crate.

mod internal {
    /* (2) */ Verdoppelt den übergebenen Wert.
    ///
    /// # Examples
    ///
    /// ```
    /// assert_eq!(10, /* (3) */::double(5));
    /// ```
    pub fn double(x: i32) -> i32 {
        x * 2
    }
}

/* (4) */ self::internal::double;
```

<details>
<summary>Lösung anzeigen</summary>

**Lösungen für die Lücken:**
- `/* (1) */`: `//!`
- `/* (2) */`: `///`
- `/* (3) */`: `calc`
- `/* (4) */`: `pub use`

**Erklärung:** `//!` am Dateianfang beschreibt das gesamte Crate `calc`, `///` dokumentiert die nachfolgende Funktion `double`, `pub use self::internal::double;` exportiert die Funktion an die Crate-Wurzel, und dank dieses Re-Exports kann der Doc-Test sie direkt als `calc::double(5)` aufrufen und mit `cargo test` verifizieren (§14.2).

</details>

### F14.8 `[Freitext]` — Nutzen von `///`-Dokumentationskommentaren gegenüber `//`
Erkläre in 1–2 eigenen Sätzen, welche zwei zentralen Vorteile Markdown-Dokumentationskommentare (`///`) gegenüber normalen Codekommentaren (`//`) in Verbindung mit `cargo doc --open` und `cargo test` bieten.

<details>
<summary>Lösung anzeigen</summary>

**Musterantwort:**
Erstens generiert `rustdoc` über `cargo doc --open` aus `///`-Kommentaren automatisch eine durchsuchbare HTML-Dokumentation für die öffentliche API des Crates. Zweitens führt `cargo test` alle darin enthaltenen Markdown-Codebeispiele automatisch als **Doc-Tests** aus, wodurch garantiert ist, dass Beispiele in der Dokumentation niemals veralten, sondern tatsächlich kompilieren und funktionieren (§14.2).

**Stichpunkte für die Bewertung:**
- Generierung formatierter HTML-API-Dokumentation mittels `cargo doc` (`--open`).
- Automatische Kompilierung und Ausführung von Codeblöcken in der Doku als **Doc-Tests** bei `cargo test` (Schutz vor veralteten Beispielen).

</details>

---

## Kapitel 15: Smart Pointers (*Smart Pointers*)
> **Buch-Abschnitte:** §15.1 – §15.6 | **Passende Rustlings:** `19_smart_pointers`

### F15.1 `[Single Choice]` — Das `Deref`-Trait und Deref Coercion
Was geschieht intern bei `*y` für einen eigenen Smart Pointer `MyBox<T>` mit `Deref<Target = T>`, und wie ermöglicht *Deref Coercion* den Aufruf `hello(&m)` für `m: MyBox<String>` und `fn hello(name: &str)`?

- **A)** `*y` verschiebt den Wert per Move aus `MyBox`; `hello(&m)` kopiert den `String` zur Laufzeit in einen temporären `&str`-Puffer.
- **B)** Der Compiler ersetzt `*y` durch `*(y.deref())` (da `deref(&self) -> &T` eine Referenz liefert, damit Ownership im Smart Pointer bleibt) und konvertiert `&MyBox<String>` bei `hello(&m)` zur Kompilierzeit automatisch über `&String` zu `&str`.
- **C)** `deref` gibt `T` direkt als Wert zurück; außerdem erlaubt Deref Coercion auch die Umwandlung einer unveränderlichen Referenz `&T` in eine veränderliche Referenz `&mut U`.
- **D)** Deref Coercion basiert auf dynamischem Dispatch zur Laufzeit und ist ein Spezifikum, das der Compiler ausschließlich für `std::boxed::Box<T>` erlaubt.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **B**

**Erklärung:** Würde `deref` den Wert direkt zurückgeben, würde `*y` Ownership aus dem Smart Pointer herausbewegen. Deshalb liefert `deref` eine Referenz `&Self::Target`, die der Compiler mit `*(y.deref())` einmalig als normale Referenz dereferenziert (§15.2). Bei Funktionsargumenten wendet Rust *Deref Coercion* beliebig oft zur Kompilierzeit ohne Laufzeitkosten an (`&MyBox<String>` → `&String` → `&str`); eine Aufweitung von `&T` zu `&mut U` ist hingegen wegen der Borrow-Regeln niemals erlaubt (§15.2).

</details>

### F15.2 `[Single Choice]` — Das `Drop`-Trait und vorzeitiges Freigeben
In welcher Reihenfolge werden Variablen am Ende eines Scopes gedroppt, warum verbietet Rust den direkten Methodenaufruf `c.drop()`, und wie gibt man einen Wert dennoch vorzeitig frei?

- **A)** Variablen werden in Erstellungsreihenfolge (FIFO) gedroppt; `c.drop()` ist privat, und vorzeitiges Freigeben ist nur mit `unsafe` möglich.
- **B)** Variablen werden in alphabetischer Reihenfolge gedroppt; statt `c.drop()` muss man `Drop::drop(&mut c)` schreiben.
- **C)** Variablen werden in umgekehrter Erstellungsreihenfolge gedroppt; `c.drop()` funktioniert nur dann, wenn `c` als `let mut c` deklariert wurde.
- **D)** Variablen werden in umgekehrter Erstellungsreihenfolge (LIFO) gedroppt; ein direkter Aufruf `c.drop()` ist verboten, weil Rust am Scope-Ende sonst ein zweites Mal aufräumen würde (*Double Free*) – stattdessen übergibt man den Wert per Ownership an `std::mem::drop(c)` (im Prelude als `drop(c)`).

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **D**

**Erklärung:** Rust ruft `Drop::drop` am Ende eines Scopes automatisch in **umgekehrter** Reihenfolge der Erstellung auf (§15.3). Dürfte man `c.drop()` (das nur `&mut self` nimmt) manuell aufrufen, bliebe `c` im Scope gültig und würde am Blockende erneut freigegeben (*Double Free*). Die Hilfsfunktion `std::mem::drop(_x: T)` übernimmt hingegen Ownership per Value und lässt den Wert am Ende ihres leeren Funktionsrumpfs exakt einmal droppen (§15.3).

</details>

### F15.3 `[Multiple Choice]` — `Rc<T>`, `Weak<T>` und Referenzzyklen
Welche Aussagen zu Referenzzählung mit `Rc<T>` und `Weak<T>` sind korrekt? *(Mehrere Antworten sind richtig)*

- **A)** `Rc::clone(&a)` kopiert nicht die zugrunde liegenden Heap-Daten, sondern erhöht lediglich billig den `strong_count`; zudem darf `Rc<T>` nur in Single-Threaded-Code verwendet werden.
- **B)** Ein per `Rc::downgrade(&a)` erzeugter `Weak<T>`-Zeiger erhöht den `weak_count`, verhindert aber **nicht**, dass der Wert freigegeben wird, sobald `strong_count` auf `0` sinkt.
- **C)** Da der referenzierte Wert bei `Weak<T>` bereits gedroppt sein kann, liefert `.upgrade()` ein `Option<Rc<T>>`, sodass der Fall `None` sicher behandelt werden muss.
- **D)** Der Rust-Compiler erkennt Referenzzyklen aus `Rc<RefCell<T>>` zur Kompilierzeit und lehnt sie mit einem Borrow-Checker-Fehler ab, da Memory Leaks in sicherem Rust ausgeschlossen sind.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antworten:** **A, B, C**

**Erklärung:** `Rc<T>` erlaubt geteilte unveränderliche Ownership in einem einzelnen Thread über `strong_count` (§15.4). Um Zyklen (z. B. zwischen Eltern- und Kindknoten) aufzubrechen, nutzt man für Nicht-Ownership-Kanten `Weak<T>` mittels `Rc::downgrade` und prüft deren Existenz bei Bedarf mit `.upgrade() -> Option<Rc<T>>` (§15.6). Aussage **D** ist falsch: Rusts Garantien verhindern Data Races und Dangling Pointers, aber **keine** Memory Leaks – gegenseitige `Rc`-Verweise verhindern, dass `strong_count` jemals `0` erreicht (§15.6).

</details>

### F15.4 `[Kompiliert das?]` — `RefCell<T>` und Borrow-Prüfung zur Laufzeit
Was passiert beim Kompilieren und Ausführen dieses Programms?

```rust
use std::cell::RefCell;

fn main() {
    let messages = RefCell::new(vec!["Start"]);
    let mut b1 = messages.borrow_mut();
    let mut b2 = messages.borrow_mut();

    b1.push("A");
    b2.push("B");
    println!("{:?}", messages.borrow());
}
```

- **A)** Kompiliert und gibt `["Start", "A", "B"]` aus, weil `RefCell<T>` die Borrow-Regeln zugunsten mehrerer gleichzeitiger Mutationen aufhebt.
- **B)** Kompiliert **nicht**, weil der Borrow-Checker bereits zur Kompilierzeit zwei aktive `borrow_mut()`-Aufrufe ablehnt.
- **C)** Kompiliert erfolgreich, bricht aber zur **Laufzeit** beim zweiten `borrow_mut()` mit `panic!` (`already borrowed: BorrowMutError`) ab, weil `b1` noch im selben Scope aktiv ist.
- **D)** Kompiliert erfolgreich; der zweite `borrow_mut()`-Aufruf blockiert den aktuellen Thread so lange, bis `b1` freigegeben wird.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **C**

**Erklärung:** Auch bei `RefCell<T>` gelten exakt dieselben Borrow-Regeln (entweder beliebig viele unveränderliche `Ref<T>`-Borrows *oder* genau ein veränderlicher `RefMut<T>`-Borrow), jedoch werden sie statt zur Kompilierzeit zur **Laufzeit** überwacht (§15.5). Da `b1` zum Zeitpunkt des zweiten `messages.borrow_mut()` noch lebt, löst `RefCell` sofort einen `panic!` aus.

</details>

### F15.5 `[Kompiliert das?]` — Geteilte veränderliche Daten mit `Rc<RefCell<T>>`
Was gibt das folgende Programm aus – oder warum schlägt es fehl?

```rust
use std::cell::RefCell;
use std::rc::Rc;

fn main() {
    let value = Rc::new(RefCell::new(5));
    let a = Rc::clone(&value);
    {
        let b = Rc::clone(&value);
        *b.borrow_mut() += 10;
        print!("{} ", Rc::strong_count(&value));
    }
    *a.borrow_mut() += 5;
    println!("{} {}", Rc::strong_count(&value), value.borrow());
}
```

- **A)** Kompiliert und gibt `3 2 20` aus.
- **B)** Kompiliert und gibt `3 3 15` aus, weil `Rc::clone` den Wert kopiert und `b` erst am Ende von `main` gedroppt wird.
- **C)** Kompiliert **nicht**, weil `value`, `a` und `b` ohne `mut` deklariert wurden.
- **D)** Kompiliert, bricht aber in der letzten Zeile mit `panic!` ab, weil `*a.borrow_mut() += 5;` den veränderlichen Borrow bis zum Ende von `main` festhält.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **A**

**Erklärung:** Die Kombination `Rc<RefCell<T>>` erlaubt mehrere Besitzer, die denselben Wert dank *Interior Mutability* verändern können – selbst über unveränderliche Bindungen `value`, `a` und `b` (§15.5). Im inneren Block beträgt `strong_count` `3` (`value`, `a`, `b`), und der Wert steigt von `5` auf `15`. Am Blockende wird `b` gedroppt (`strong_count` fällt auf `2`). Da temporäre `RefMut`-Guards aus `*a.borrow_mut() += 5;` sofort am Semikolon gedroppt werden, gelingt sowohl die Erhöhung auf `20` als auch das abschließende `value.borrow()` problemlos → Ausgabe: `3 2 20`.

</details>

### F15.6 `[Bug-Suche / Code-Fix]` — Rekursiver Typ (Cons-Liste) ohne feste Größe
Der folgende Versuch, eine funktionale Cons-Liste zu definieren, wird von `rustc` abgelehnt:

```rust
enum List {
    Cons(i32, List),
    Nil,
}

use crate::List::{Cons, Nil};

fn main() {
    let _list = Cons(1, Cons(2, Cons(3, Nil)));
}
```

**Aufgabe:** Erkläre, warum der Compiler diesen Typ ablehnt, und gib den korrigierten Code unter Verwendung von `Box<T>` an.

<details>
<summary>Lösung anzeigen</summary>

**Fehlerursache:** Rust muss zur Kompilierzeit wissen, wie viel Stack-Speicher ein Wert jedes Typs benötigt. Weil `List::Cons` direkt einen weiteren Wert vom Typ `List` enthält (ohne Zeiger-Indirektion), hätte `List` theoretisch eine unendliche Größe (`error[E0072]: recursive type 'List' has infinite size`, §15.1).

**Korrigierter Code:** Durch `Box<List>` liegt das jeweils nächste Listenelement auf dem Heap, während in `Cons` nur ein `Box`-Zeiger bekannter, fester Größe gespeichert wird (§15.1):

```rust
enum List {
    Cons(i32, Box<List>),
    Nil,
}

use crate::List::{Cons, Nil};

fn main() {
    let _list = Cons(1, Box::new(Cons(2, Box::new(Cons(3, Box::new(Nil))))));
}
```

</details>

### F15.7 `[Code-Lückentext]` — Baumknoten ohne Referenzzyklus mit `Weak<Node>`
Ergänze die Lücken `/* (1) */` bis `/* (4) */` (wobei `/* (1) */` viermal denselben Typnamen bezeichnet), sodass `branch` seine Kinder per `Rc` besitzt, `leaf` aber ohne Speicherleck auf seinen Elternknoten zurückverweist:

```rust
use std::cell::RefCell;
use std::rc::{Rc, /* (1) */};

struct Node {
    value: i32,
    parent: RefCell</* (1) */<Node>>,
    children: RefCell<Vec<Rc<Node>>>,
}

fn main() {
    let leaf = Rc::new(Node {
        value: 3,
        parent: RefCell::new(/* (1) */::new()),
        children: RefCell::new(vec![]),
    });

    let branch = Rc::new(Node {
        value: 5,
        parent: RefCell::new(/* (1) */::new()),
        children: RefCell::new(vec![Rc::clone(&leaf)]),
    });

    *leaf.parent./* (2) */() = Rc::/* (3) */(&branch);

    if let Some(p) = leaf.parent.borrow()./* (4) */() {
        println!("Elternknoten von leaf: {}", p.value);
    }
}
```

<details>
<summary>Lösung anzeigen</summary>

**Lösungen für die Lücken:**
- `/* (1) */`: `Weak`
- `/* (2) */`: `borrow_mut`
- `/* (3) */`: `downgrade`
- `/* (4) */`: `upgrade`

**Erklärung:** Ein Kindknoten sollte seinen Elternknoten nicht besitzen: Wird `branch` gedroppt, soll auch `branch` freigegeben werden können. Deshalb hält `parent` ein `RefCell<Weak<Node>>`, das mit `*leaf.parent.borrow_mut() = Rc::downgrade(&branch);` gesetzt und über `.upgrade()` sicher als `Option<Rc<Node>>` ausgelesen wird (§15.6).

</details>

### F15.8 `[Freitext]` — Interior Mutability und Mock-Objekte
Erkläre in 1–2 eigenen Sätzen das Konzept *Interior Mutability* in Rust und warum es beim Schreiben von Test-Doubles bzw. Mock-Objekten (wie dem `MockMessenger` aus §15.5) benötigt wird.

<details>
<summary>Lösung anzeigen</summary>

**Musterantwort:**
*Interior Mutability* ist ein Entwurfsmuster in Rust, das es erlaubt, Daten im Inneren eines Wertes zu mutieren, obwohl nach außen nur unveränderliche Referenzen (`&T`) auf diesen Wert existieren – wofür z. B. `RefCell<T>` die Borrow-Prüfung auf die Laufzeit verschiebt. Das ist bei Mock-Objekten unverzichtbar, wenn ein vorgegebenes Trait eine Methode mit `&self` (wie `fn send(&self, msg: &str)`) definiert, der Mock im Test aber alle gesendeten Nachrichten intern in einem `Vec<String>` aufzeichnen muss (§15.5).

**Stichpunkte für die Bewertung:**
- Mutation innerer Daten trotz unveränderlicher Referenz (`&self` / `&T`) nach außen.
- Durchsetzung der Borrow-Regeln zur Laufzeit (z. B. via `RefCell<T>`) statt zur Kompilierzeit.
- Anwendungsfall Mock-Objekt: Ein unveränderlicher Trait-Vertrag (`&self`) muss eingehalten werden, während das Mock-Objekt trotzdem Testdaten/Aufrufe mitschreibt.

</details>

---

## Kapitel 16: Furchtlose Nebenläufigkeit (*Fearless Concurrency*)
> **Buch-Abschnitte:** §16.1 – §16.4 | **Passende Rustlings:** `20_threads`

### F16.1 `[Single Choice]` — `Mutex<T>`, `MutexGuard` und Lock-Freigabe
Wie verhindert `std::sync::Mutex<T>` in Rust bereits durch sein API-Design, dass Entwickler auf geschützte Daten ohne Lock zugreifen oder vergessen, einen erworbenen Lock wieder freizugeben?

- **A)** `Mutex<T>` kapselt die Daten selbst (statt nur ein separates Schloss neben den Daten zu sein); `lock()` gibt im Erfolgsfall einen Smart Pointer `MutexGuard<T>` zurück, der den Datenzugriff über `Deref`/`DerefMut` gewährt und den Lock in seiner `Drop`-Implementierung am Scope-Ende automatisch freigibt.
- **B)** `Mutex::lock()` liefert direkt `&mut T`, und der Compiler erzwingt vor jedem Scope-Ende einen manuellen Aufruf `mutex.unlock()`.
- **C)** `Mutex<T>` kopiert den inneren Wert bei jedem `lock()` atomar auf den Stack des aufrufenden Threads und schreibt ihn per `commit()` zurück.
- **D)** `Mutex<T>` analysiert alle Sperrreihenfolgen zur Kompilierzeit und schließt dadurch neben Data Races auch sämtliche Deadlocks statisch aus.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **A**

**Erklärung:** In Rust besitzt `Mutex<T>` den geschützten Wert `T`. Man kommt nur über `lock()` an die Daten heran, was ein `LockResult<MutexGuard<T>>` liefert. `MutexGuard<T>` verhält sich dank `Deref` wie eine Referenz auf `T` und gibt das Schloss beim Verlassen des Scopes über `Drop` garantiert automatisch frei (§16.3). (Hinweis zu **D**: Data Races verhindert Rust zur Kompilierzeit, logische Deadlocks zwischen mehreren Mutexen sind jedoch weiterhin zur Laufzeit möglich, §16.3.)

</details>

### F16.2 `[Single Choice]` — Lebensdauer von Threads ohne `JoinHandle::join()`
Was passiert, wenn der Hauptthread (`fn main`) in einem Rust-Programm das Ende von `main` erreicht, während ein per `thread::spawn` gestarteter Thread noch läuft und `join()` auf dessen `JoinHandle` **nicht** aufgerufen wurde?

- **A)** Das Laufzeitsystem wartet am Ende von `main` implizit auf alle noch aktiven Threads, bevor der Prozess endet.
- **B)** Der gespawnte Thread wird sofort abgebrochen, sobald der Hauptthread endet – unabhängig davon, ob er seine Arbeit abgeschlossen hat.
- **C)** Der Code kompiliert nicht, weil jedes `JoinHandle` vor dem Verlassen des Scopes zwingend mit `.join()` konsumiert werden muss.
- **D)** Der gespawnte Thread wird automatisch vom Prozess gelöst und läuft im Betriebssystem im Hintergrund bis zu seinem Ende weiter.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **B**

**Erklärung:** Sobald der Hauptthread eines Rust-Programms endet, werden alle über `thread::spawn` gestarteten Threads ohne Vorwarnung beendet (§16.1). Um sicherzustellen, dass ein Thread seine Aufgabe vollständig ausführt, speichert man das zurückgegebene `JoinHandle` und blockiert den aufrufenden Thread mittels `handle.join().unwrap()`, bis der gespawnte Thread fertig ist (§16.1).

</details>

### F16.3 `[Multiple Choice]` — Message Passing mit `mpsc::channel()`
Welche Aussagen über Kanäle aus `std::sync::mpsc` treffen zu? *(Mehrere Antworten sind richtig)*

- **A)** `mpsc` steht für *multiple producer, single consumer*: Der Sender `tx` kann per `tx.clone()` für mehrere Produzenten-Threads geklont werden, der Empfänger `rx` jedoch nicht.
- **B)** `tx.send(val)` übernimmt Ownership von `val` (Move), sodass ein Nicht-`Copy`-Wert im sendenden Thread nach dem Versenden nicht mehr versehentlich verändert oder gelesen werden kann.
- **C)** Verwendet man den Empfänger direkt als Iterator (`for received in rx`), wartet die Schleife blockierend auf eingehende Werte und beendet sich automatisch, sobald **alle** Sender (`tx` und seine Klone) gedroppt wurden.
- **D)** `rx.try_recv()` blockiert den aktuellen Thread genauso wie `rx.recv()`, bis eine Nachricht im Kanal eintrifft.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antworten:** **A, B, C**

**Erklärung:** Kanäle in `std::sync::mpsc` erlauben beliebig viele geklonte Sender bei genau einem Empfänger (§16.2). Durch den Ownership-Transfer in `tx.send(val)` verhindert der Borrow-Checker, dass der Sender nach der Übergabe weiter auf den Wert zugreift (§16.2). Die Iteration über `rx` endet sauber, sobald der Kanal durch das Droppen aller `tx`-Instanzen geschlossen wird (§16.2). Aussage **D** ist falsch: `try_recv()` blockiert **nicht**, sondern kehrt sofort mit `Ok(msg)` oder `Err(TryRecvError)` zurück (§16.2).

</details>

### F16.4 `[Kompiliert das?]` — Variablen aus der Umgebung in `thread::spawn`
Was passiert beim Kompilieren und Ausführen dieses Programms?

```rust
use std::thread;

fn main() {
    let v = vec![1, 2, 3];

    let handle = thread::spawn(|| {
        println!("Vektor im Thread: {v:?}");
    });

    handle.join().unwrap();
}
```

- **A)** Kompiliert und gibt `Vektor im Thread: [1, 2, 3]` aus, weil `handle.join()` vor dem Ende von `main` beweist, dass `v` lange genug lebt.
- **B)** Kompiliert **nicht**, weil die Closure `v` ohne `move` nur per Referenz (`&v`) borgt, `thread::spawn` aber nicht garantieren kann, wie lange der neue Thread läuft, und deshalb verlangt, dass die Closure übergebene Daten besitzt (`'static`).
- **C)** Kompiliert **nicht**, weil `Vec<i32>` das Trait `Send` nicht implementiert.
- **D)** Kompiliert, führt aber zur Laufzeit zu einem Fehler, weil `println!` nicht aus Nebenthreads aufgerufen werden darf.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **B**

**Erklärung:** Weil `println!` nur eine Referenz benötigt, versucht die Closure `v` standardmäßig nur zu borgen (`&v`). Anhand der Signatur von `thread::spawn` (`F: FnOnce() -> T + Send + 'static`) weiß Rust jedoch nicht, wie lange der gespawnte Thread existiert (z. B. könnte `v` vorher mit `drop(v)` freigegeben werden), und meldet `error[E0373]: closure may outlive the current function, but it borrows 'v'` (§16.1). Mit `thread::spawn(move || { ... })` wird Ownership von `v` sicher in den Thread verschoben.

</details>

### F16.5 `[Kompiliert das?]` — `Arc<RefCell<T>>` zwischen Threads (`Send` vs. `Sync`)
Was passiert beim Kompilieren und Ausführen des folgenden Codes?

```rust
use std::cell::RefCell;
use std::sync::Arc;
use std::thread;

fn main() {
    let shared = Arc::new(RefCell::new(0));
    let clone = Arc::clone(&shared);

    let handle = thread::spawn(move || {
        *clone.borrow_mut() += 1;
    });

    handle.join().unwrap();
    println!("{}", shared.borrow());
}
```

- **A)** Kompiliert und gibt `1` aus, weil `Arc<T>` jeden beliebigen inneren Typ automatisch threadsicher macht.
- **B)** Kompiliert, bricht aber zur Laufzeit mit einem `panic!` ab, falls beide Threads gleichzeitig `borrow_mut()` aufrufen.
- **C)** Kompiliert **nicht**, weil `Arc<T>` nur dann `Send` ist, wenn `T` sowohl `Send` als auch `Sync` implementiert – `RefCell<i32>` ist zwar `Send`, aber **nicht** `Sync`, da seine Laufzeit-Borrow-Zähler nicht threadsicher sind.
- **D)** Kompiliert **nicht**, weil `RefCell<i32>` weder `Send` noch `Sync` implementiert und daher grundsätzlich niemals in einen anderen Thread verschoben werden darf.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **C**

**Erklärung:** Ein einzelnes, exklusiv besessenes `RefCell<i32>` *darf* per `move` in einen anderen Thread verschoben werden, denn `RefCell<T>` implementiert `Send` (solange `T: Send`) – damit ist **D** falsch. Sobald jedoch `Arc<RefCell<i32>>` den Zugriff auf dasselbe `RefCell` über mehrere Threads teilt, bräuchte `RefCell<i32>` das Marker-Trait `Sync`. Da der interne Laufzeit-Borrow-Zähler von `RefCell` nicht atomar ist, implementiert `RefCell<T>` **nicht** `Sync`, und der Compiler lehnt das Programm mit `error[E0277]: 'RefCell<i32>' cannot be shared between threads safely` ab (§16.4). Statt `RefCell` nutzt man hier `Mutex<i32>` (`Arc<Mutex<i32>>`).

</details>

### F16.6 `[Bug-Suche / Code-Fix]` — Geteilter `Mutex<T>` über mehrere Threads
Das folgende Programm soll einen Zähler in fünf Threads parallel hochzählen, kompiliert aber nicht:

```rust
use std::rc::Rc;
use std::sync::Mutex;
use std::thread;

fn main() {
    let counter = Rc::new(Mutex::new(0));
    let mut handles = vec![];

    for _ in 0..5 {
        let counter = Rc::clone(&counter);
        let handle = thread::spawn(move || {
            let mut num = counter.lock().unwrap();
            *num += 1;
        });
        handles.push(handle);
    }

    for handle in handles {
        handle.join().unwrap();
    }

    println!("Ergebnis: {}", *counter.lock().unwrap());
}
```

**Aufgabe:** Erkläre, warum der Compiler dieses Programm ablehnt, und gib die korrigierte Version an.

<details>
<summary>Lösung anzeigen</summary>

**Fehlerursache:** `Rc<T>` verwaltet seinen Referenzzähler ohne atomare Operationen und implementiert deshalb weder `Send` noch `Sync`. Der Versuch, `Rc<Mutex<i32>>` in die `move`-Closure von `thread::spawn` zu übergeben, scheitert mit `error[E0277]: 'Rc<Mutex<i32>>' cannot be sent between threads safely` (§16.3, §16.4).

**Korrigierter Code:** `std::rc::Rc` wird durch `std::sync::Arc` (*Atomically Reference Counted*) ersetzt, das den Referenzzähler threadsicher atomar verwaltet und `Send` + `Sync` implementiert (§16.3):

```rust
use std::sync::{Arc, Mutex};
use std::thread;

fn main() {
    let counter = Arc::new(Mutex::new(0));
    let mut handles = vec![];

    for _ in 0..5 {
        let counter = Arc::clone(&counter);
        let handle = thread::spawn(move || {
            let mut num = counter.lock().unwrap();
            *num += 1;
        });
        handles.push(handle);
    }

    for handle in handles {
        handle.join().unwrap();
    }

    println!("Ergebnis: {}", *counter.lock().unwrap());
}
```

</details>

### F16.7 `[Code-Lückentext]` — Multiple Producer mit `mpsc::channel`
Ergänze die vier Lücken `/* (1) */` bis `/* (4) */` (gleiche Nummern stehen für dasselbe Wort), sodass zwei Threads Nachrichten über denselben Kanal an den Hauptthread senden und dieser `"Hallo Welt"` ausgibt:

```rust
use std::sync::/* (1) */;
use std::thread;

fn main() {
    let (tx, rx) = /* (1) */::channel();
    let tx2 = tx./* (2) */();

    thread::spawn(/* (3) */ || {
        tx./* (4) */(String::from("Hallo ")).unwrap();
    });

    thread::spawn(/* (3) */ || {
        tx2./* (4) */(String::from("Welt")).unwrap();
    });

    let mut words: Vec<String> = rx.into_iter().collect();
    words.sort();
    println!("{}", words.concat());
}
```

<details>
<summary>Lösung anzeigen</summary>

**Lösungen für die Lücken:**
- `/* (1) */`: `mpsc`
- `/* (2) */`: `clone`
- `/* (3) */`: `move`
- `/* (4) */`: `send`

**Erklärung:** `mpsc::channel()` erzeugt das Sender-/Empfänger-Paar `(tx, rx)`. Durch `tx.clone()` erhält der zweite Thread einen eigenen Sender `tx2`, während der erste Thread `tx` selbst per `move` übernimmt – so bleibt im Hauptthread kein offener Sender übrig, und `rx.into_iter().collect()` endet sauber, sobald beide Threads ihre Nachricht per `.send(...)` verschickt haben und gedroppt wurden (§16.1, §16.2).

</details>

### F16.8 `[Freitext]` — Die Marker-Traits `Send` und `Sync`
Erkläre in 1–2 eigenen Sätzen den Unterschied zwischen den Marker-Traits `Send` und `Sync`, wie `Sync` über Referenzen (`&T`) definiert ist, und warum `Rc<T>` keines der beiden Traits implementiert.

<details>
<summary>Lösung anzeigen</summary>

**Musterantwort:**
`Send` kennzeichnet Typen, deren **Ownership** sicher von einem Thread an einen anderen übertragen werden darf, während `Sync` Typen kennzeichnet, auf die von mehreren Threads gleichzeitig über unveränderliche Referenzen zugegriffen werden darf – präzise gilt: Ein Typ `T` ist genau dann `Sync`, wenn `&T` `Send` ist. `Rc<T>` implementiert weder `Send` noch `Sync`, weil sein interner Referenzzähler nicht atomar ist und gleichzeitiges Klonen oder Droppen über Thread-Grenzen hinweg zu Data Races beim Zähler führen würde (§16.4).

**Stichpunkte für die Bewertung:**
- `Send`: Ownership eines Wertes `T` darf sicher zwischen Threads verschoben werden.
- `Sync`: Mehrere Threads dürfen gleichzeitig Referenzen auf `T` halten (`T: Sync` ⇔ `&T: Send`).
- `Rc<T>` ist weder `Send` noch `Sync`, da der Referenzzähler nicht atomar/threadsicher aktualisiert wird (dafür existiert `Arc<T>`).

</details>

---

## Kapitel 17: Grundlagen der asynchronen Programmierung (*Fundamentals of Asynchronous Programming*)
> **Buch-Abschnitte:** §17.1 – §17.6 | **Passende Rustlings:** –

### F17.1 `[Kompiliert das?]` — Lazy Futures ohne `.await`
Kompiliert dieses Standard-Rust-Programm, und was gibt es gegebenenfalls auf der Konsole aus?

```rust
async fn greet() {
    print!("Async ");
}

fn main() {
    let fut = greet();
    print!("Main");
    drop(fut);
}
```

- **A)** Kompiliert und gibt `Async Main` aus, weil `greet()` beim Aufruf sofort startet.
- **B)** Kompiliert und gibt nur `Main` aus, weil Futures in Rust *lazy* sind und ohne `.await` bzw. Polling durch eine Runtime keinen Code ausführen.
- **C)** Kompiliert nicht, weil eine `async fn` niemals aus einer synchronen `fn main()` heraus aufgerufen werden darf.
- **D)** Kompiliert, bricht aber beim `drop(fut)` mit einem Laufzeit-Panic ab, weil das Future nie gepollt wurde.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **B**

**Erklärung:** Ein Aufruf einer `async fn` ist selbst vollkommen synchron und liefert lediglich einen Wert zurück, der `std::future::Future` implementiert (eine vom Compiler generierte Zustandsmaschine). Im Gegensatz etwa zu JavaScript-Promises sind Futures in Rust **lazy** (träg): Solange das Future nicht mit `.await` abgewartet bzw. von einer Async-Runtime gepollt wird, wird keine einzige Zeile aus dem Rumpf von `greet()` ausgeführt (§17.1). Das Droppen eines ungepollten Futures ist in Rust völlig sicher.

</details>

### F17.2 `[Single Choice]` — Blockierendes `thread::sleep` in Async-Code
Zwei Futures `a` und `b` werden auf demselben Thread einer Async-Runtime nebenläufig ausgeführt (z. B. im Buch mit `trpl::select(a, b).await` oder `trpl::join(a, b).await`). Innerhalb von `a` wird vor dem ersten `.await`-Punkt `std::thread::sleep(Duration::from_secs(2))` aufgerufen. Was passiert?

- **A)** Die Async-Runtime unterbricht `a` automatisch nach wenigen Millisekunden präemptiv und führt in der Zwischenzeit `b` aus.
- **B)** Alles zwischen zwei `.await`-Punkten läuft synchron; `std::thread::sleep` legt den gesamten OS-Thread der Runtime schlafen, sodass `b` während dieser 2 Sekunden keinen Fortschritt machen kann (*Starvation*).
- **C)** Der Code kompiliert nicht, weil Funktionen aus `std::thread` innerhalb eines `async`-Blocks verboten sind.
- **D)** `std::thread::sleep` erkennt automatisch den Async-Kontext und gibt die Kontrolle wie ein `.await`-Punkt kooperativ an die Runtime ab.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **B**

**Erklärung:** Rusts Async-Modell arbeitet **kooperativ**: Ein `async`-Block kann ausschließlich an `.await`-Punkten pausieren und die Kontrolle an die Runtime zurückgeben (§17.2, §17.3). Ruft ein Future eine blockierende Funktion wie `std::thread::sleep` (oder langen CPU-Code ohne `.await`) auf, blockiert es den ausführenden Thread der Runtime und lässt andere Futures auf diesem Thread „verhungern“ (*Starvation*). Stattdessen muss ein asynchroner Timer (im Buch `trpl::sleep(...).await`) oder zum kooperativen Abgeben der Kontrolle ein Yield-Aufruf (im Buch `trpl::yield_now().await`) verwendet werden.

</details>

### F17.3 `[Multiple Choice]` — Runtime, Komposition und Streams
Welche der folgenden Aussagen zu Async-Runtimes, Komposition (`join`/`select`) und Streams aus Kapitel 17 treffen zu? *(Mehrere Antworten sind richtig)*

- **A)** Rusts Standardbibliothek stellt zwar das `Future`-Trait bereit, enthält aber bewusst **keine** eingebaute Async-Runtime; deshalb kann `rustc` ein nacktes `async fn main()` nicht ohne Runtime (wie Tokio bzw. `trpl::block_on` im Buch) ausführen.
- **B)** Während eine Join-Operation (z. B. `trpl::join!`) wartet, bis **alle** übergebenen Futures abgeschlossen sind, liefert eine Race-/Select-Operation (z. B. `trpl::select`) das Ergebnis desjenigen Futures, das **zuerst** fertig wird.
- **C)** Ein `Stream` modelliert eine asynchrone Sequenz von Werten über die Zeit: Seine Low-Level-Methode `poll_next` gibt `Poll<Option<Self::Item>>` zurück und kombiniert damit `Future` (`Poll`) und `Iterator` (`Option`).
- **D)** Die Methode `.next()`, mit der man bequem `while let Some(item) = stream.next().await` schreibt, ist bereits fester Bestandteil von Rusts Standardbibliothek (`std::stream::Stream`) und ohne Trait-Import verfügbar.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antworten:** **A, B, C**

**Erklärung:**
- **A ist richtig:** `std` definiert die Kern-Traits (`Future`, `Pin`, `Poll`, `Context`, `Waker`), überlässt den konkreten Executor/Reactor aber Ökosystem-Crates wie `tokio` (im Buch gekapselt durch `trpl::block_on`, §17.1).
- **B ist richtig:** `join` wartet auf alle beteiligten Futures, während `select` ein Wettrennen (*Race*) veranstaltet und beim ersten fertigen Future zurückkehrt (§17.1–§17.3).
- **C ist richtig:** `Stream::poll_next` verknüpft Bereitschaft über die Zeit (`Poll::Pending` / `Poll::Ready`) mit dem Ende einer Sequenz (`Some(item)` / `None`, §17.4–§17.5).
- **D ist falsch:** Weder `Stream` noch `StreamExt` sind aktuell in `std` stabilisiert; zudem stammt `.next()` aus dem Erweiterungs-Trait `StreamExt` (im Buch `use trpl::StreamExt;`), das explizit in den Scope importiert werden muss (§17.4–§17.5).

</details>

### F17.4 `[Kompiliert das?]` — `Box<dyn Future>` ohne `Pin` abwarten
Kompiliert dieses Standard-Rust-Snippet?

```rust
use std::future::Future;

async fn run_boxed(fut: Box<dyn Future<Output = i32>>) -> i32 {
    fut.await
}

fn main() {
    let _f = run_boxed(Box::new(async { 42 }));
}
```

- **A)** Kompiliert problemlos, weil `Box<T>` für jedes `T: Future` automatisch ebenfalls `Future` implementiert.
- **B)** Kompiliert nicht (`E0277`), weil `dyn Future<Output = i32>` nicht `Unpin` implementiert; zum Abwarten eines Trait-Objekts wird z. B. `Pin<Box<dyn Future<Output = i32>>>` (via `Box::pin(...)` oder `pin!(...)`) benötigt.
- **C)** Kompiliert nicht (`E0038`), weil das `Future`-Trait grundsätzlich nicht `dyn`-kompatibel ist und niemals als Trait Object genutzt werden kann.
- **D)** Kompiliert nicht, weil ein `async`-Block `async { 42 }` immer den Rückgabetyp `()` hat.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **B**

**Erklärung:** `Future` ist durchaus `dyn`-kompatibel (z. B. um unterschiedlich aufgebaute `async`-Blöcke gemeinsam in einem `Vec` zu speichern, §17.3 & §17.5). Allerdings verlangt `Future::poll` als Empfänger `self: Pin<&mut Self>`. `Box<F>` implementiert `Future` in der Standardbibliothek nur dann, wenn `F: Future + Unpin` gilt. Da ein allgemeines `dyn Future` potenziell selbstreferenziell ist und daher **nicht** automatisch `Unpin` implementiert, lehnt `rustc` `fut.await` mit `` `dyn Future<Output = i32>` cannot be unpinned `` ab. Mit `Pin<Box<dyn Future<Output = i32>>>` und `Box::pin(async { 42 })` (oder lokal mit `std::pin::pin!`) kompiliert der Code (§17.5).

</details>

### F17.5 `[Code-Lückentext]` — Das `Future`-Trait aus `std::future` implementieren
Ergänze die vier Lücken `/* (1) */` bis `/* (4) */`, damit `Countdown` das Standard-Trait `Future` korrekt implementiert: Solange der Zähler größer als `0` ist, soll er dekrementiert werden und das Future als „noch nicht fertig“ zurückkehren; bei `0` soll es `"Start!"` liefern.

```rust
use std::future::Future;
use std::pin::Pin;
use std::task::{Context, Poll};

struct Countdown(u8);

impl Future for Countdown {
    type /* (1) */ = &'static str;

    fn poll(mut self: /* (2) */, cx: &mut Context<'_>) -> Poll<Self::Output> {
        if self.0 > 0 {
            self.0 -= 1;
            cx.waker().wake_by_ref();
            /* (3) */
        } else {
            /* (4) */("Start!")
        }
    }
}
```

<details>
<summary>Lösung anzeigen</summary>

**Richtige Ausfüllung:**
- `/* (1) */`: `Output`
- `/* (2) */`: `Pin<&mut Self>`
- `/* (3) */`: `Poll::Pending`
- `/* (4) */`: `Poll::Ready`

**Vollständiger Code:**
```rust
impl Future for Countdown {
    type Output = &'static str;

    fn poll(mut self: Pin<&mut Self>, cx: &mut Context<'_>) -> Poll<Self::Output> {
        if self.0 > 0 {
            self.0 -= 1;
            cx.waker().wake_by_ref();
            Poll::Pending
        } else {
            Poll::Ready("Start!")
        }
    }
}
```

**Erklärung:** Das `Future`-Trait in `std::future` definiert den assoziierten Typ `type Output;` sowie die Methode `fn poll(self: Pin<&mut Self>, cx: &mut Context<'_>) -> Poll<Self::Output>;` (§17.5). Da `Countdown(u8)` keine internen Selbstreferenzen besitzt, implementiert es automatisch `Unpin`, sodass `self.0 -= 1` über `DerefMut` auf `mut self: Pin<&mut Self>` direkt erlaubt ist. `Poll::Pending` signalisiert, dass später erneut gepollt werden muss, während `Poll::Ready("Start!")` den fertigen Endwert liefert.

</details>

### F17.6 `[Bug-Suche / Code-Fix]` — Borrow-Lebensdauer eines `async`-Blocks
Warum lehnt der Borrow Checker die Funktion `make_len_future` ab, und wie behebt man den Fehler mit einer minimalen Änderung?

```rust
use std::future::Future;

fn make_len_future(text: String) -> impl Future<Output = usize> {
    async {
        text.len()
    }
}

fn main() {
    let _fut = make_len_future(String::from("Hallo Async"));
}
```

<details>
<summary>Lösung anzeigen</summary>

**Gefundener Fehler:**
Ein normaler `async { ... }`-Block erfasst verwendete Variablen nach Möglichkeit nur per Referenz – hier leiht er den lokalen Funktionsparameter `text` lediglich aus (`&text`). Weil Futures **lazy** sind, wird `text.len()` aber noch nicht innerhalb von `make_len_future` ausgeführt. Am Ende von `make_len_future` wird `text` gedroppt, während das zurückgegebene Future länger lebt (`E0373: async block may outlive the current function, but it borrows text`).

**Korrigierter Code:**
Durch `async move` übernimmt die Zustandsmaschine des Futures **Ownership** von `text` (§17.2):

```rust
use std::future::Future;

fn make_len_future(text: String) -> impl Future<Output = usize> {
    async move {
        text.len()
    }
}

fn main() {
    let _fut = make_len_future(String::from("Hallo Async"));
}
```

**Erklärung:** Genau wie bei `move`-Closures verschiebt `async move` die Ownership der erfassten Variablen in das generierte Future-Objekt (wichtig z. B. auch beim Senden über Async-Kanäle im Buch, damit Sender beim Ende des `async move`-Blocks gedroppt werden, §17.2).

</details>

### F17.7 `[Single Choice]` — Async/Tasks vs. Betriebssystem-Threads
Welche Faustregel empfiehlt das Rust-Buch (§17.6) für die Wahl zwischen Async/Tasks und klassischen OS-Threads?

- **A)** Async ersetzt OS-Threads in Rust vollständig, da Tasks sowohl bei reiner CPU-Last als auch bei I/O-Last immer schneller als Threads sind.
- **B)** OS-Threads eignen sich besser für stark parallelisierbare, **CPU-gebundene** Berechnungen, während Async/Tasks ihre Stärken bei stark nebenläufigen, **I/O-gebundenen** Aufgaben ausspielen – und beide Modelle lassen sich problemlos kombinieren.
- **C)** Async funktioniert nur auf Systemen mit einem vollwertigen Betriebssystem, während `std::thread` auch auf Bare-Metal-Embedded-Systemen ohne OS verfügbar ist.
- **D)** Sobald ein Programm `std::thread::spawn` nutzt, darf im selben Prozess keine Async-Runtime mehr gestartet werden.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **B**

**Erklärung:** Laut §17.6 haben beide Modelle komplementäre Stärken: Bei CPU-gebundener Arbeit (z. B. Videokodierung oder paralleler Datenverarbeitung auf mehreren Kernen) sind OS-Threads ideal, weil kein Runtime-/Task-Switching-Overhead ohne I/O-Wartezeiten anfällt. Bei I/O-gebundener Arbeit (tausende Netzwerkverbindungen, Timer, Nachrichtenströme) sind leichtgewichtige Async-Tasks deutlich speicher- und kontextwechseleffizienter (und funktionieren sogar auf Embedded-Systemen ohne OS-Threads). Zudem lassen sich Threads und Async über Kanäle (und Multi-Thread-Work-Stealing-Runtimes) frei kombinieren (§17.6).

</details>

### F17.8 `[Freitext]` — Selbstreferenzielle Futures, `Pin` und `Unpin`
Erkläre in 1–2 eigenen Sätzen, warum vom Compiler erzeugte `async`-Zustandsmaschinen vor dem Pollen mit `Pin` im Speicher fixiert werden müssen und welche Rolle das Marker-Trait `Unpin` dabei spielt.

<details>
<summary>Lösung anzeigen</summary>

**Musterantwort:**
Ein `async`-Block wird in eine Zustandsmaschine kompiliert, die über `.await`-Punkte hinweg Referenzen auf eigene lokale Felder enthalten kann (selbstreferenzielle Datenstruktur); würde ein solches Future nach dem ersten Pollen im Speicher verschoben, würden diese internen Zeiger auf ungültige alte Speicheradressen zeigen. `Pin` umschließt Zeigertypen und garantiert, dass der dahinterliegende Wert nicht mehr im Speicher verschoben wird, während das automatische Marker-Trait `Unpin` für „normale“ Typen ohne Selbstreferenzen signalisiert, dass sie trotz `Pin` gefahrlos verschoben werden dürfen.

**Bewertungs-Stichpunkte (für den Agenten):**
- `async`-Blöcke kompilieren zu Zustandsmaschinen, die über `.await`-Grenzen hinweg **selbstreferenziell** sein können (Zeiger/Referenzen auf eigene Felder, §17.5).
- Ein Verschieben (*Move*) im Speicher würde diese internen Referenzen ungültig machen (Dangling/Invalid Pointer).
- `Pin<P>` verhindert das Verschieben des Zielwerts hinter einem Zeiger (`&mut`, `Box` usw.).
- `Unpin` ist ein Marker-Trait (für die meisten Standardtypen automatisch implementiert), das anzeigt, dass ein Typ keine solchen Selbstreferenzen hat und daher auch hinter `Pin` sicher bewegt/ersetzt werden kann (selbstreferenzielle `async`-Futures sind `!Unpin`).

</details>

---

## Kapitel 18: Objektorientierte Programmierfeatures (*Object Oriented Programming Features*)
> **Buch-Abschnitte:** §18.1 – §18.3 | **Passende Rustlings:** –

### F18.1 `[Single Choice]` — Kapselung, Vererbung und Polymorphie in Rust
Wie setzt Rust die klassischen Konzepte objektorientierter Sprachen (Kapselung, Vererbung und Polymorphie) um?

- **A)** Rust unterstützt einfache Klassenvererbung von Struct-Feldern über das Schlüsselwort `extends`, verbietet aber Mehrfachvererbung.
- **B)** Rust bietet Kapselung über Module und `pub` vs. private Felder/Methoden, verzichtet bewusst auf Daten-/Struct-Vererbung und erreicht Code-Sharing sowie Polymorphie stattdessen über Traits (Default-Methoden, Generics mit Trait Bounds und Trait Objects).
- **C)** Alle Felder eines `pub struct` sind in Rust automatisch öffentlich, sodass Kapselung nur über Trait Objects möglich ist.
- **D)** Polymorphie existiert in Rust ausschließlich zur Compilezeit über Generics; Laufzeit-Polymorphie wird von der Sprache nicht unterstützt.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **B**

**Erklärung:** In Rust sind Felder eines Structs selbst bei `pub struct` standardmäßig privat, was saubere Kapselung (*Encapsulation*) von Invarianten ermöglicht (§18.1). Klassische Vererbung, bei der ein Kind-Struct Felder eines Eltern-Structs erbt, gibt es in Rust nicht. Für Code-Wiederverwendung dienen Default-Methoden auf Traits, und für Polymorphie nutzt Rust entweder Trait Bounds auf Generics (statisch) oder Trait Objects mit `dyn Trait` (dynamisch zur Laufzeit, §18.1–§18.2).

</details>

### F18.2 `[Kompiliert das?]` — Generischer `Screen<T: Draw>` mit verschiedenen Typen
Kompiliert dieses Programm?

```rust
trait Draw {
    fn draw(&self);
}

struct Button;
impl Draw for Button {
    fn draw(&self) { println!("Button"); }
}

struct Label;
impl Draw for Label {
    fn draw(&self) { println!("Label"); }
}

struct Screen<T: Draw> {
    components: Vec<T>,
}

fn main() {
    let screen = Screen {
        components: vec![Button, Label],
    };
    for c in &screen.components {
        c.draw();
    }
}
```

- **A)** Kompiliert und gibt `Button` sowie `Label` aus, da beide Typen das Trait `Draw` implementieren.
- **B)** Kompiliert nicht (`E0308: mismatched types`), weil ein generischer Typparameter `T` pro `Screen`-Instanz auf genau **einen** konkreten Typ festgelegt wird (`Vec<Button>` kann kein `Label` aufnehmen).
- **C)** Kompiliert nicht, weil `Vec<T>` keine Structs ohne Felder (*Unit-like Structs*) speichern kann.
- **D)** Kompiliert nur dann, wenn `struct Screen<T>` durch `where T: Draw + Clone` ergänzt wird.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **B**

**Erklärung:** Ein generischer Typ `Screen<T: Draw>` wird durch Monomorphisierung zur Compilezeit für jeweils **einen** konkreten Typ instanziiert – `components` ist damit homogen (entweder `Vec<Button>` **oder** `Vec<Label>`, niemals eine Mischung aus beiden, §18.2). Um eine **heterogene** Kollektion verschiedener `Draw`-Typen zur Laufzeit zu speichern, muss man Trait Objects verwenden: `components: Vec<Box<dyn Draw>>`.

</details>

### F18.3 `[Multiple Choice]` — Static Dispatch vs. Dynamic Dispatch
Welche Aussagen zum Unterschied zwischen Generics mit Trait Bounds (*Static Dispatch*) und Trait Objects wie `&dyn Trait` / `Box<dyn Trait>` (*Dynamic Dispatch*) sind richtig? *(Mehrere Antworten sind richtig)*

- **A)** Bei Generics erzeugt der Compiler per Monomorphisierung spezialisierten Code für jeden verwendeten konkreten Typ, sodass zur Compilezeit feststeht, welche Methode aufgerufen wird (*Static Dispatch*).
- **B)** Bei Trait Objects ermittelt das Programm erst zur Laufzeit über Zeiger im Trait Object (vtable-Lookup), welche konkrete Methodenimplementierung aufgerufen werden muss (*Dynamic Dispatch*).
- **C)** Dynamic Dispatch verhindert in der Regel das Inlining des Methodenrumpfs durch den Compiler, ermöglicht dafür aber heterogene Kollektionen wie `Vec<Box<dyn Draw>>`.
- **D)** Ein Trait Object wie `dyn Draw` hat eine zur Compilezeit bekannte, feste Größe und kann deshalb direkt ohne Zeiger oder Smart Pointer als Feld `component: dyn Draw` auf dem Stack gespeichert werden.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antworten:** **A, B, C**

**Erklärung:**
- **A, B und C sind richtig:** Monomorphisierung liefert Static Dispatch ohne Laufzeit-Lookup-Overhead und erlaubt Compiler-Optimierungen wie Inlining; Trait Objects nutzen Dynamic Dispatch über die vtable des Trait Objects, kosten einen kleinen Laufzeit-Indirektionsschritt, erlauben aber maximale Flexibilität mit gemischten Typen zur Laufzeit (§18.2).
- **D ist falsch:** `dyn Draw` ist ein *Dynamically Sized Type* (DST), da unterschiedliche Implementierer unterschiedlich groß sein können. Ein Trait Object muss daher **immer** hinter einem Zeiger stehen (z. B. `&dyn Draw` oder `Box<dyn Draw>`, §18.2 & §20.3).

</details>

### F18.4 `[Kompiliert das?]` — `dyn`-Kompatibilität (*Object Safety*) bei Rückgabetyp `Self`
Kompiliert dieser Code?

```rust
trait Duplicate {
    fn duplicate(&self) -> Self;
}

struct Dot;
impl Duplicate for Dot {
    fn duplicate(&self) -> Self {
        Dot
    }
}

fn main() {
    let items: Vec<Box<dyn Duplicate>> = vec![Box::new(Dot)];
    println!("{}", items.len());
}
```

- **A)** Kompiliert und gibt `1` aus, solange `duplicate()` nirgendwo aufgerufen wird.
- **B)** Kompiliert nicht (`E0038`), weil das Trait `Duplicate` nicht `dyn`-kompatibel (*object-safe*) ist: Die Methode `duplicate` gibt `Self` als Wert zurück, dessen konkrete Größe bei einem `dyn Duplicate` zur Compilezeit unbekannt ist.
- **C)** Kompiliert nicht, weil `Dot` zusätzlich `#[derive(Clone)]` benötigt.
- **D)** Kompiliert nur dann nicht, wenn mindestens zwei verschiedene Typen in `items` liegen.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **B**

**Erklärung:** Nicht jedes Trait kann als Trait Object (`dyn Trait`) verwendet werden – es muss die Regeln der **`dyn`-Kompatibilität** (*dyn compatibility*, früher *object safety* genannt) erfüllen (§18.2). Gibt eine Methode eines Traits `Self` als konkreten Wert zurück (wie auch `Clone::clone(&self) -> Self`) oder besitzt sie eigene generische Typparameter, kann der Compiler keinen gültigen vtable-Aufruf für `dyn Duplicate` erzeugen, weil er am Aufrufort nicht weiß, wie viel Stack-Speicher der unbekannte konkrete Rückgabetyp `Self` benötigt (`error[E0038]: the trait Duplicate is not dyn compatible`).

</details>

### F18.5 `[Code-Lückentext]` — Heterogene GUI-Komponenten mit Trait Objects
Fülle die drei Lücken `/* (1) */`, `/* (2) */` und `/* (3) */` aus, damit `Screen` beliebig viele unterschiedliche Typen speichern und zeichnen kann, die das Trait `Draw` implementieren.

```rust
trait Draw {
    fn draw(&self) -> &'static str;
}

struct Button;
impl Draw for Button {
    fn draw(&self) -> &'static str { "Button" }
}

struct SelectBox;
impl Draw for SelectBox {
    fn draw(&self) -> &'static str { "SelectBox" }
}

struct Screen {
    components: Vec</* (1) */>,
}

impl Screen {
    fn run(/* (2) */) {
        for comp in &self.components {
            print!("{} ", comp.draw());
        }
    }
}

fn main() {
    let s = Screen {
        components: vec![Box::new(Button), /* (3) */],
    };
    s.run();
}
```

<details>
<summary>Lösung anzeigen</summary>

**Richtige Ausfüllung:**
- `/* (1) */`: `Box<dyn Draw>`
- `/* (2) */`: `&self`
- `/* (3) */`: `Box::new(SelectBox)`

**Vollständiger Code:**
```rust
struct Screen {
    components: Vec<Box<dyn Draw>>,
}

impl Screen {
    fn run(&self) {
        for comp in &self.components {
            print!("{} ", comp.draw());
        }
    }
}

fn main() {
    let s = Screen {
        components: vec![Box::new(Button), Box::new(SelectBox)],
    };
    s.run();
}
```

**Erklärung:** `Vec<Box<dyn Draw>>` speichert Heap-allozierte Trait Objects derselben Zeigerbreite (Daten-Zeiger + vtable-Zeiger), wodurch `Button` und `SelectBox` gemeinsam im selben Vektor liegen können (§18.2). Beim Aufruf `Box::new(SelectBox)` wandelt Rust `Box<SelectBox>` automatisch per Unsized Coercion in `Box<dyn Draw>` um.

</details>

### F18.6 `[Bug-Suche / Code-Fix]` — Zustandsübergang im OOP-State-Pattern (`Option<Box<dyn State>>`)
Im klassischen State Pattern aus §18.3 konsumiert `request_review(self: Box<Self>)` den bisherigen Zustand per Value und liefert den neuen Zustand zurück. Warum kompiliert `Post::request_review` unten nicht, und wie lautet der idiomatische Fix?

```rust
trait State {
    fn request_review(self: Box<Self>) -> Box<dyn State>;
}

struct Draft;
struct PendingReview;

impl State for Draft {
    fn request_review(self: Box<Self>) -> Box<dyn State> {
        Box::new(PendingReview)
    }
}
impl State for PendingReview {
    fn request_review(self: Box<Self>) -> Box<dyn State> {
        self
    }
}

struct Post {
    state: Option<Box<dyn State>>,
}

impl Post {
    fn request_review(&mut self) {
        if let Some(s) = self.state {
            self.state = Some(s.request_review());
        }
    }
}
```

<details>
<summary>Lösung anzeigen</summary>

**Gefundener Fehler:**
`Post::request_review(&mut self)` hat nur eine mutable Referenz `&mut self`. Die Zeile `if let Some(s) = self.state` versucht jedoch, `Box<dyn State>` per Move aus `self.state` herauszubewegen (`E0507: cannot move out of self.state ... which is behind a mutable reference`), was `self.state` kurzzeitig uninitialisiert zurücklassen würde – und das verbietet Rust.

**Korrigierter Code:**
Mit `self.state.take()` wird der `Some(s)`-Wert herausgenommen und an seiner Stelle sofort ein gültiges `None` hinterlassen (§18.3):

```rust
impl Post {
    fn request_review(&mut self) {
        if let Some(s) = self.state.take() {
            self.state = Some(s.request_review());
        }
    }
}
```

**Erklärung:** Genau aus diesem Grund ist `state` im Buch (§18.3) überhaupt ein `Option<Box<dyn State>>` statt direkt `Box<dyn State>`: `Option::take(&mut self)` tauscht den Inhalt sicher gegen `None` aus, sodass wir Ownership von `Box<dyn State>` erhalten, `s.request_review()` aufrufen und danach `Some(...)` zurückschreiben können.

</details>

### F18.7 `[Single Choice]` — Klassisches State Pattern vs. Zustände im Typsystem (*Typestate*)
Am Ende von §18.3 baut das Buch den Blog-Workflow um, sodass jeder Zustand ein eigener Typ ist (`DraftPost` -> `PendingReviewPost` -> `Post`), wobei nur `Post` überhaupt eine `content(&self)`-Methode besitzt. Welchen entscheidenden Vorteil bietet dieser idiomatische Rust-Entwurf gegenüber dem OOP-State-Pattern?

- **A)** Man kann alle drei Post-Zustände weiterhin ohne Enum oder Trait Object im selben `Vec<Post>` mischen.
- **B)** Ungültige Operationen (wie das Abfragen von `content()` auf einem noch nicht freigegebenen Entwurf) werden bereits **zur Compilezeit** durch das Typsystem verhindert statt zur Laufzeit leere Strings zu liefern.
- **C)** `DraftPost` erbt automatisch alle Methoden von `Post`, überschreibt sie aber mit `panic!`.
- **D)** Der Code benötigt zwingend `unsafe`, spart dadurch aber das `Box<dyn State>`.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **B**

**Erklärung:** Wenn Zustände als eigenständige Typen kodiert werden (*Encoding States and Behavior as Types* / Typestate Pattern, §18.3) und Übergangsmethoden wie `fn request_review(self) -> PendingReviewPost` Ownership von `self` konsumieren, ist der alte Zustand nach dem Übergang nicht mehr nutzbar, und Methoden wie `content()` existieren auf `DraftPost` gar nicht erst. Logikfehler in der Zustandsreihenfolge fallen sofort als Compilerfehler auf, und das `Option<Box<dyn State>>` samt Dynamic Dispatch entfällt komplett.

</details>

### F18.8 `[Freitext]` — Wann Trait Objects statt Enums oder Generics?
Erkläre in 1–2 eigenen Sätzen, in welchem Szenario Trait Objects (`Box<dyn Trait>`) sowohl einem generischen `Vec<T>` als auch einem fest definierten `enum` überlegen sind, und welchen Preis man dafür zahlt.

<details>
<summary>Lösung anzeigen</summary>

**Musterantwort:**
Trait Objects sind ideal, wenn man zur Laufzeit Werte **unterschiedlicher Typen** gemeinsam verarbeiten möchte (heterogene Kollektion) **und** externe Nutzer einer Bibliothek eigene neue Typen hinzufügen können sollen, ohne den Bibliothekscode (wie bei einem abgeschlossenen `enum`) ändern zu müssen. Als Trade-off erfordert dies eine Zeiger-Indirektion sowie Dynamic Dispatch per vtable zur Laufzeit (kein Inlining) und setzt voraus, dass das Trait `dyn`-kompatibel ist.

**Bewertungs-Stichpunkte (für den Agenten):**
- **Vorteil gegenüber Generics (`Vec<T>`):** Erlaubt **heterogene** Typen in derselben Datenstruktur zur Laufzeit (§18.2).
- **Vorteil gegenüber `enum`:** Offene Erweiterbarkeit für neue Typen durch Bibliotheksnutzer (Open Set of Types, §18.2 / §18.3).
- **Trade-off / Kosten:** Dynamic Dispatch (vtable-Lookup zur Laufzeit, verhindert Inlining/Optimierungen), Zeiger-/Heap-Indirektion (z. B. `Box`) sowie Einschränkung auf `dyn`-kompatible Traits.

</details>

---

## Kapitel 19: Patterns und Matching (*Patterns and Matching*)
> **Buch-Abschnitte:** §19.1 – §19.3 | **Passende Rustlings:** `08_enums`

### F19.1 `[Single Choice]` — Match Guards und Erschöpfungsprüfung (*Exhaustiveness*)
Warum lehnt der Rust-Compiler die folgende Funktion `classify` mit dem Fehler `E0004: non-exhaustive patterns` ab, obwohl mathematisch jede `i32`-Zahl entweder `>= 0` oder `< 0` ist?

```rust
fn classify(n: i32) -> &'static str {
    match n {
        x if x >= 0 => "nicht-negativ",
        x if x < 0 => "negativ",
    }
}
```

- **A)** Weil `i32` in Rust neben Zahlen auch einen speziellen `NaN`-Zustand annehmen kann.
- **B)** Weil der Compiler bei der Exhaustiveness-Prüfung eines `match` beliebige boolesche Ausdrücke in Match Guards (`if ...`) nicht statisch daraufhin beweist, ob sie alle Fälle abdecken, und daher einen Arm ohne Guard (z. B. `_`) verlangt.
- **C)** Weil innerhalb eines `match` maximal ein einziger Arm einen Match Guard (`if ...`) besitzen darf.
- **D)** Weil Match Guards nur auf `Option` und `Result`, aber nicht auf primitiven Zahltypen wie `i32` erlaubt sind.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **B**

**Erklärung:** Sobald ein `match`-Arm einen **Match Guard** (`if Bedingung`) verwendet, kann der Bedingungsausdruck beliebige Laufzeitlogik oder Funktionsaufrufe enthalten. Der Rust-Compiler versucht bei der Erschöpfungsprüfung (*Exhaustiveness Checking*) nicht zu beweisen, dass mehrere `if`-Bedingungen zusammen alle erdenklichen Werte abdecken, sondern fordert einen abschließenden, unwiderlegbaren Fallback-Arm ohne Guard – hier also einfach `_ => "negativ"` als zweiten Arm (§19.3).

</details>

### F19.2 `[Kompiliert das?]` — Die Shadowing-Falle bei benannten Variablen in `match`
Kompiliert dieses Programm, und was gibt es aus?

```rust
fn main() {
    let x = Some(5);
    let y = 10;

    match x {
        Some(50) => print!("50 | "),
        Some(y) => print!("y={y} | "),
        _ => print!("default | "),
    }

    print!("outer y={y}");
}
```

- **A)** Kompiliert und gibt `default | outer y=10` aus, weil `x` (`Some(5)`) weder `Some(50)` noch `Some(10)` ist.
- **B)** Kompiliert und gibt `y=5 | outer y=10` aus, weil `Some(y)` im `match` eine **neue** Variable `y` einführt, die jedes `Some` matcht und das äußere `y` nur innerhalb des Arms überschattet.
- **C)** Kompiliert und gibt `y=5 | outer y=5` aus, weil das Pattern `Some(y)` die äußere Variable `y` überschreibt.
- **D)** Kompiliert nicht, weil `y` bereits im äußeren Scope existiert und im Pattern nicht erneut verwendet werden darf.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **B**

**Erklärung:** Das ist eine der bekanntesten Fallen beim Pattern Matching (§19.3, Listing 19-11): Ein `match`-Ausdruck öffnet für seine Arme einen neuen Scope. Steht im Pattern ein bloßer Variablenname wie `Some(y)`, vergleicht Rust **nicht** mit dem Wert der äußeren Variablen `y = 10`, sondern legt eine **neue Bindung `y`** an, die das äußere `y` innerhalb dieses Arms überschattet (*Shadowing*) und den inneren Wert `5` aufnimmt. Nach dem `match` gilt wieder das unveränderte äußere `y = 10`. Will man stattdessen wirklich gegen das äußere `y` vergleichen, nutzt man einen Match Guard: `Some(n) if n == y => ...` (§19.3).

</details>

### F19.3 `[Kompiliert das?]` — `_` vs. `_name` und Ownership-Moves
Kompiliert dieses Programm?

```rust
fn main() {
    let s = Some(String::from("Rust"));

    if let Some(_name) = s {
        println!("Gefunden!");
    }

    println!("{s:?}");
}
```

- **A)** Kompiliert und gibt `Gefunden!` sowie `Some("Rust")` aus, weil Variablen mit führendem Unterstrich (`_name`) genau wie `_` nichts binden.
- **B)** Kompiliert nicht (`E0382`), weil `_name` den `String` trotz führendem Unterstrich **bindet** und damit aus `s` herausbewegt (*partial move*), sodass `s` im `println!("{s:?}")` danach nicht mehr genutzt werden darf.
- **C)** Kompiliert und gibt `Gefunden!` sowie `None` aus, weil `if let` das `Option` automatisch leert.
- **D)** Kompiliert nicht, weil `if let` grundsätzlich keine `Option<String>` ohne `&s` akzeptiert.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **B**

**Erklärung:** Zwischen dem einzelnen Unterstrich `_` und einem mit Unterstrich beginnenden Namen `_name` besteht in Rust ein entscheidender semantischer Unterschied (§19.3):
- `_name` unterdrückt lediglich die Compiler-Warnung über eine unbenutzte Variable, **bindet den Wert aber trotzdem**! Da `String` nicht `Copy` ist, wird der `String` aus `s` nach `_name` verschoben (*partially moved*), und `println!("{s:?}")` schlägt fehl.
- Schreibt man hingegen `if let Some(_) = s`, findet **überhaupt keine Bindung und kein Move** statt, und `println!("{s:?}")` danach kompiliert problemlos!

</details>

### F19.4 `[Multiple Choice]` — Pattern-Orte und Pattern-Syntax
Welche der folgenden Aussagen zu Patterns in Rust treffen zu? *(Mehrere Antworten sind richtig)*

- **A)** Im Arm `4 | 5 | 6 if flag => ...` bezieht sich der Match Guard `if flag` auf **alle drei** Alternativen (`(4 | 5 | 6) if flag`), nicht nur auf `6`.
- **B)** Inklusive Bereichsmuster mit `..=` sind in Patterns nur für numerische Typen und `char` erlaubt (z. B. `1..=5` oder `'a'..='z'`).
- **C)** Patterns lassen sich auch direkt in Funktionssignaturen zum Destrukturieren verwenden, z. B. `fn print_point(&(x, y): &(i32, i32))`.
- **D)** Das Tupel-Pattern `(first, .., middle, .., last)` kompiliert, solange das Tupel mindestens drei Elemente hat.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antworten:** **A, B, C**

**Erklärung:**
- **A ist richtig:** Der `|`-Operator bindet im Pattern stärker als der Match Guard; `4 | 5 | 6 if flag` verhält sich wie `(4 | 5 | 6) if flag` (§19.3).
- **B ist richtig:** Bereichs-Patterns (`..=`) sind nur für Zahlen und `char`-Werte zulässig, da der Compiler zur Compilezeit prüfen muss, dass der Bereich nicht leer ist (§19.3).
- **C ist richtig:** Funktionsparameter sind vollwertige (unwiderlegbare) Pattern-Positionen (§19.1).
- **D ist falsch:** `..` darf in einem Tupel-Pattern **höchstens einmal** vorkommen (`(first, .., last)` ist gültig), da bei zwei `..` mehrdeutig wäre, wie viele Elemente vor bzw. nach `middle` übersprungen werden sollen (§19.3).

</details>

### F19.5 `[Bug-Suche / Code-Fix]` — Widerlegbares Pattern in einer `let`-Anweisung
Warum kompiliert `parse_positive` nicht, und wie lässt sich die Funktion idiomatisch mit `let...else` (§19.2) reparieren?

```rust
fn parse_positive(s: &str) -> Option<i32> {
    let Ok(n) = s.parse::<i32>();
    if n > 0 { Some(n) } else { None }
}

fn main() {
    println!("{:?}", parse_positive("42"));
}
```

<details>
<summary>Lösung anzeigen</summary>

**Gefundener Fehler:**
Eine normale `let`-Anweisung akzeptiert ausschließlich **unwiderlegbare** (*irrefutable*) Patterns, die für jeden möglichen Wert passen (§19.2). `Ok(n)` ist jedoch ein **widerlegbares** (*refutable*) Pattern, da `s.parse::<i32>()` auch `Err(_)` zurückgeben kann (`error[E0005]: refutable pattern in local binding`).

**Korrigierter Code:**
Mit `let...else` erhält das widerlegbare Pattern einen divergierenden Ausweg (z. B. `return None;`), falls der Wert `Err(_)` ist (§19.2):

```rust
fn parse_positive(s: &str) -> Option<i32> {
    let Ok(n) = s.parse::<i32>() else {
        return None;
    };
    if n > 0 { Some(n) } else { None }
}

fn main() {
    println!("{:?}", parse_positive("42"));
}
```

**Erklärung:** Der `else`-Block einer `let...else`-Anweisung muss zwingend divergieren (z. B. durch `return`, `break`, `continue` oder `panic!`), sodass `n` in den Zeilen nach dem `let...else` garantiert gebunden und gültig ist.

</details>

### F19.6 `[Code-Lückentext]` — `@`-Binding, `..` im Struct-Pattern und Match Guard
Ergänze die drei Lücken `/* (1) */`, `/* (2) */` und `/* (3) */`, sodass:
1. bei `Command::SetSpeed` geprüft wird, ob `rpm` im Bereich `1000..=5000` liegt, **und** der gematchte Wert gleichzeitig an die Variable `val` gebunden wird,
2. im dritten Arm bei `Command::Move` das Feld `y` im Struct-Pattern ignoriert und per Match Guard auf `x < 0` geprüft wird.

```rust
enum Command {
    SetSpeed { rpm: u32 },
    Move { x: i32, y: i32 },
}

fn describe(cmd: Command) -> String {
    match cmd {
        Command::SetSpeed { rpm: /* (1) */ 1000..=5000 } => format!("OK:{val}"),
        Command::SetSpeed { rpm } => format!("OUT:{rpm}"),
        Command::Move { x, /* (2) */ } /* (3) */ x < 0 => format!("LEFT:{x}"),
        Command::Move { x, y } => format!("MOVE:{x},{y}"),
    }
}
```

<details>
<summary>Lösung anzeigen</summary>

**Richtige Ausfüllung:**
- `/* (1) */`: `val @`
- `/* (2) */`: `..`
- `/* (3) */`: `if`

**Vollständiger Code:**
```rust
fn describe(cmd: Command) -> String {
    match cmd {
        Command::SetSpeed { rpm: val @ 1000..=5000 } => format!("OK:{val}"),
        Command::SetSpeed { rpm } => format!("OUT:{rpm}"),
        Command::Move { x, .. } if x < 0 => format!("LEFT:{x}"),
        Command::Move { x, y } => format!("MOVE:{x},{y}"),
    }
}
```

**Erklärung:**
- Mit `rpm: val @ 1000..=5000` prüft der `@`-Operator den Wert gegen das Bereichsmuster `1000..=5000` und bindet ihn bei Erfolg an `val` (§19.3).
- In einem Struct-Pattern ignoriert `..` alle übrigen, nicht explizit genannten Felder (hier `y`), und `if x < 0` ergänzt den Arm um einen Match Guard (§19.3).

</details>

### F19.7 `[Single Choice]` — Zweck des `@`-Operators in Patterns
Welches Problem löst der `@`-Operator in einem Pattern wie `Message::Hello { id: id_var @ 3..=7 }`?

- **A)** Er dereferenziert einen Raw Pointer direkt innerhalb eines `match`-Arms ohne `unsafe`.
- **B)** Er erlaubt es, einen Wert gleichzeitig gegen ein Muster (wie den Bereich `3..=7`) zu testen **und** denselben Wert in einer Variablen (`id_var`) für den Arm-Rumpf zu speichern.
- **C)** Er verhindert, dass ein Nicht-`Copy`-Wert aus dem gematchten Struct herausbewegt wird (automatisches `.clone()`).
- **D)** Er vergleicht das Feld `id` mit einer gleichnamigen Konstanten oder äußeren Variablen `id_var`.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **B**

**Erklärung:** Ohne `@` müsste man sich entscheiden: Schreibt man nur `id: 3..=7`, weiß man zwar, dass `id` im Bereich liegt, kennt aber im Arm-Rumpf die konkrete Zahl nicht (`id` ist nicht als Variable gebunden). Schreibt man nur `id`, bindet man jeden `i32`-Wert ohne Bereichstest (oder bräuchte einen separaten Match Guard). Das `@`-Binding vereint Musterprüfung und Variablenbindung in einem Schritt (§19.3).

</details>

### F19.8 `[Freitext]` — Refutable vs. Irrefutable Patterns
Erkläre in 1–2 eigenen Sätzen den Unterschied zwischen *irrefutable* (unwiderlegbaren) und *refutable* (widerlegbaren) Patterns in Rust und nenne jeweils mindestens ein Sprachkonstrukt, das sie verwendet.

<details>
<summary>Lösung anzeigen</summary>

**Musterantwort:**
Ein *irrefutable* Pattern (wie `x` oder `(a, b)`) passt garantiert auf jeden möglichen Wert seines Typs und wird dort verlangt, wo das Programm keinen Fehlerpfad für ein Nicht-Matchen hat – etwa bei einfachen `let`-Bindungen, `for`-Schleifen und Funktionsparametern. Ein *refutable* Pattern (wie `Some(x)` oder `Ok(v)`) kann für bestimmte Werte fehlschlagen (z. B. `None`) und wird in bedingten Konstrukten wie `if let`, `while let`, `let...else` und `match`-Armen eingesetzt.

**Bewertungs-Stichpunkte (für den Agenten):**
- **Irrefutable (unwiderlegbar):** Matcht **immer** für jeden möglichen Wert des Typs; verwendet in `let x = ...;`, `for`-Schleifen und Funktionsparametern (§19.1–§19.2).
- **Refutable (widerlegbar):** Kann zur Laufzeit **fehlschlagen** (nicht matchen); verwendet in `if let`, `while let`, `let...else` und `match`-Armen (§19.1–§19.2).

</details>

---

## Kapitel 20: Fortgeschrittene Features (*Advanced Features*)
> **Buch-Abschnitte:** §20.1 – §20.5 | **Passende Rustlings:** `21_macros`

### F20.1 `[Multiple Choice]` — Die fünf Superkräfte von `unsafe` Rust
Welche Aussagen zu `unsafe` Rust aus §20.1 sind korrekt? *(Mehrere Antworten sind richtig)*

- **A)** Das bloße **Erstellen** von Raw Pointern (`*const T` und `*mut T`, z. B. mit `&raw const` / `&raw mut` oder `as`) ist bereits in regulärem Safe Rust ohne `unsafe`-Block erlaubt; erst das **Dereferenzieren** (`*ptr`) erfordert `unsafe`.
- **B)** Innerhalb eines `unsafe { ... }`-Blocks wird der Borrow Checker für gewöhnliche Referenzen (`&T` und `&mut T`) vollständig abgeschaltet.
- **C)** Zu den fünf `unsafe`-Superkräften gehören neben dem Dereferenzieren von Raw Pointern: das Aufrufen einer `unsafe fn`, das Lesen/Schreiben einer `static mut`-Variablen, das Implementieren eines `unsafe trait` sowie der Zugriff auf Felder einer `union`.
- **D)** Eine Funktion, die intern einen sorgfältig abgesicherten `unsafe`-Block verwendet (wie `split_at_mut` in der Standardbibliothek), darf nach außen eine ganz normale, sichere Signatur ohne `unsafe fn` besitzen (*Safe Abstraction*).

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antworten:** **A, C, D**

**Erklärung:**
- **A ist richtig:** Einen Zeiger anzulegen richtet noch keinen Speicherschaden an – erst der Lese-/Schreibzugriff beim Dereferenzieren (`*r1`) kann auf ungültigen Speicher treffen und braucht `unsafe` (§20.1).
- **B ist falsch:** `unsafe` schaltet den Borrow Checker oder andere Typsicherheitsprüfungen von Rust **nicht** ab! Normale Referenzen werden in `unsafe`-Blöcken genauso streng geprüft wie außerhalb; `unsafe` schaltet ausschließlich die fünf Superkräfte frei (§20.1).
- **C und D sind richtig:** Genau diese fünf Operationen erfordern `unsafe`, und das Kapseln geprüfter `unsafe`-Operationen hinter einer sicheren API (wie `split_at_mut` mittels `assert!(mid <= len)` und `slice::from_raw_parts_mut`) ist ein zentrales Entwurfsmuster in Rust (§20.1).

</details>

### F20.2 `[Single Choice]` — Associated Types vs. Generics bei Traits
Warum definiert das `Iterator`-Trait den Elementtyp als **Associated Type** (`trait Iterator { type Item; ... }`) anstatt als generischen Typparameter (`trait Iterator<T> { ... }`)?

- **A)** Weil Associated Types im Gegensatz zu Generics automatisch Dynamic Dispatch erzwingen.
- **B)** Weil bei `trait Iterator<T>` ein einzelner Typ `Counter` das Trait mehrfach für verschiedene Typen `T` implementieren könnte (`Iterator<u32>`, `Iterator<String>`, …), sodass bei jedem `counter.next()` Typannotationen nötig wären – mit `type Item` gibt es pro Typ höchstens **eine** `Iterator`-Implementierung.
- **C)** Weil generische Traits in Rust keine Methoden mit `&mut self` enthalten dürfen.
- **D)** Weil Associated Types im Gegensatz zu Generics nur für primitive `Copy`-Typen eingesetzt werden können.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **B**

**Erklärung:** Ein generisches Trait `trait Iterator<T>` ließe sich auf demselben Typ `Counter` beliebig oft mit unterschiedlichen Typargumenten implementieren. Dann wüsste der Compiler bei `counter.next()` ohne explizite Typannotation nicht, *welche* `Iterator<T>`-Implementierung gemeint ist (§20.2). Mit einem Associated Type (`type Item`) kann `Iterator` für `Counter` nur genau einmal implementiert werden, was Aufrufe eindeutig und prägnant hält.

</details>

### F20.3 `[Kompiliert das?]` — Type Aliases (`type`) und der Never-Typ (`!`)
Kompiliert dieses Programm, und was gibt es gegebenenfalls aus?

```rust
type Score = i32;

fn sum_valid(items: &[&str]) -> Score {
    let mut total: i32 = 0;
    for s in items {
        let val: Score = match s.parse::<i32>() {
            Ok(num) => num,
            Err(_) => continue,
        };
        total += val;
    }
    total
}

fn main() {
    print!("{}", sum_valid(&["10", "oops", "25"]));
}
```

- **A)** Kompiliert und gibt `35` aus: `Score` ist nur ein Typ-Synonym für `i32` (kein eigener Typ), und `continue` hat den Never-Typ `!`, der im `match` zu `i32` koerziert.
- **B)** Kompiliert nicht, weil `total += val` einen `i32` und einen `Score` ohne explizite Typumwandlung (`val as i32`) kombiniert.
- **C)** Kompiliert nicht, weil `Ok(num)` den Typ `i32` liefert, `Err(_) => continue` aber den Typ `()` hat (`mismatched types` im `match`).
- **D)** Kompiliert, bricht die Funktion `sum_valid` bei `"oops"` sofort ab und gibt `10` aus.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **A**

**Erklärung:** Dieses Beispiel verbindet zwei Konzepte aus §20.3:
1. **Type Aliases:** `type Score = i32;` erzeugt **keinen** neuen, eigenständigen Typ (anders als das Newtype Pattern `struct Score(i32);`), sondern lediglich ein Synonym – für den Compiler ist `Score` überall identisch mit `i32`.
2. **Never Type (`!`):** Ausdrücke wie `continue`, `break`, `return` oder `panic!` kehren nie mit einem Wert zurück und besitzen den speziellen Typ `!` (*never type*). Da `!` niemals einen Laufzeitwert erzeugt, darf er in `match`-Armen zu jedem beliebigen anderen Typ (hier `i32` / `Score`) koerzieren (§20.3). `"oops"` wird übersprungen und `10 + 25 = 35` ausgegeben.

</details>

### F20.4 `[Kompiliert das?]` — Mehrere `impl Fn`-Rückgaben im selben `Vec`
Kompiliert dieses Programm aus §20.4?

```rust
fn add_one() -> impl Fn(i32) -> i32 {
    |x| x + 1
}

fn add_offset(n: i32) -> impl Fn(i32) -> i32 {
    move |x| x + n
}

fn main() {
    let fns = vec![add_one(), add_offset(10)];
    println!("{}", fns[0](5) + fns[1](5));
}
```

- **A)** Kompiliert und gibt `21` (`6 + 15`) aus, weil beide Funktionen exakt denselben Rückgabetyp `impl Fn(i32) -> i32` haben.
- **B)** Kompiliert nicht (`E0308: mismatched types`), weil jede Funktion mit `-> impl Trait` ihren eigenen, unterschiedlichen **opaken Typ** erzeugt (und jede Closure einen eigenen anonymen Typ besitzt); für einen gemeinsamen `Vec` braucht man z. B. `Box<dyn Fn(i32) -> i32>`.
- **C)** Kompiliert nicht, weil Closures in Rust grundsätzlich niemals aus Funktionen zurückgegeben werden können.
- **D)** Kompiliert, sobald man `move` vor `|x| x + n` in `add_offset` entfernt.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **B**

**Erklärung:** Jede Closure in Rust hat ihren eigenen, vom Compiler generierten anonymen konkreten Typ. Schreibt man `-> impl Fn(i32) -> i32`, erzeugt der Compiler für jede Funktion einen eigenen **opaken Typ** (*opaque type*, §20.4, Listing 20-33). Obwohl beide das gleiche Trait implementieren, haben `add_one()` und `add_offset(10)` unterschiedliche konkrete Typen ( Letzteres speichert zudem `n: i32` in seiner Umgebung!) und passen nicht gemeinsam in einen homogenen `Vec<T>`. Gibt man stattdessen Trait Objects `Box<dyn Fn(i32) -> i32>` zurück, kompiliert der Vektor problemlos (§20.4, Listing 20-34).

</details>

### F20.5 `[Bug-Suche / Code-Fix]` — Mehrdeutige assoziierte Funktion ohne `self`
Das folgende Programm soll `"puppy"` (aus der Implementierung des Traits `Animal` für `Dog`) ausgeben. Warum kompiliert `Animal::baby_name()` nicht (und warum würde `Dog::baby_name()` das falsche Ergebnis liefern)? Gib den korrigierten Aufruf an!

```rust
trait Animal {
    fn baby_name() -> String;
}

struct Dog;

impl Dog {
    fn baby_name() -> String {
        String::from("Spot")
    }
}

impl Animal for Dog {
    fn baby_name() -> String {
        String::from("puppy")
    }
}

fn main() {
    println!("{}", Animal::baby_name());
}
```

<details>
<summary>Lösung anzeigen</summary>

**Gefundener Fehler:**
`Animal::baby_name()` ist eine assoziierte Funktion **ohne `self`-Parameter**. Da beliebig viele Typen `Animal` implementieren könnten, weiß Rust bei `Animal::baby_name()` nicht, *welche* Implementierung aufgerufen werden soll (`E0790: cannot call associated function on trait without specifying the corresponding impl type`). Ein Aufruf von `Dog::baby_name()` würde wiederum die direkt auf `Dog` definierte Funktion aufrufen und `"Spot"` statt `"puppy"` ausgeben.

**Korrigierter Code:**
Mit der **Fully Qualified Syntax** (`<Type as Trait>::function(...)`) wird dem Compiler explizit mitgeteilt, dass `Animal`s Implementierung für `Dog` gemeint ist (§20.2):

```rust
fn main() {
    println!("{}", <Dog as Animal>::baby_name());
}
```

**Erklärung:** Die allgemeine Form `<Type as Trait>::function(receiver_if_method, next_arg, ...)` löst jede Namenskollision zwischen gleichnamigen Methoden oder assoziierten Funktionen ohne `self` eindeutig auf (§20.2).

</details>

### F20.6 `[Code-Lückentext]` — `?Sized`, Funktionszeiger `fn` und Enum-Konstruktoren
Fülle die drei Lücken `/* (1) */`, `/* (2) */` und `/* (3) */` aus, sodass:
1. `inspect_unsized` auch Referenzen auf *Dynamically Sized Types* wie `str` (beim Aufruf mit `"ok"`) akzeptiert,
2. `apply_ctor` einen konkreten Funktionszeiger (kein generisches Trait) entgegennimmt und in `main` direkt mit dem Varianten-Konstruktor von `Status::Code` aufgerufen wird.

```rust
#[derive(Debug)]
enum Status {
    Code(u32),
}

fn inspect_unsized<T: /* (1) */ + std::fmt::Debug>(val: &T) {
    print!("{val:?} ");
}

fn apply_ctor(f: /* (2) */(u32) -> Status, code: u32) -> Status {
    f(code)
}

fn main() {
    inspect_unsized("ok");
    let s = apply_ctor(/* (3) */, 200);
    let Status::Code(c) = s;
    print!("{c}");
}
```

<details>
<summary>Lösung anzeigen</summary>

**Richtige Ausfüllung:**
- `/* (1) */`: `?Sized`
- `/* (2) */`: `fn`
- `/* (3) */`: `Status::Code`

**Vollständiger Code:**
```rust
fn inspect_unsized<T: ?Sized + std::fmt::Debug>(val: &T) {
    print!("{val:?} ");
}

fn apply_ctor(f: fn(u32) -> Status, code: u32) -> Status {
    f(code)
}

fn main() {
    inspect_unsized("ok");
    let s = apply_ctor(Status::Code, 200);
    let Status::Code(c) = s;
    print!("{c}");
}
```

**Erklärung:**
- Jede generische Funktion in Rust hat implizit den Bound `T: Sized`. Mit `T: ?Sized` („`T` kann `Sized` sein oder auch nicht“) lockert man diese Vorgabe, sodass `val: &T` auch `&str` (`T = str`) entgegennehmen kann (§20.3).
- `fn(u32) -> Status` (mit kleinem `f`) ist der konkrete Funktionszeiger-Typ (der zugleich alle drei Closure-Traits `Fn`, `FnMut` und `FnOnce` implementiert), und jede Tupel-Enum-Variante wie `Status::Code` erzeugt automatisch eine Konstruktorfunktion, die direkt als Funktionszeiger übergeben werden kann (§20.4).

</details>

### F20.7 `[Single Choice]` — Deklarative vs. Prozedurale Makros
Worin unterscheiden sich deklarative Makros (`macro_rules!`) und prozedurale Makros in Rust laut §20.5?

- **A)** `macro_rules!`-Makros werden erst zur Laufzeit interpretiert, während prozedurale Makros zur Compilezeit ausgeführt werden.
- **B)** `macro_rules!` arbeitet per Pattern Matching auf Rust-Syntaxstrukturen (ähnlich einem `match`), während die drei Arten prozeduraler Makros (Custom `#[derive]`, Attribute-like und Function-like) in einem eigenen Crate mit `proc-macro = true` definiert werden müssen und per Rust-Code einen `TokenStream` in einen `TokenStream` transformieren.
- **C)** Prozedurale Makros gibt es ausschließlich für `#[derive(...)]`; funktionsähnliche Aufrufe mit `!` (wie `sql!(...)`) sind immer `macro_rules!`-Makros.
- **D)** Im Gegensatz zu Funktionen müssen Makros immer eine exakt feste Anzahl an Argumenten akzeptieren.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **B**

**Erklärung:** Beide Makrofamilien expandieren **zur Compilezeit** und können – anders als normale Rust-Funktionen – u. a. eine variable Anzahl von Argumenten verarbeiten (z. B. `vec![1, 2, 3]`, §20.5). Deklarative Makros (`macro_rules!`, exportiert mit `#[macro_export]`) vergleichen den übergebenen Code gegen Regeln und ersetzen ihn durch Vorlagen. Prozedurale Makros existieren in drei Varianten (*Custom `#[derive]`*, *Attribute-like* und *Function-like*), müssen in einem dedizierten `proc-macro`-Crate liegen und verarbeiten `TokenStream`-Eingaben programmatisch mit beliebigem Rust-Code (§20.5).

</details>

### F20.8 `[Freitext]` — Orphan Rule und Newtype Pattern
Erkläre in 1–2 eigenen Sätzen, warum Rust `impl std::fmt::Display for Vec<String>` in deinem eigenen Crate verbietet und wie das *Newtype Pattern* dieses Problem ohne Laufzeit-Overhead löst.

<details>
<summary>Lösung anzeigen</summary>

**Musterantwort:**
Die *Orphan Rule* erlaubt eine Trait-Implementierung nur dann, wenn entweder das Trait oder der Zieltyp im aktuellen Crate definiert ist – bei `Display` und `Vec` stammen jedoch beide aus der Standardbibliothek. Mit dem *Newtype Pattern* wickelt man den Vektor in ein lokales Tupel-Struct ein (z. B. `struct Wrapper(Vec<String>);`), wodurch ein neuer, lokaler Typ entsteht, für den `Display` implementiert werden darf und den der Compiler zur Laufzeit ohne Zusatzspeicher wegoptimiert.

**Bewertungs-Stichpunkte (für den Agenten):**
- **Orphan Rule:** Verhindert Konflikte durch fremde Implementierungen, weil weder `fmt::Display` noch `Vec<T>` im eigenen Crate lokal definiert sind (§10.2 / §20.2).
- **Newtype Pattern:** Lokales Tuple-Struct wie `struct Wrapper(Vec<String>);` erzeugt für den Compiler einen eigenständigen lokalen Typ (§20.2 / §20.3).
- **Zero-Cost:** Der Wrapper existiert nur zur Compilezeit (kein Laufzeit-Performance-Overhead; bei Bedarf kann `Deref` ergänzt werden, um Methoden des inneren Typs verfügbar zu machen).

</details>

---

## Kapitel 21: Abschlussprojekt: Multithreaded-Webserver (*Final Project: Building a Multithreaded Web Server*)
> **Buch-Abschnitte:** §21.1 – §21.3 | **Passende Rustlings:** –

### F21.1 `[Single Choice]` — Aufbau von HTTP/1.1-Requests und -Responses
Der Webserver in §21.1 liest Zeilen über einen `BufReader::new(&stream)` von einem `TcpStream` und schreibt eine HTTP-Antwort zurück. Welches Format beschreibt die erste Zeile eines HTTP-Requests und den Aufbau einer gültigen HTTP/1.1-Response mit Text-Body korrekt?

- **A)** Request-Zeile: `HTTP/1.1 GET /` — Response: Statuszeile, direkt gefolgt vom HTML-Body ohne Leerzeile.
- **B)** Request-Zeile: `Method Request-URI HTTP-Version` (z. B. `GET / HTTP/1.1`) — Response: Statuszeile (`HTTP/1.1 200 OK`), Header-Zeilen (wie `Content-Length: ...`), getrennt durch `\r\n\r\n` (eine Leerzeile) vom eigentlichen Message-Body.
- **C)** `TcpListener` parst HTTP/1.1 in der Standardbibliothek automatisch in ein `std::net::HttpRequest`-Struct.
- **D)** HTTP/1.1 verlangt zwingend binäre Längenpräfixe statt Textzeilen mit `\r\n`.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **B**

**Erklärung:** HTTP/1.1 ist ein textbasiertes Protokoll auf Basis von CRLF-Zeilenumbrüchen (`\r\n`, §21.1). Die erste Zeile eines Requests hat die Form `Method Request-URI HTTP-Version\r\n` (z. B. `GET / HTTP/1.1`). Eine Response besteht aus der Statuszeile (`HTTP/1.1 200 OK\r\n`), null oder mehr Headern (wie `Content-Length: 123\r\n`), einer weiteren `\r\n`-Sequenz als leerer Trennzeile (`\r\n\r\n`) und anschließend dem HTML-/Text-Body (§21.1).

</details>

### F21.2 `[Single Choice]` — Warum ein begrenzter `ThreadPool` statt `thread::spawn` pro Verbindung?
Warum baut Kapitel 21 einen `ThreadPool` mit fester Anzahl an Worker-Threads, anstatt für jeden eingehenden TCP-Request einfach direkt `thread::spawn(|| handle_connection(stream))` aufzurufen?

- **A)** Weil `TcpStream` das Trait `Send` nicht implementiert und daher nicht in `thread::spawn` verschoben werden kann.
- **B)** Weil das Betriebssystem maximal vier Threads pro Rust-Prozess zulässt.
- **C)** Weil unbegrenztes Erzeugen eines neuen OS-Threads pro Request den Server anfällig für Denial-of-Service-Angriffe (DoS) und Ressourcenerschöpfung macht, während ein fester `ThreadPool` die maximale Anzahl gleichzeitig aktiver Threads begrenzt.
- **D)** Weil `thread::spawn` nur Funktionen ohne Parameter akzeptiert und keine Variablen per `move` erfassen kann.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **C**

**Erklärung:** Würde für jede eingehende Anfrage blind ein neuer Betriebssystem-Thread gestartet, könnte ein Angreifer (oder eine Lastspitze) mit tausenden gleichzeitigen Requests den Arbeitsspeicher und Scheduler des Systems lahmlegen (*Denial of Service*, §21.2). Ein `ThreadPool` hält eine feste, kontrollierte Anzahl bereits gestarteter Worker-Threads bereit, die Aufträge nacheinander aus einer gemeinsamen Warteschlange abarbeiten.

</details>

### F21.3 `[Multiple Choice]` — `Job`-Typalias und geteilter `mpsc::Receiver`
Im `ThreadPool` aus §21.2 werden Jobs über `type Job = Box<dyn FnOnce() + Send + 'static>;` und einen `Arc<Mutex<mpsc::Receiver<Job>>>` an die Worker verteilt. Welche Aussagen dazu sind richtig? *(Mehrere Antworten sind richtig)*

- **A)** `FnOnce()` ist das passende Closure-Trait für `Job`, weil jeder Worker eine empfangene Request-Closure genau **einmal** aufruft.
- **B)** Die Bounds `Send` und `'static` sind erforderlich, weil der `Job` vom Hauptthread in einen Worker-Thread übertragen wird und beliebig lange leben kann.
- **C)** `Arc<Mutex<mpsc::Receiver<Job>>>` ist nötig, weil `std::sync::mpsc` *Multiple Producer, **Single** Consumer* ist: Der einzige `Receiver` kann nicht geklont werden, sondern muss per `Arc` zwischen allen Workern geteilt und beim `.recv()` per `Mutex` exklusiv gesperrt werden.
- **D)** `Arc<mpsc::Receiver<Job>>` ohne `Mutex` würde genauso kompilieren, weil `mpsc::Receiver<T>` in der Standardbibliothek `Sync` implementiert.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antworten:** **A, B, C**

**Erklärung:**
- **A und B sind richtig:** Analog zur Signatur von `thread::spawn` wird jede Job-Closure einmalig in einem anderen Thread ausgeführt und braucht daher `FnOnce() + Send + 'static` (§21.2).
- **C ist richtig und D ist falsch:** `mpsc::Receiver<T>` ist bewusst **nicht** `Sync` (Single Consumer!). Damit mehrere Worker-Threads sicher abwechselnd Jobs aus demselben Kanal entnehmen können, teilt `Arc` die Ownership zwischen den Threads und `Mutex` stellt sicher, dass immer nur ein Worker gleichzeitig auf den Empfänger zugreift (§21.2).

</details>

### F21.4 `[Kompiliert das?]` — Die subtile `while let`-Mutex-Falle im Worker
Kompiliert dieses Programm (das die alternative Worker-Schleife aus Listing 21-21 nachstellt), und was gibt es aus?

```rust
use std::sync::{Arc, Mutex, mpsc};
use std::thread;
use std::time::{Duration, Instant};

type Job = Box<dyn FnOnce() + Send + 'static>;

fn main() {
    let (tx, rx) = mpsc::channel::<Job>();
    let rx = Arc::new(Mutex::new(rx));
    let mut handles = Vec::new();

    for _ in 0..2 {
        let rx = Arc::clone(&rx);
        handles.push(thread::spawn(move || {
            while let Ok(job) = rx.lock().unwrap().recv() {
                job();
            }
        }));
    }

    let start = Instant::now();
    for _ in 0..2 {
        tx.send(Box::new(|| thread::sleep(Duration::from_millis(120)))).unwrap();
    }
    drop(tx);
    for h in handles {
        h.join().unwrap();
    }
    print!("serial={}", start.elapsed() >= Duration::from_millis(240));
}
```

- **A)** Kompiliert und gibt `serial=false` aus, weil die beiden Worker-Threads die zwei 120-ms-Jobs parallel in zusammen ~120 ms ausführen.
- **B)** Kompiliert und gibt `serial=true` aus: Bei `while let` wird der temporäre `MutexGuard` aus `rx.lock()` erst **am Ende des Schleifenblocks** gedroppt – also bleibt der Lock während `job()` gehalten und alle Jobs laufen streng seriell!
- **C)** Kompiliert nicht, weil ein `MutexGuard` nicht während eines fremden Closure-Aufrufs (`job()`) aktiv sein darf.
- **D)** Kompiliert, führt aber beim `drop(tx)` garantiert zu einem Deadlock.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **B**

**Erklärung:** Das ist die berühmte Lebensdauer-Feinheit aus §21.2 (Listing 21-21): `Mutex` hat keine explizite `unlock()`-Methode, sondern gibt die Sperre frei, sobald der `MutexGuard` gedroppt wird. Bei einer einfachen `let`-Anweisung (`let message = rx.lock().unwrap().recv();`) werden alle temporären Werte der rechten Seite sofort am Semikolon gedroppt – **bevor** `job()` startet! Bei `while let` (ebenso wie bei `if let` und `match` über denselben Ausdruck) bleiben temporäre Werte aus dem Kopfausdruck jedoch bis zum **Ende des zugehörigen Blocks** am Leben. Dadurch hält Worker 1 den Mutex für die vollen 120 ms von `job()`, während Worker 2 am `rx.lock()` blockiert – die Parallelität des Servers ist ruiniert!

</details>

### F21.5 `[Bug-Suche / Code-Fix]` — `JoinHandle::join` in `Drop::drop(&mut self)`
Warum kompiliert diese erste `Drop`-Implementierung für `ThreadPool` (§21.3) nicht, und wie behebt man das Ownership-Problem sauber?

```rust
use std::thread;

struct Worker {
    id: usize,
    thread: thread::JoinHandle<()>,
}

struct ThreadPool {
    workers: Vec<Worker>,
}

impl Drop for ThreadPool {
    fn drop(&mut self) {
        for worker in &mut self.workers {
            println!("Shutting down worker {}", worker.id);
            worker.thread.join().unwrap();
        }
    }
}
```

<details>
<summary>Lösung anzeigen</summary>

**Gefundener Fehler:**
`JoinHandle::join(self)` konsumiert den `JoinHandle` **per Value** (braucht Ownership). In `Drop::drop(&mut self)` haben wir über `for worker in &mut self.workers` jedoch nur eine mutable Referenz `&mut Worker` und dürfen `worker.thread` nicht einfach herausbewegen (`E0507: cannot move out of worker.thread which is behind a mutable reference`).

**Korrigierter Code:**
Man speichert `thread` im `Worker` als `Option<thread::JoinHandle<()>>` (beim Start mit `Some(...)` befüllt) und entnimmt das Handle in `drop` per `.take()` (§21.3):

```rust
use std::thread;

struct Worker {
    id: usize,
    thread: Option<thread::JoinHandle<()>>,
}

struct ThreadPool {
    workers: Vec<Worker>,
}

impl Drop for ThreadPool {
    fn drop(&mut self) {
        for worker in &mut self.workers {
            println!("Shutting down worker {}", worker.id);
            if let Some(thread) = worker.thread.take() {
                thread.join().unwrap();
            }
        }
    }
}
```

**Erklärung:** `Option::take(&mut self)` verschiebt den Wert aus `Some(thread)` heraus und hinterlässt ein gültiges `None` im `Worker`, sodass `thread.join()` mit voller Ownership aufgerufen werden kann (§21.3).

</details>

### F21.6 `[Code-Lückentext]` — Parallele Worker-Schleife und Graceful Shutdown
Ergänze die vier Methodenaufrufe `/* (1) */` bis `/* (4) */`, damit:
- die Worker den Mutex-Lock vor der Ausführung von `job()` wieder freigeben und sich bei geschlossenem Kanal (`Err(_)`) sauber beenden,
- `Drop` zuerst den `Sender` schließt und danach auf alle Worker-Threads wartet.

```rust
use std::sync::{Arc, Mutex, mpsc};
use std::thread;

type Job = Box<dyn FnOnce() + Send + 'static>;

struct ThreadPool {
    sender: Option<mpsc::Sender<Job>>,
    workers: Vec<Option<thread::JoinHandle<()>>>,
}

impl ThreadPool {
    fn spawn_worker(rx: Arc<Mutex<mpsc::Receiver<Job>>>) -> thread::JoinHandle<()> {
        thread::spawn(move || loop {
            let message = rx./* (1) */().unwrap()./* (2) */();
            match message {
                Ok(job) => job(),
                Err(_) => break,
            }
        })
    }
}

impl Drop for ThreadPool {
    fn drop(&mut self) {
        drop(self.sender./* (3) */());
        for worker in &mut self.workers {
            if let Some(handle) = worker.take() {
                handle./* (4) */().unwrap();
            }
        }
    }
}
```

<details>
<summary>Lösung anzeigen</summary>

**Richtige Ausfüllung:**
- `/* (1) */`: `lock`
- `/* (2) */`: `recv`
- `/* (3) */`: `take`
- `/* (4) */`: `join`

**Vollständiger Code:**
```rust
impl ThreadPool {
    fn spawn_worker(rx: Arc<Mutex<mpsc::Receiver<Job>>>) -> thread::JoinHandle<()> {
        thread::spawn(move || loop {
            let message = rx.lock().unwrap().recv();
            match message {
                Ok(job) => job(),
                Err(_) => break,
            }
        })
    }
}

impl Drop for ThreadPool {
    fn drop(&mut self) {
        drop(self.sender.take());
        for worker in &mut self.workers {
            if let Some(handle) = worker.take() {
                handle.join().unwrap();
            }
        }
    }
}
```

**Erklärung:** Durch `let message = rx.lock().unwrap().recv();` wird der temporäre `MutexGuard` direkt am Semikolon gedroppt, sodass andere Worker neue Jobs annehmen können, während `job()` läuft (§21.2). In `drop` entnimmt `self.sender.take()` den `Sender` aus dem `Option`, `drop(...)` schließt den Kanal (wodurch `recv()` in allen Workern `Err` liefert und `break` auslöst), und `handle.join()` wartet auf das saubere Ende jedes Worker-Threads (§21.3).

</details>

### F21.7 `[Kompiliert das?]` — Der `'static`-Bound bei `ThreadPool::execute`
Kompiliert dieser Aufruf einer `execute`-Funktion mit denselben Trait Bounds wie `ThreadPool::execute` (§21.2)?

```rust
fn execute<F>(f: F)
where
    F: FnOnce() + Send + 'static,
{
    std::thread::spawn(f).join().unwrap();
}

fn main() {
    let response = String::from("HTTP/1.1 200 OK");
    execute(|| {
        println!("{response}");
    });
}
```

- **A)** Kompiliert und gibt `HTTP/1.1 200 OK` aus, weil `.join()` noch vor dem Ende von `main` abgeschlossen ist.
- **B)** Kompiliert nicht, weil `String` das Trait `Send` nicht implementiert.
- **C)** Kompiliert nicht (`E0373`), weil die Closure `response` ohne `move` nur per Referenz ausleiht und damit den `'static`-Lifetime-Bound von `execute` verletzt.
- **D)** Kompiliert nicht, weil `FnOnce()` grundsätzlich keine Variablen aus dem umgebenden Scope erfassen darf.

<details>
<summary>Lösung anzeigen</summary>

**Richtige Antwort:** **C**

**Erklärung:** Der Compiler prüft den Aufruf von `execute` ausschließlich anhand seiner Signatur `F: FnOnce() + Send + 'static` (nicht anhand des Rumpfs mit `.join()`). Ohne `move` erfasst die Closure `|| println!("{response}")` nur eine Referenz `&response` mit lokaler Lifetime aus `main` und erfüllt daher `F: 'static` nicht (`closure may outlive the current function, but it borrows response`). Mit `execute(move || { println!("{response}"); })` wandert der `String` selbst per Ownership in die Closure, und da ein besessener `String` keine kurzlebigen Referenzen enthält, erfüllt die Closure `Send + 'static` (§21.2).

</details>

### F21.8 `[Freitext]` — Warum `drop(self.sender.take())` zwingend vor `thread.join()` stehen muss
Erkläre in 1–2 eigenen Sätzen, was beim Herunterfahren des `ThreadPool` passieren würde, wenn man in `Drop::drop` vergessen würde, `self.sender` **vor** der `thread.join()`-Schleife zu droppen.

<details>
<summary>Lösung anzeigen</summary>

**Musterantwort:**
Solange `self.sender` noch existiert, bleibt der `mpsc`-Kanal geöffnet, sodass die Worker-Threads in ihrer Endlosschleife bei `rx.recv()` dauerhaft auf den nächsten Job warten. Ein Aufruf von `thread.join()` im Hauptthread würde dann endlos blockieren (**Deadlock**), weil die Worker niemals `Err` von `recv()` erhalten und ihre Schleife nie mit `break` verlassen.

**Bewertungs-Stichpunkte (für den Agenten):**
- `mpsc::Receiver::recv()` blockiert so lange, bis entweder eine Nachricht eintrifft **oder** alle zugehörigen `Sender` gedroppt wurden (§21.3).
- Bleibt `self.sender` bis nach der `join()`-Schleife am Leben, kehrt `recv()` nie mit `Err` zurück.
- Die Worker-Schleife (`loop`) endet nie, und `thread.join()` blockiert den herunterfahrenden Thread unendlich lange (Deadlock / Hängen beim Shutdown).

</details>
