# skm-marketplace

**English** | [한국어](README.ko.md)

A personal Claude plugin marketplace that bundles every skill I use into four plugins by purpose: wiki, coding, career, general.
Add it once and the same skills are available in the Claude app, Claude Code, and on any other machine.

## Install

**Claude app (web, desktop, mobile)**
Customize → Plugins → Add marketplace → `shinkm1104/skm-marketplace`, then install the plugins you need.

**Claude Code**
```
/plugin marketplace add shinkm1104/skm-marketplace
/plugin install career-skills@skm-marketplace
```

**Local folder (Claude Code / Codex without plugins)**
Copy any skill folder from `plugins/<plugin>/skills/` into `~/.claude/skills/`.
Use either the plugin or the local folder on a given machine, not both, to avoid duplicate skills.

## Plugins

### wiki-skills — wiki
Skills for my Obsidian LLM wiki (vault `llm-wiki`).

| Skill | What it does |
|---|---|
| wiki-save | Saves new material or conversation content as wiki notes and updates index/log |
| wiki-ask | Answers questions from the wiki: JD matching, resume material, interview answers |
| wiki-check | Health check: orphan notes, broken links, unsourced numbers, naming violations |
| morning-plan | Writes today's daily plan into `03_기록` |

### dev-skills — coding
| Skill | What it does |
|---|---|
| ponytail | Forces the simplest working solution (YAGNI); lite / full / ultra |
| harness-loop-graph | Sets up a Harness-Loop-Graph agent workflow with evidence-based completion |
| how | Explains how code works and where things should live |
| why | Digs up design rationale and history from code, issues and docs |
| teach | Combines `how` and `why` into one plain explanation |
| impeccable | Frontend design critique, audit and polish (23 commands) |
| graphify | Turns a codebase or documents into a queryable knowledge graph |

### career-skills — career
| Skill | What it does |
|---|---|
| hiring-prep-doc-feedback | Research-based feedback on resume, cover letter and portfolio |
| hiring-prep-interview | Analyzes a job posting and builds a tailored interview question set |
| hiring-prep-coding-test | Researches a company's coding test and builds a practice plan |
| hiring-sim-resume-review | ATS and recruiter screening simulation |
| hiring-sim-resume-redteam | Finds the points an interviewer would attack, checking numbers, GitHub and blog links |
| hiring-sim-portfolio-review | Evaluates portfolio quality and technical decisions |
| hiring-sim-portfolio-redteam | Interviewer-view red team for portfolios |
| hiring-sim-interview | Simulates technical, behavioral and executive interviews |
| hiring-sim-coding-test | Sets company-style problems and grades submitted code |
| hiring-sim-pipeline | Runs a company's whole hiring process end to end |
| kevin-feedback | Resume feedback in a fixed reviewer voice |
| portfolio-build | Builds an HTML slide portfolio from resume, PDFs and images |

### general-skills — general purpose
| Skill | What it does |
|---|---|
| interview-me | Interviews you one question at a time, with a guess attached, until your real intent is confirmed; also digs out resume and interview experience |
| grill-me | Relentless interview that stress-tests a plan or design round by round, with a recommended answer for each question (from mattpocock/skills; depends on grilling) |
| grilling | The interview engine that grill-me calls: design-tree questioning until shared understanding (from mattpocock/skills) |
| feynman-junior | A junior-developer persona that tests your explanation with curious questions |
| side-project-pm | Business-minded PM review of side-project ideas, PRDs and launches |
| ruthless-productivity-trainer | Blunt, accurate feedback on goals, priorities and execution plans |
| agent-reach | Gives agents access to web platforms and sessions |
| course-creator | Creates and runs adaptive learning courses with a tutor loop |
| study-notes | Turns unfamiliar concepts into a phone-friendly study page: real openly licensed figures with Korean labels, links to your own project, implementation notes and a self-check |

## Adding a skill
1. Pick the plugin by purpose (wiki / coding / career / general) and put the skill folder in `plugins/<plugin>/skills/<skill-name>/` (it must contain `SKILL.md`).
2. Fit its description and category to the existing skills, then list it in both READMEs.
3. Bump `version` in that plugin's `.claude-plugin/plugin.json`.
4. Push, then update the marketplace in the app (or `/plugin marketplace update skm-marketplace`).

## Notes
- career-skills: the shared `hiring-common/` folder is copied into each hiring-* skill so it resolves inside a plugin.
- impeccable: the macOS binary (`scripts/bin/darwin-arm64`) is not included.
- course-creator: the `dogfood/` example courses are not included.
- portfolio-build needs `pip install pymupdf` for PDF image extraction.
