<div align="center">

# Paper-WorkFlow

<img src="assets/readme-hero.png" alt="Paper-WorkFlow — empirical research orchestration from question to auditable submission package" width="100%" />

<br/>

![Pipeline](https://img.shields.io/badge/pipeline-Stage_0%E2%80%939-4F46E5?style=flat&labelColor=0D1117)
![Gates](https://img.shields.io/badge/gates-method_%2B_draft_quality-4F46E5?style=flat&labelColor=0D1117)
[![Rigor](https://img.shields.io/badge/rigor-44%2F44_executable_gates-16A34A?style=flat&labelColor=0D1117)](RIGOR.md)
[![CI](https://github.com/brycewang-stanford/Paper-WorkFlow/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/brycewang-stanford/Paper-WorkFlow/actions/workflows/ci.yml)
![State](https://img.shields.io/badge/state-schema_v14-4F46E5?style=flat&labelColor=0D1117)
![Type](https://img.shields.io/badge/type-meta--orchestrator-4F46E5?style=flat&labelColor=0D1117)
![Runs on](https://img.shields.io/badge/runs_on-Claude_%C2%B7_Codex_%C2%B7_Cursor_%C2%B7_Gemini-4F46E5?style=flat&labelColor=0D1117&logo=anthropic&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-4F46E5?style=flat&labelColor=0D1117)

<h3>10 stages&nbsp;&nbsp;·&nbsp;&nbsp;47 skills&nbsp;&nbsp;·&nbsp;&nbsp;2 hard gates&nbsp;&nbsp;·&nbsp;&nbsp;3 analysis backends&nbsp;&nbsp;·&nbsp;&nbsp;1 auditable workspace</h3>

<br/>

[30-Second Fit Check](#30-second-fit-check)&nbsp;·&nbsp;[Mental Model](#mental-model)&nbsp;·&nbsp;[Entry Points](#entry-points)&nbsp;·&nbsp;[Quickstart](#quickstart)&nbsp;·&nbsp;[Research Standards](#research-standards)&nbsp;·&nbsp;[Outputs](#workspace-outputs)&nbsp;·&nbsp;[中文说明](README.md)

<h2>You bring a research direction; it delivers an auditable empirical-paper engine.</h2>

<sub>From ideation, data, identification, estimation, exhibits, writing, polishing, de-slopping and mock review, all the way to a submission package<br/>— captured in a single resumable, auditable workspace.</sub>

<br/>

<table>
  <tr>
    <td align="center">
      <a href="https://github.com/brycewang-stanford/StatsPAI"><img src="assets/statspai-logo.png" alt="StatsPAI" width="300" /></a>
    </td>
    <td width="56"></td>
    <td align="center">
      <a href="https://sccei.fsi.stanford.edu/reap"><img src="assets/stanford-reap-logo.png" alt="Stanford REAP · Center on China's Economy and Institutions" width="320" /></a>
    </td>
  </tr>
</table>

<sub><strong>Stanford REAP × StatsPAI</strong> · An academic–industrial AI toolkit for empirical research · Paper-WorkFlow is its manuscript-level orchestrator</sub>

</div>

`Paper-WorkFlow` is a meta-orchestrator. It does not reimplement the underlying research skills. It routes each stage to the right local skill, subagent, method gate, reproducibility artifact, and human decision point.

The old 30-page PDF lecture has been folded into this README. The durable content is now maintained as text: the eight-stage teaching map, the 47-skill map, the DiD teaching checklist, the exhibit standards, and the writing/review/submission path. The PDF file itself is no longer part of the package.

## From an idea or data to Word

Ask the agent to use this repository, identify the research question and supplied materials, and produce a complete
DOCX with exhibits, references, executed analysis code, reproduction commands, and explicit remaining gaps.
Idea entry starts with literature, data feasibility, and design; raw-data entry starts with sample and measurement audits;
existing-result entry rebuilds the evidence chain and uses an honest retrospective disclosure instead of backdated preregistration.

External child skills are optional enhancements. A standalone checkout can follow the
[built-in execution route](references/runtime-fallbacks.md) with the main agent. Actual data access, literature evidence,
and an appropriate statistical backend remain necessary. `pw check` audits the current state; `pw exit N` requires
stage work to be complete; `pw final` requires every submission obligation. A built document is not proof of submission readiness.

Maintainers can run `python3 evals/run_acceptance.py --require-pandoc` to execute synthetic raw data through estimation,
independent numerical verification, exhibits, and DOCX, including negative cases for stale files, unresolved citations,
retrospective contradictions, and incomplete submissions. This tests software integration, not manuscript quality or acceptance rates.


## 30-Second Fit Check

| Confirm first | What it means |
|---|---|
| **What it is** | A meta-orchestrator: `Stage 0-9`, two hard gates, and one workspace route existing skills, analysis backends, and subagents. It is not a monolithic app that reimplements every research capability. |
| **Where you can start** | Not only from a one-line idea. A proposal, cleaned dataset, regression results, `main.tex`, or reviewer comments can enter at the matching stage. |
| **What it does not promise** | “End to end” describes workflow coverage. It does not guarantee data access, statistical significance, valid identification, gate passage, or publication; failures must remain auditable. |

For a complete run, use the [parent repository](https://github.com/brycewang-stanford/Auto-Empirical-Research-Skills), which contains the 47 orchestrated sub-skills. Stage 9 can also use [Awesome Journal Skills (AJS)](https://github.com/brycewang-stanford/Awesome-Journal-Skills) as an optional adapter for journal-specific fit, house style, and submission preflight. AJS is not included in the 47 built-in skills and never replaces official journal rules or the research gates. A standalone clone can execute the built-in references with the main agent; external sub-skills are optional enhancements. Data access, literature-search capability, and an appropriate Python/StatsPAI, Stata, or R backend are still required. Authors remain responsible for data compliance, identification validity, factual citations, and the submission decision.

## Mental Model

<p align="center"><img src="assets/workflow-flow.svg" alt="Animated Paper-WorkFlow pipeline: a token travels Stage 0 to 9, lights the Method Gate and Draft Gate, and logs every specification in the spec-search ledger" width="100%" /></p>


An empirical paper is not just prose. It is an auditable research system: design, data provenance, identification assumptions, estimation scripts, tables, figures, draft, reviewer response, and replication package must agree with each other.

Paper-WorkFlow turns that system into:

- `Stage 0-9`: setup, routing, data, identification, exhibits, drafting, polishing, de-slopping, review, and submission.
- Two hard gates: a Method Gate after Stage 3 and a Draft Quality Gate after Stage 7.
- Two pre-stages that must happen *inside* their parent stage: `1L` builds the literature corpus before novelty is scored, and `2.5` locks the primary specification before the first estimate exists.
- A scope tier (`draft` / `working-paper` / `submission`) that fixes which gates a finished run owes, orthogonal to the interaction tier.
- A resumable workspace controlled by `00_meta/workflow_state.json`.
- A first-class analysis backend choice for Python/StatsPAI, Stata, or R.
- A compact pipeline dashboard plus a claim-integrity audit for citation, number, and wording faithfulness.
- A replication contract tracked through `REPLICATION.md`, `DAS.md`, `run_all.sh`, and `workflow_state.json.replication_pack`.

The core rule is simple: call existing skills instead of rewriting them. The orchestrator is valuable because it gives each skill the right input, at the right time, with the right context boundary.

```mermaid
flowchart TD
    IDEA(["One-sentence research idea"]):::io
    IDEA --> A

    subgraph A ["① CONCEIVE"]
      direction LR
      S1["<b>Stage 1 · Topic & Design</b><br/>idea-finder → novelty-check<br/>→ significance → proposal"]
      S1L["<b>Stage 1L · Literature Base</b><br/>build the corpus once; reuse it for<br/>novelty, related work, citation audit"]
      S1L --> S1
    end

    subgraph B ["② EVIDENCE"]
      direction LR
      S2["<b>Stage 2</b><br/>Data<br/>fetch + clean"] --> S25{"<b>Stage 2.5</b><br/>Design Lock<br/>fix the spec before any result"} --> S3["<b>Stage 3</b><br/>Identification & Estimation<br/>DiD/IV/RDD/SC…"] --> MG{"Method Gate<br/>design register · evidence bundle"} --> S4["<b>Stage 4</b><br/>Tables & Figures<br/>publication-grade exhibits"]
    end

    subgraph C ["③ COMPOSE"]
      direction LR
      S5["<b>Stage 5</b><br/>First draft<br/>main.tex"] --> S6["<b>Stage 6</b><br/>Structural polish<br/>paragraph level and above"] --> S7["<b>Stage 7</b><br/>Language de-slop<br/>sentence level · numbers inert"]
    end

    subgraph D ["④ SUBMIT"]
      direction LR
      S8["<b>Stage 8</b><br/>Simulated review & revision<br/>referee + response"] --> S9["<b>Stage 9</b><br/>Journal selection & submission<br/>shortlist + cover letter"]
    end

    A --> B --> C
    C --> QG{"Draft Quality Gate<br/>7-dimension scorecard"}
    QG -.->|below bar · auto-rework| C
    QG ==>|pass = draft that cleared the gate| D
    D --> PAPER(["Manuscript and submission materials · main.tex + package"]):::io

    classDef io fill:#4F46E5,stroke:#312E81,color:#fff,font-weight:bold;
    classDef gate fill:#FFF7ED,stroke:#D97706,color:#7C2D12,font-weight:bold,stroke-width:2px;
    class MG,QG gate;
    style A fill:#F8FAFC,stroke:#CBD5E1,color:#0F172A
    style B fill:#F8FAFC,stroke:#CBD5E1,color:#0F172A
    style C fill:#F8FAFC,stroke:#CBD5E1,color:#0F172A
    style D fill:#F8FAFC,stroke:#CBD5E1,color:#0F172A
```

> [!IMPORTANT]
> **Two hard gates, not vibes.** A Method Gate fires after Stage 3 (identification + robustness) and a Draft Quality Gate after Stage 7 (writing + reproducibility). Either failure routes back to the weakest stage automatically. Passing both means the draft cleared the workflow's own checks; the author still reviews it before any submission. Stage 0 (Intake & Setup) runs silently up front: workspace, entry routing, interaction tier, state file.

## Why an Orchestrator, Not Another Writing Tool

| Typical AI writing tool | Paper-WorkFlow |
|---|---|
| Polishes / continues one passage | Runs the whole pipeline from topic to submission |
| You must remember the next step | `workflow_state.json` tracks progress; resume from any breakpoint |
| One model grinds through everything | Multi-agent + context protection: subagents write to disk, return short summaries |
| Prone to fabricating results on long tasks | Truth-first: citation checks, data fetching, and econometric robustness go through verifiable tools |
| Sprints to the end no matter what | Fails backward: broken parallel trends / weak instruments trigger fallbacks, flagged in red |

## From Lecture Map To Executable Workflow

The lecture version presented eight teaching stages. The current skill keeps that teaching path but implements it as a stricter `Stage 0-9` execution protocol.

| Lecture stage | Current execution stage | Core question | Main skills and artifacts |
|---|---|---|---|
| 1. Ideation | Stage 1 | Is the question novel, important, and identifiable? | `econfin-idea-finder`, `novelty-check`, `significance-search` -> topic card |
| 2. Design | Stage 1 | Are the causal question, counterfactual, variation, and target journal clear? | `econfin-proposal`, `journal-digest` -> `proposal.md` |
| 3. Data | Stage 2 | Are sources, keys, frequency, cleaning rules, and the estimation sample reproducible? | `data-fetcher`, `data-cleaning` -> `clean.parquet`, `codebook.md`, `sample_audit.md`, data log |
| 4. Estimation | Stage 3 | Where does the counterfactual come from, and are the sample/estimand, design card, and evidence bundle complete? | **Backend router**: Python/StatsPAI by default, or Stata `.do`, or R/fixest/Quarto + design-specific skills -> `analysis_backend.md`, `sample_audit.md`, `design_register.md`, `method_gate.md`, `evidence_ledger.md` |
| 5. Tables/Figures | Stage 4 | Can reviewers read the result and identification logic quickly? | Backend-native Word/Excel/LaTeX tables and PDF/PNG figures: StatsPAI, Stata `esttab`/`outreg2`, or R `modelsummary`/Quarto |
| 6. Writing | Stage 5-7 | Is the draft complete, restrained, citation-faithful, and free of AI residue? | `paper-writer`, `paper-pipeline`, `readability` / `fix-chinese` -> `main.tex`, quality scorecard |
| 7. Review | Stage 8 | What would a reviewer attack before submission? | `referee-report`, `paper-referee-revise` -> referee report, response letter, revised draft |
| 8. Submission | Stage 9 | Is the journal fit right, and is the package complete? | `paper-submission` -> optional AJS journal adapter -> `reference-verify` -> shortlist, journal-specific preflight, cover letter, submission package |

Cross-cutting tools include `web-research` / `arxiv` for literature, `stata` / `stats` for estimation support, `reference-verify` for citation checks, and `markitdown` / `md-to-docx` for document conversion.

## Architecture

| Layer | Responsibility | Key artifacts |
|---|---|---|
| Orchestration | Entry routing, resumability, dashboard, handoff, subagent dispatch, stage gates | `workflow_state.json`, `entry_routing.md`, `stage_passport.md`, `pipeline_status.md`, `handoff/`, `logs/stage_<N>.md` |
| Evidence | Data, sample/estimand audit, identification design, analysis backend, estimation, robustness, method evidence, claim governance | `analysis_backend.md`, `sample_audit.md`, `design_register.md`, `method_gate.md`, `evidence_ledger.md`, `main_results.json`, `robustness/` |
| Manuscript | Exhibits, draft, polish, de-slop, claim/citation integrity audit, simulated review, submission materials | `main.tex`, `quality_scorecard.md`, `claim_integrity_audit.md`, `response_letter.md`, `journal_shortlist.md` |

The method layer is governed by [research-grade-methods.md](references/research-grade-methods.md). It turns modern applied econometrics and causal-inference expectations into stage-level evidence requirements: staggered DiD, RDD, Synthetic DiD, DML, EconML/DoubleML, GRF, DoWhy refuters, PyFixest, and replication-policy checks all have explicit artifacts and fallback rules. [design-gate-cards.md](references/design-gate-cards.md) converts those requirements into 14 reviewer-facing gate cards -- including randomised designs (RCT / field experiment) and survey experiments / conjoint -- each with required artifacts, hard fails, and claim-downgrade rules.

[empirical-audit.md](references/empirical-audit.md) makes the Stage 2-3 sample contract explicit: raw-to-clean-to-estimation sample attrition, treated/control counts, treatment timing, missingness/balance/overlap, and cluster/weight choices must be recorded in `sample_audit.md` before the Method Gate can pass.

Stages 3-4 now start with the backend router in [analysis-backends.md](references/analysis-backends.md): **Python/StatsPAI** is the default, **Stata** uses `00.2-Full-empirical-analysis-skill_Stata` for `.do` files and `reghdfe`/`ivreg2`/`csdid`/`esttab`/`outreg2`, and **R** uses `00.3-Full-empirical-analysis-skill_R` for tidyverse, `fixest`, `did`, `grf`, `modelsummary`, and Quarto. The default StatsPAI route is documented in [statspai-analysis.md](references/statspai-analysis.md): MCP handles design adjudication, fitting, diagnostics, robustness self-checks, and citations; the package handles publication-grade bundles. All three backends share the same Method Gate.

## The 47-Skill Map

Paper-WorkFlow orchestrates the research action; the underlying action comes from the parent repository's `67-econfin-workflow-toolkit/` and related skill collections.

| Capability group | Representative skills | Workflow role |
|---|---|---|
| Ideation and design | `econfin-idea-finder`, `novelty-check`, `significance-search`, `journal-digest`, `econfin-proposal` | Turn an interest into an executable proposal |
| Data | `data-fetcher`, `data-cleaning` | Build an auditable analysis table |
| Estimation | **Python/StatsPAI, Stata, or R backends**, plus `ols-regression`, `panel-data`, `iv-estimation`, `did-analysis`, `rdd-analysis`, `synthetic-control`, `time-series`, `ml-causal` | Generate method-specific evidence |
| Tables and figures | StatsPAI `regtable`/`collect`, Stata `esttab`/`outreg2`, R `modelsummary`/Quarto, `table`, `figure` | Produce publication-grade exhibits |
| Writing and polishing | `paper-writer`, `paper-style`, `paper-polish`, `paper-self-revise`, `paper-pipeline`, `readability` | Move from draft to journal-specific manuscript |
| Review and citations | `referee-report`, `paper-referee-revise`, `reference-verify` | Simulate review, revise, and verify references |
| Submission | `paper-submission` + optional AJS adapter | Build the shortlist, run an exact-match AJS journal preflight when available, then prepare the cover letter and submission materials |
| Cross-cutting tools | `web-research`, `arxiv`, `agent-browser`, `markitdown`, `md-to-docx`, `fix-chinese`, `marp-slides-creator`, `chinese-ppt` | Search, conversion, Chinese cleanup, and presentation support |

## Research Standards

Finishing stages is not enough. The workflow enforces explicit standards that reviewers care about:

| Standard | What it governs | Where it applies | Reference |
|---|---|---|---|
| Sample and estimand audit | Sample attrition, variable construction, missingness/balance/overlap, cluster/weights | Stage 2-3 Method Gate | [empirical-audit.md](references/empirical-audit.md) |
| Method evidence | Identification registry, method-specific diagnostics, robustness matrix, reproducible scripts | Stage 3 Method Gate | [research-grade-methods.md](references/research-grade-methods.md) |
| Design risk ledger | Whether OVB, selection, bad controls, spillovers/SUTVA, external validity, attrition, specification search, and selective reporting are closed or downgraded | Stages 1/3/5/8 Method Gate / Quality Gate | [design-risk-ledger.md](references/design-risk-ledger.md) + `03_analysis/design_risk_ledger.md` |
| Design card | Whether the design can identify the target effect is settled before estimation; a verdict of not identified, or of a missing deciding fact, blocks causal estimation; the pre-registered design must match the card | Stage 2.5 exit, Stage 3 exit | [stage-playbook.md § Stage 2.5](references/stage-playbook.md) + `00_meta/design_card.json` |
| Specification-search ledger | Every specification an agent runs is logged; a searched spec cannot become the headline silently; the paper discloses how many specs were run, and headline p-values carry a search-adjusted bound. Agents make forking paths cheap; this makes them countable | Stage 3 exit, Stage 9 final | [design-risk-ledger.md § Specification-Search Ledger](references/design-risk-ledger.md) + `03_analysis/spec_search_ledger.csv` |
| Claim governance | Whether each manuscript claim is backed by an estimand, result, robustness artifact, exhibit, and script, and whether wording stays within the design card's allowed strength | Stage 3-9 Method Gate / Quality Gate / final submission check | [design-gate-cards.md](references/design-gate-cards.md) + `00_meta/evidence_ledger.md` |
| Claim integrity audit | Whether numbers, citations, causal wording, and forbidden wording in the manuscript are faithful to the evidence ledger, source text, and project estimates | Stage 7-8 / Stage 9 Quality Gate / final submission check | [integrity-and-claim-audit.md](references/integrity-and-claim-audit.md) + `00_meta/claim_integrity_audit.md` |
| Citation and temporal integrity | Whether citations exist, match the intended source/version, avoid retracted results, and avoid look-ahead, vintage, or sample-period overreach | Stages 1/2/5/9 Quality Gate / final submission check | [citation-and-temporal-integrity.md](references/citation-and-temporal-integrity.md) + `00_meta/citation_integrity_log.md` |
| Generative-AI use disclosure | Which stages used an AI system, how a human verified each output, and who is answerable; rendered into the target venue's required declaration. An AI is never an author, and AI-generated data or result images are refused as fabrication | Stage 0-9, final submission check | [ai-use-disclosure.md](references/ai-use-disclosure.md) + `00_meta/ai_use_disclosure.md` |
| Scholarly writing | Introduction structure, contribution sharpness, economic magnitude, journal style | Stages 1, 5, 6 | [writing-craft.md](references/writing-craft.md) |
| Reproducibility | Data provenance, replication README, data availability statement, one-command rebuild | Stage 2 through delivery | [reproducibility-pack.md](references/reproducibility-pack.md) |
| Review and submission | Simulated review, response letter, journal decision order, cover letter | Stages 8, 9 | [peer-review-and-submission.md](references/peer-review-and-submission.md) |

The two hard gates make these standards executable:

- Method Gate: no causal claim advances unless the design register, design gate card, diagnostics, robustness artifacts, transparency checks, evidence ledger, and data-governance hard flags are addressed.
- Draft Quality Gate: an independent critic scores contribution, identification, robustness, interpretation, writing, citation fidelity, and reproducibility/governance. The draft must score at least 7 in every dimension, at least 56/70 overall, and have no fatal flags in identification, robustness, or citations.

If a gate fails, the workflow routes back to the right stage instead of turning weak evidence into polished prose.

## Entry Points

You do not need to start from an empty idea.

| User input | Start here |
|---|---|
| A one-line idea or broad research direction | Stage 1: topic and design |
| A mature proposal with X -> M -> Y, design, and sample | Stage 2: data |
| Cleaned data plus a design | Stage 3: estimation |
| Existing regression results or exhibits | Stage 5: draft |
| A `main.tex` draft | Stage 6: polishing |
| A draft plus reviewer comments | Stage 8: review and revision |
| A finished manuscript for submission | Stage 9: journal selection and submission |

## Quickstart

### Install

The skill ships through two entry points; the **parent repository is recommended** (it contains all 47 orchestrated sub-skills):

```bash
# Recommended: clone the parent repo (this directory is skills/69-Paper-WorkFlow/, a submodule)
git clone --recurse-submodules https://github.com/brycewang-stanford/Auto-Empirical-Research-Skills.git

# Or: orchestrator only (standalone repo — the CI badge above points here; sub-skills are optional enhancements)
git clone https://github.com/brycewang-stanford/Paper-WorkFlow.git
```

Use it from Claude Code by opening the parent repository (its root routing `SKILL.md` registers the `/paper-workflow` trigger), or copy the skill directories you need into your project's `.claude/skills/` (or `~/.claude/skills/` for global use). This repository's own Python package requirements are only for local self-checks: `pip install -r requirements-dev.txt` (used by the notebook-execution gate). Real research runs still require the selected analysis backend and any dependencies declared by the invoked sub-skills.

### Trigger

> [!TIP]
> Board at whatever station you arrive at — just tell it what you already have.

Use it from Claude Code with a research idea, proposal, dataset, results folder, or draft:

```text
/paper-workflow green credit policy and firm innovation, target: Management Science, language: en
/paper-workflow ./proposal.md, run from data stage
/paper-workflow data at ./panel.csv, design is DiD, estimate baseline and robustness first
/paper-workflow data at ./panel.dta, use Stata for a complete do-file replication
/paper-workflow data at ./panel.csv, use R/fixest and modelsummary
/paper-workflow draft at ./paper/main.tex, polish and prepare submission package
```

> For fuller prompts (variable names, fixed effects, cluster level, tiers and constraints spelled out), mid-run steering commands, and common pitfalls, see the detailed usage guide: **[docs/USAGE-zh.md](docs/USAGE-zh.md)** (Chinese).

Before execution, the skill resolves the interaction mode, scope tier, target journal, manuscript language, analysis backend, and table style once.

The interaction mode controls **how often it stops to ask you**:

| Mode | Meaning |
|---|---|
| `auto` | Unattended run that reports at final delivery; the author must review the output before any submission |
| `stage-confirm` | Recommended default; each stage ends with a summary card and waits for approval |
| `interactive` | Lets each underlying skill use its native approval flow |

The scope tier (`project.scope`) controls **what "finished" means**, and is orthogonal to the interaction mode. The same pipeline serves a two-day internal draft and a top-field submission, but they should not owe the same gates:

| scope | Required gates | Typical use |
|---|---|---|
| `draft` | Method gate | A fast internal discussion draft |
| `working-paper` | + design risk, draft quality gate | Working paper / seminar / preprint |
| `submission` (default) | + claim integrity, manuscript numbers, replication pack | Formal submission |

Scope decides **which gates a finished run owes**; it never relaxes verification of a gate the run claims to have passed. Clearing fewer gates is a choice; calling an uncleared gate cleared is not.

Backend choices are `python-statspai` (default), `stata`, and `r`. Backend choice controls Stage 3-4 scripts and export tools; it is separate from manuscript language.

Table style defaults to `three-line` — the booktabs-style table economics and management journals actually print. After Stage 4 exports its tables and again after the Stage 9 full-manuscript Word assembly, `scripts/make_three_line_tables.py` writes the top / header / bottom rules explicitly and strips vertical rules and shading, and `scripts/check_table_style.py` verifies the result read-only (it also checks the paired `.tex` for booktabs compliance). When the target journal ships its own Word template, change `workflow_state.json.table_style.format` to opt out and record why in `decisions`. See [analysis backends](references/analysis-backends.md) §4.1.

**Full-text deliverable (Stage 9).** **Word is the default deliverable**: `manuscript.format` defaults to `markdown` and `manuscript.deliverable` to `docx`, because that is what these venues receive — Chinese journal submission systems, thesis offices, and co-authors marking up a draft — and because Markdown → `.docx` is high-fidelity while LaTeX → `.docx` is lossy. A venue whose submission system takes LaTeX only is an opt-in fixed at Stage 0 (`format: latex`) and recorded in `decisions`. Stage 9 runs `scripts/assemble_manuscript_docx.py`, which resolves the body, every table and figure it includes, and the reference list into **one** `09_submission/main.docx` — via pandoc when it is installed, otherwise via a dependency-free builtin writer — and `scripts/check_deliverable_contract.py --strict` then recounts the tables and figures from the shipped file. **Handing raw LaTeX to pandoc silently drops every `\input{}` table**: the file still opens, it is just missing a result. So the assembler resolves the includes itself before converting, and the gate verifies the outcome independently. A venue that takes LaTeX only declares `docx_status=not-required`. See [analysis backends](references/analysis-backends.md) §4.2.

If the user explicitly asks for autonomous execution, the skill infers conservative defaults, records assumptions in `00_meta/intake.md` and `00_meta/analysis_backend.md`, and continues without blocking on preferences.

> [!NOTE]
> **When entering with existing material, pass its dependencies too.** A dataset should include keys, time/treatment variables, a variable dictionary, and the research design; regression results should include generating code, specifications, and sample definitions; `main.tex` should arrive with its `.bib`, figures, and custom class/style files. Relative paths resolve from the agent's current working directory, so use absolute paths when uncertain. If inputs are incomplete, Stage 0 must record the gap and degrade or pause instead of assuming traceability.

## Workspace Outputs

All outputs are written to a self-contained workspace:

```text
paper_workspace/<short>_<YYYYMMDD-HHMM>/
├── 00_meta/workflow_state.json
├── 00_meta/intake.md
├── 00_meta/entry_routing.md
├── 00_meta/stage_passport.md
├── 00_meta/pipeline_status.md
├── 00_meta/handoff/
├── 00_meta/analysis_backend.md
├── 00_meta/backend_capabilities.json
├── 00_meta/backend_parity.json
├── 00_meta/quality_scorecard.md
├── 00_meta/data_governance.md
├── 00_meta/evidence_ledger.md
├── 00_meta/claim_integrity_audit.md
├── 00_meta/citation_integrity_log.md
├── 00_meta/ai_use_disclosure.md
├── 01_proposal/proposal.md
├── 02_data/clean.parquet + codebook.md + sample_audit.md
├── 03_analysis/design_register.md + design_risk_ledger.md + method_gate.md
├── 03_analysis/results/ + robustness/
├── 04_results/*.{tex,docx,xlsx} + *.pdf + *.png
├── 05_draft/main.tex + ref.bib
├── 06_polish/
├── 07_dehumanize/
├── 08_review/response_letter.md
├── 09_submission/submission_checklist.md + DAS.md
├── REPLICATION.md + run_all.sh
├── logs/ + backups/
└── FINAL_REPORT.md
```

The final report links the proposal, cleaned data and codebook, design-risk ledger, analysis code, exhibits, draft, response letter, journal shortlist, cover letter, replication README, data availability statement, and rebuild command.

## End-to-End Walk-Through

The canonical Stage 0-9 walk-through lives in [`社媒文件/7.5-测试案例/`](社媒文件/7.5-测试案例/): a 12-page paper on internet use and income built on a **synthetic** CFPS-style panel (known DGP truth, not real microdata), with the full `paper_workspace/`, both hard-gate evidence trails, and the final PDF.

## DiD Demo

The package keeps one runnable teaching asset: [did_demo.ipynb](did_demo.ipynb). It implements the lecture's DiD focus as six teaching steps across the notebook cells:

| Topic | Preserved checklist |
|---|---|
| Method choice | First ask how treatment is assigned: policy shock -> DiD/event study, threshold -> RDD, external instrument -> IV, single treated unit -> SCM, observational design -> Panel FE / OLS / ML. |
| 2x2 DiD | `Treat x Post` estimates ATT; panel designs should use two-way fixed effects and clustered robust standard errors at the treatment level. |
| Parallel trends | Event studies replace one `Post` with relative-time coefficients; pre-treatment coefficients should be near zero and paired with a pre-trend joint test. |
| Staggered DiD | Do not blindly trust TWFE when timing is staggered and treatment effects are heterogeneous; diagnose Goodman-Bacon weights and consider Callaway-Sant'Anna, Sun-Abraham, BJS / imputation, or `did_multiplegt`. |
| Robustness | Parallel trends, placebo timing, placebo groups, alternative controls, staggered-bias checks, clustering / wild bootstrap, anticipation, spillovers, and dose response. |
| Exhibit standards | Regression tables need coefficients, clustered standard errors, fixed effects, sample size, and star notes; event-study plots need 95% CIs, relative time, a zero line, and a self-contained caption. |

The checked-in demo outputs are:

| Asset | Purpose |
|---|---|
| [assets/fig_raw_trends.png](assets/fig_raw_trends.png) | Raw treated/control trends |
| [assets/fig_event_study.png](assets/fig_event_study.png) | Event-study coefficients |
| [assets/did_table.tex](assets/did_table.tex) | Baseline OLS and TWFE table |

## Design Discipline

1. Call existing skills instead of copying their logic.
2. Protect context: subagents write full outputs to disk and return short status summaries.
3. Prefer verified data, citations, and estimation results over generated claims.
4. Do not attach method labels without evidence bundles.
5. Fail back to earlier stages instead of writing through design failures.
6. Keep human decisions at stage gates unless autonomous mode was explicitly requested.
7. Route child skills robustly: use registered skill names when available, otherwise read the local `SKILL.md` and execute it inline.
8. Treat quality as a scored gate, not a vague aspiration.
9. Start the replication package on day one.
10. Evolve this skill with a SkillOpt-style packet: collect rollout evidence, split train from held-out selection, propose a bounded patch, and reject candidates that do not improve the held-out gate or pass regression checks.

## Repository Layout

<details>
<summary><b>Expand the full directory tree (SKILL · scripts · templates · references · assets)</b></summary>

<br/>

```text
Paper-WorkFlow/
├── SKILL.md
├── README.md
├── README.en.md
├── RIGOR.md
├── RELATED-WORK.md
├── CITATION.cff · LICENSE
├── requirements-dev.txt
├── validate_skill.py
├── scripts/
│   ├── smoke_workspace.py
│   ├── check_demo_execution.py
│   ├── check_backend_parity.py
│   ├── check_backend_capabilities.py
│   ├── check_stage_scenario.py
│   ├── check_stage_adversarial.py
│   ├── check_design_gate_contract.py
│   ├── check_method_specific_failures.py
│   ├── check_method_gate_card.py
│   ├── check_runtime_fallbacks.py
│   ├── check_workspace_gates.py
│   ├── check_state_template_paths.py
│   ├── check_citation_integrity.py
│   ├── check_cn_claim_audit.py
│   ├── check_review_scorecard.py
│   ├── check_preregistration.py
│   ├── check_design_card.py
│   ├── check_spec_search_ledger.py
│   ├── check_manuscript_numbers.py
│   ├── assemble_manuscript_docx.py
│   ├── check_deliverable_contract.py
│   ├── check_ai_disclosure.py
│   ├── pw.py
│   ├── check_defense_deck.py
│   ├── check_gate_integration.py
│   ├── check_reproducibility_scaffold.py
│   ├── check_cross_references.py
│   ├── check_bilingual_docs.py
│   ├── check_numeric_claims.py
│   ├── check_compactness.py
│   ├── check_chaos_coverage.py
│   ├── check_final_report_contract.py
│   ├── check_contract_matrix.py
│   ├── check_monthly_worklog.py
│   ├── check_rigor_registry.py
│   ├── check_skillopt_packet.py
│   ├── check_verification_log.py
│   ├── check_table_style.py
│   ├── make_three_line_tables.py
│   └── generate_rigor_report.py
├── evals/
│   ├── README.md
│   ├── contract_matrix.json
│   ├── backend_parity_cases.json
│   ├── design_gate_contract.json
│   ├── method_failure_cases.json
│   ├── stage_scenario_contract.json
│   ├── stage_adversarial_cases.json
│   ├── score_skill.py
│   ├── check_complexity_budget.py
│   ├── check_replication_accuracy.py
│   ├── check_quality_judge.py
│   ├── replication_cases/
│   ├── chaos/
│   ├── packets/
│   ├── baseline_scorecard.md · complexity_audit.md
│   └── scenarios.json · quality_calibration.json · complexity_baseline.json
├── templates/
│   ├── entry_routing.md · stage_passport.md · pipeline_status.md · handoff_card.md · handoff_prompt.md
│   ├── analysis_backend.md · backend_capabilities.json · backend_parity.json
│   ├── design_register.md · design_risk_ledger.md · method_gate.md · preregistration.md
│   ├── sample_audit.md · measurement_audit.md · dataset_card.md · inference_report.md
│   ├── evidence_ledger.md · claim_integrity_audit.md · citation_integrity_log.md
│   ├── quality_scorecard.md · data_governance.md · DAS.md
│   ├── REPLICATION.md · repro_environment.md · run_all.sh · check_outputs.py
│   ├── submission_checklist.md · defense_ppt_config.yaml
│   └── FINAL_REPORT.md · SKILLOPT_PACKET.md
├── references/
│   ├── stage-playbook.md
│   ├── skill-map.md
│   ├── skill-coverage-map.md
│   ├── worked-example.md
│   ├── research-grade-methods.md
│   ├── design-risk-ledger.md
│   ├── design-gate-cards.md
│   ├── empirical-audit.md
│   ├── measurement-and-data-quality.md
│   ├── inference-and-uncertainty.md
│   ├── mechanism-and-channels.md
│   ├── analysis-backends.md
│   ├── statspai-analysis.md
│   ├── threats-to-validity.md
│   ├── design-transparency.md
│   ├── writing-craft.md
│   ├── literature-and-positioning.md
│   ├── citation-and-temporal-integrity.md
│   ├── ai-use-disclosure.md
│   ├── reproducibility-pack.md
│   ├── computational-reproducibility.md
│   ├── peer-review-and-submission.md
│   ├── quality-rubric.md
│   ├── integrity-and-claim-audit.md
│   ├── data-governance.md
│   ├── dataset-cards.md
│   ├── china-data-sources.md
│   ├── chinese-journals.md
│   ├── runtime-fallbacks.md
│   ├── orchestration-and-handoff.md
│   ├── skillopt-improvement-loop.md
│   ├── subagent-templates.md
│   └── workspace-and-state.md
├── assets/
│   ├── init_workspace.sh
│   ├── workflow_state.template.json
│   ├── workflow.svg
│   ├── workflow-flow.svg
│   ├── did_table.tex
│   ├── fig_event_study.png · fig_raw_trends.png
│   └── statspai-logo.png · copaper-logo.png · stanford-reap-logo.png · copaper-qrcode.png · copaper-wechat.jpg
├── _verification_log/
├── worklogs/
└── did_demo.ipynb
```

</details>

## Key References

- [SKILL.md](SKILL.md): entrypoint and full execution protocol.
- [references/stage-playbook.md](references/stage-playbook.md): stage-by-stage operating manual.
- [references/orchestration-and-handoff.md](references/orchestration-and-handoff.md): Stage 0 routing, stage passport, pipeline status, fresh evidence, and handoff protocol.
- [references/integrity-and-claim-audit.md](references/integrity-and-claim-audit.md): claim, citation, number, and wording-faithfulness audit.
- [references/ai-use-disclosure.md](references/ai-use-disclosure.md): generative-AI use ledger, venue policy families, and the rule that Stage 7 may remove the AI accent but never the AI disclosure.
- [references/skill-map.md](references/skill-map.md): task-to-skill routing and child-skill loading rules.
- [references/research-grade-methods.md](references/research-grade-methods.md): method evidence requirements.
- [references/design-risk-ledger.md](references/design-risk-ledger.md): design-risk ledger for identification threats, selective reporting, external validity, spillovers, and attrition.
- [references/design-gate-cards.md](references/design-gate-cards.md): design-specific required artifacts, hard fails, and claim-downgrade rules.
- [references/empirical-audit.md](references/empirical-audit.md): sample, construct, and estimand audit requirements.
- [references/analysis-backends.md](references/analysis-backends.md): Python/StatsPAI, Stata, and R backend routing for Stages 3-4.
- [references/statspai-analysis.md](references/statspai-analysis.md): StatsPAI estimation + publication-grade export engine for Stages 3-4 (MCP + package, three domain modes, estimator routing, seven-block robustness gauntlet).
- [references/writing-craft.md](references/writing-craft.md): scholarly writing standards.
- [references/reproducibility-pack.md](references/reproducibility-pack.md): replication packaging standard.
- [references/peer-review-and-submission.md](references/peer-review-and-submission.md): review and submission standard.
- [references/quality-rubric.md](references/quality-rubric.md): Draft Quality Gate scoring rubric.
- [references/subagent-templates.md](references/subagent-templates.md): reusable subagent prompts.
- [references/workspace-and-state.md](references/workspace-and-state.md): workspace layout and state contract.
- [references/worked-example.md](references/worked-example.md): end-to-end example path.
- [references/threats-to-validity.md](references/threats-to-validity.md): reviewer-facing validity threats and responses.
- [references/design-transparency.md](references/design-transparency.md): pre-analysis and design-transparency expectations.
- [references/literature-and-positioning.md](references/literature-and-positioning.md): search and contribution-positioning protocol.
- [references/data-governance.md](references/data-governance.md): restricted/confidential data, IRB/DUA, DAS, and archive boundaries.
- [references/runtime-fallbacks.md](references/runtime-fallbacks.md): fallback paths when skills, agents, networks, MCP services, or statistical tools are unavailable.
- [references/skillopt-improvement-loop.md](references/skillopt-improvement-loop.md): SkillOpt-style rollout, bounded-patch, and held-out-gate protocol for maintaining this skill.
- [templates/](templates/): reusable artifact templates.

## Local Checks

Run from this directory (first `pip install -r requirements-dev.txt` — needed by
the demo-notebook execution gate; every other checker is stdlib-only):

```bash
python3 validate_skill.py                      # full maintenance battery (37 checker selftests)
python3 scripts/smoke_workspace.py
python3 scripts/check_skillopt_packet.py --selftest
```

For an actual maintenance packet, run `python3 scripts/check_skillopt_packet.py <packet>`.

When running a *paper*, the run-time gates go through one stage-aware entry
point, `scripts/pw.py`. Which checkers a stage owes, and with which flags, is a
table in that script rather than something to remember:

```bash
python3 scripts/pw.py plan 7                   # what Stage 7 owes, without running it
python3 scripts/pw.py enter 3 <workspace>      # may Stage 3 start? (entry preconditions)
python3 scripts/pw.py exit  3 <workspace>      # is Stage 3 finished? (exit gates)
python3 scripts/pw.py check <workspace>        # every gate owed at or before the current stage
python3 scripts/pw.py final <workspace>        # submission-final sweep (Stage 9 strictness)
python3 scripts/pw.py list                     # the whole stage -> gate map
```

The individual checkers still work standalone. `pw.py --selftest` enforces the
converse: **no run-time checker may sit outside the stage flow.** A gate that is
registered but reachable from no stage fails the maintenance battery, rather
than silently never firing.

The local gate also verifies that `init_workspace.sh` creates the Stage 0
routing, passport, pipeline-status, handoff, claim-integrity, citation-integrity,
and data-governance placeholders without overwriting an existing workspace. It
also executes the bundled DiD notebook in a temporary workspace and exercises the
replication scaffold's manifest success/failure paths, validates the design-gate
contract, catches method-specific failure fixtures for all 14 contracted design families, selftests Method Gate
Design Gate Card parsing, validates the Stage 0-9 scenario fixture, filled
FINAL_REPORT delivery packet, and adversarial cases, checks bilingual README
parity, validates the FINAL_REPORT
delivery-evidence contract, and validates the month-long maintenance worklog's
packet evidence and anti-cheat guardrails, plus RIGOR registry coverage for
every checker on disk and runtime-fallback honesty across logs, state decisions,
backend reports, gate outcomes, and backend-parity result fixtures.

From the parent repository, regenerate and validate catalog metadata when publishing changes that affect discovery:

```bash
make catalog
make validate
make check
```

## Parent Repository

Paper-WorkFlow is the meta-orchestrator inside `Auto-Empirical-Research-Skills`, a collection of empirical research skills for economics, finance, management, and social-science workflows. It does not vendor every child skill into this package; it calls the parent repository's skill collections at runtime.

## License

This package is released under the [MIT License](LICENSE). Child skills from mixed upstream sources should be redistributed only under their own upstream license terms.

---

<div align="center">

<br/>

### From a research idea to a draft with a replication package

<sub>The pipeline orchestrates the steps in between, and you make the call at every decision point. If it helps, please drop a ⭐ Star.</sub>

<br/>

<table>
  <tr>
    <td align="center">
      <a href="https://github.com/brycewang-stanford/StatsPAI"><img src="assets/statspai-logo.png" alt="StatsPAI" width="270" /></a>
    </td>
    <td width="40"></td>
    <td align="center">
      <a href="https://sccei.fsi.stanford.edu/reap"><img src="assets/stanford-reap-logo.png" alt="Stanford REAP" width="300" /></a>
    </td>
  </tr>
</table>

<sub><strong>Stanford REAP × StatsPAI</strong> · An academic–industrial AI toolkit for empirical research</sub>

<br/>

<table>
  <tr>
    <td align="center">
      <a href="https://copaper.ai"><img src="assets/copaper-qrcode.png" alt="Visit copaper.ai" width="170" /></a><br/>
      <strong>Visit <a href="https://copaper.ai">copaper.ai</a></strong>
    </td>
    <td width="40"></td>
    <td align="center">
      <img src="assets/copaper-wechat.jpg" alt="CoPaper.AI WeChat" width="170" /><br/>
      <strong>WeChat: CoPaper.AI</strong>
    </td>
  </tr>
</table>

Maintained by <a href="https://copaper.ai"><strong>CoPaper.AI</strong></a>, incubated at <a href="https://sccei.fsi.stanford.edu/reap"><strong>Stanford REAP / SCCEI</strong></a> · AI Assistant for Empirical Research

</div>

<!-- BEGIN statspai-ecosystem (generated from brycewang-stanford/ecosystem.json) -->

## StatsPAI ecosystem

- **Library.** [StatsPAI](https://github.com/brycewang-stanford/StatsPAI) (causal inference and econometrics in Python, checked against R and Stata)
- **Tools and evidence.** [stata-code](https://github.com/brycewang-stanford/stata-code) (lets coding agents, Jupyter and VS Code drive Stata) · [statspai-book](https://github.com/brycewang-stanford/statspai-book) (Causal Inference with AI Agents, a free online book in English and Chinese) · [awesome-econometric-books-with-code](https://github.com/brycewang-stanford/awesome-econometric-books-with-code) (econometrics textbooks redone in Python and checked against Stata, number by number) · [p-hacking-lab](https://github.com/brycewang-stanford/p-hacking-lab) (measures specification search by coding agents)
- **Skills and workflows.** [Auto-Empirical-Research-Skills](https://github.com/brycewang-stanford/Auto-Empirical-Research-Skills) (agent skills for empirical research) · [Awesome-Journal-Skills](https://github.com/brycewang-stanford/Awesome-Journal-Skills) (journal-specific skill packs) · [Free-Research-Crew](https://github.com/brycewang-stanford/Free-Research-Crew) (a crew of RA agents, you stay the PI) · [Paper-WorkFlow](https://github.com/brycewang-stanford/Paper-WorkFlow) (staged workflow from idea to draft)

<!-- END statspai-ecosystem -->
