<h1 align="center">andrealb022 · Agent Skills</h1>

<p align="center">
  A catalog of agent skills for everyday work and life. <b>Add it once, install only what you need.</b>
  <br>
  Each skill lives in its own repository. This one just ties them together.
</p>

<p align="center">
  <a href="#english">English</a> · <a href="#italiano">Italiano</a>
</p>

<p align="center">
  <a href="https://github.com/andrealb022/skills/actions/workflows/ci.yml"><img src="https://github.com/andrealb022/skills/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT license">
</p>

---

## English

### Skills

| Skill | What it does | Repository |
|---|---|---|
| **Prism Brainstorm** | Generates many genuinely different ideas, or turns a vague idea into a short brief you approve before anything gets built. | [prism-brainstorm](https://github.com/andrealb022/prism-brainstorm) |
| **Deadline Keeper** | Turns your documents into a calendar of deadlines with reminders, including dates nobody prints (inspections, ID renewals, taxes). Any country, full rule pack for Italy. | [deadline-keeper](https://github.com/andrealb022/deadline-keeper) |
| **Spending Lens** | Turns your bank exports into an offline report: spending by category, subscriptions and price increases, bank costs, anomalies, possible 730 deductions. Built for Italian banks. | [spending-lens](https://github.com/andrealb022/spending-lens) |
| **Oral Exam Coach** | Prepares you for oral exams from your own material: topic map, flashcards (Anki or HTML), mock exams with follow-up questions, a grade out of 30 or 10, and progress across sessions. | [oral-exam-coach](https://github.com/andrealb022/oral-exam-coach) |

**Skills I contribute to**

Created and owned by their authors. I'm a contributor, and I list them here because I use them and help improve them.

| Skill | What it does | Author | Repository |
|---|---|---|---|
| **Organize** | Tidies your computer your way: a short onboarding, folders emptied or sorted into sections, smart renaming, big-file archiving, Docker and cache cleanup. Asks before every action. | [Attilio Di Vicino](https://github.com/Attilio-Di-Vicino) | [organize-skill](https://github.com/Attilio-Di-Vicino/organize-skill) |

Skills from other authors are pinned to a reviewed commit, so their changes reach this catalog only after a check.

My four skills are also on [Agensi](https://agensi.io), the skill marketplace for Claude Code, Codex, Cursor and other agents, with one-click install and automatic updates.

### Installation

<details open>
<summary><b>Claude Code: whole catalog (recommended)</b></summary>

Add the catalog once:

```text
/plugin marketplace add andrealb022/skills
```

Then install the skills you want:

```text
/plugin install prism-brainstorm@andrealb022-skills
/plugin install deadline-keeper@andrealb022-skills
/plugin install spending-lens@andrealb022-skills
/plugin install oral-exam-coach@andrealb022-skills
/plugin install organize@andrealb022-skills
```

Run `/plugin` to browse the catalog, and `/plugin marketplace update andrealb022-skills`
to pick up new skills.
</details>

<details>
<summary><b>claude.ai, Claude Desktop, Cursor, Codex, Gemini CLI and other agents</b></summary>

Each skill's repository has its own instructions: a zip for claude.ai and
Claude Desktop, and `npx skills add` for other agents. Follow the links in the
table above.
</details>

### How it's organised

```text
andrealb022/skills              ← this repo: the catalog (.claude-plugin/marketplace.json)
 ├── andrealb022/prism-brainstorm   one repo per skill, with its own
 └── …                              README, tests, releases and issues
```

Keeping each skill in its own repository means separate issues, releases and
stars. The catalog gives you a single place to install them from.

### Adding a skill to the catalog

1. The skill's repository needs `.claude-plugin/plugin.json` and `skills/<name>/SKILL.md`.
2. Add an entry to `.claude-plugin/marketplace.json` with a `github` source. For a skill by another author, set `author` and pin `sha` to the commit you reviewed.
3. Add a row to the table above and an install line in both languages.
4. Run the checks:

```bash
python3 scripts/validate.py       # catalog checks (also run in CI, and weekly)
claude plugin validate .          # official Claude Code validation
```

### License

[MIT](LICENSE) © andrealb022

---

## Italiano

### Skill

| Skill | Cosa fa | Repository |
|---|---|---|
| **Prism Brainstorm** | Genera tante idee davvero diverse, oppure trasforma un'idea vaga in un breve documento da approvare prima di iniziare. | [prism-brainstorm](https://github.com/andrealb022/prism-brainstorm) |
| **Deadline Keeper** | Trasforma i tuoi documenti in un calendario di scadenze con promemoria, anche quelle che nessuno scrive (revisione, rinnovo documenti, tasse). Per ogni Paese, con un pacchetto completo per l'Italia. | [deadline-keeper](https://github.com/andrealb022/deadline-keeper) |
| **Spending Lens** | Trasforma gli export della banca in un report offline: spese per categoria, abbonamenti e aumenti, costi bancari, anomalie, possibili detrazioni 730. Pensato per le banche italiane. | [spending-lens](https://github.com/andrealb022/spending-lens) |
| **Oral Exam Coach** | Ti prepara all'orale dal tuo materiale: mappa degli argomenti, flashcard (Anki o HTML), interrogazioni con domande di approfondimento, voto in trentesimi o decimi e progressi tra le sessioni. | [oral-exam-coach](https://github.com/andrealb022/oral-exam-coach) |

**Skill a cui contribuisco**

Create e gestite dai rispettivi autori. Io sono un contributor e le includo perché le uso e aiuto a migliorarle.

| Skill | Cosa fa | Autore | Repository |
|---|---|---|---|
| **Organize** | Mette ordine nel computer come vuoi tu: un breve onboarding, cartelle svuotate o divise in sezioni, rinomina intelligente, archiviazione dei file grandi, pulizia di Docker e cache. Chiede conferma prima di ogni azione. | [Attilio Di Vicino](https://github.com/Attilio-Di-Vicino) | [organize-skill](https://github.com/Attilio-Di-Vicino/organize-skill) |

Le skill di altri autori sono bloccate su un commit verificato: le loro modifiche arrivano nel catalogo solo dopo un controllo.

Le mie quattro skill sono anche su [Agensi](https://agensi.io), il marketplace di skill per Claude Code, Codex, Cursor e altri agenti, con installazione in un clic e aggiornamenti automatici.

### Installazione

<details open>
<summary><b>Claude Code: tutto il catalogo (consigliato)</b></summary>

Aggiungi il catalogo una volta sola:

```text
/plugin marketplace add andrealb022/skills
```

Poi installa le skill che ti servono:

```text
/plugin install prism-brainstorm@andrealb022-skills
/plugin install deadline-keeper@andrealb022-skills
/plugin install spending-lens@andrealb022-skills
/plugin install oral-exam-coach@andrealb022-skills
/plugin install organize@andrealb022-skills
```

Con `/plugin` sfogli il catalogo, e con `/plugin marketplace update andrealb022-skills`
ricevi le nuove skill.
</details>

<details>
<summary><b>claude.ai, Claude Desktop, Cursor, Codex, Gemini CLI e altri agenti</b></summary>

Ogni skill ha le sue istruzioni nella propria repository: uno zip per claude.ai
e Claude Desktop, e `npx skills add` per gli altri agenti. Segui i link nella
tabella sopra.
</details>

### Com'è organizzato

```text
andrealb022/skills              ← questa repo: il catalogo (.claude-plugin/marketplace.json)
 ├── andrealb022/prism-brainstorm   una repo per ogni skill, con README,
 └── …                              test, release e issue propri
```

Tenere ogni skill nella sua repository significa issue, release e stelle
separate. Il catalogo ti dà un unico punto da cui installarle.

### Aggiungere una skill al catalogo

1. La repository della skill deve avere `.claude-plugin/plugin.json` e `skills/<nome>/SKILL.md`.
2. Aggiungi una voce in `.claude-plugin/marketplace.json` con una sorgente `github`. Per la skill di un altro autore, indica `author` e blocca `sha` sul commit che hai verificato.
3. Aggiungi una riga alla tabella e la riga di installazione in entrambe le lingue.
4. Esegui i controlli:

```bash
python3 scripts/validate.py       # controlli sul catalogo (anche in CI e ogni settimana)
claude plugin validate .          # validazione ufficiale di Claude Code
```

### Licenza

[MIT](LICENSE) © andrealb022
