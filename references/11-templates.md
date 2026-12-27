# 11. The forty templates

The machine-readable source is `templates/templates.json`. This file is the same content for reading, generated from it. Each template gives the section order, the job of each section, a word budget, the evidence convention, the style, the theme and the checks.

40 templates across 8 fields.

## Academic

### Empirical research paper (IMRaD)

`academic-empirical-paper` &middot; 8-12 pages, about 5500 words &middot; style: Research paper &middot; theme: `paper` &middot; A4 portrait, 1 or 2 columns

**Use for.** Report an original study so a reviewer can judge the claim and a reader can reproduce it. **Reader.** Peer reviewers first, then researchers who will cite it.

**Front matter.** Title, authors, affiliations, corresponding author, ORCID; Structured abstract: background, methods, results, conclusions (250 words); Keywords: 5 to 8.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | Introduction | Move from the field's state to your question in four moves. | 800 | The problem and why it matters; what is already known (with citations); the specific gap; the question and the contribution. No results here. |
| 2 | Related work | Position the study against the closest prior work. | 700 | Group by approach, not by paper. End with what none of them do that you do. |
| 3 | Methods | Enough detail for an independent replication. | 1200 | Design; participants or materials (inclusion, exclusion, n, power); instruments and measures; procedure; analysis plan; ethics approval and consent. |
| 4 | Results | Report what happened, in the order of the questions. | 1100 | Descriptives first, then the primary analysis, then secondary. Every table and figure cited in order. Effect sizes with confidence intervals, not only p values. |
| 5 | Discussion | Interpret, compare, and bound the claim. | 1000 | What the results mean; how they compare with prior work; mechanisms; limitations (design, sample, measurement); what would falsify the interpretation. |
| 6 | Conclusion | One paragraph a reader can quote. | 200 | The finding, the condition under which it holds, and the next question. No new claims. |

**Back matter.** References in the venue's style; Appendices: instruments, stimuli, full tables; Data and code availability statement; Author contributions, funding, competing interests.

**Furniture.** Running head: short title; Folio bottom centre; Figure captions below, table captions above; Numbered sections 1, 1.1.

**Evidence.** Numbered citations to primary sources; every empirical claim traceable to a table, a figure or a cited study; state the sample and the year for every borrowed number.

**Checks.** Abstract is structured and within the venue's word limit; Every figure and table cited in the text, in order; Ethics statement present; Limitations section names at least three real limitations; Reference list matches in-text citations exactly.

**Sources.** https://www.icmje.org/recommendations/ , https://apastyle.apa.org/style-grammar-guidelines/paper-format , https://www.nature.com/nature/for-authors/formatting-guide

### Systematic review (PRISMA 2020)

`academic-systematic-review` &middot; 12-25 pages, about 8000 words &middot; style: Research paper &middot; theme: `paper` &middot; A4 portrait, 1 column

**Use for.** Answer a defined question by finding, appraising and synthesising all eligible evidence. **Reader.** Reviewers, guideline panels, clinicians or policymakers who need the whole evidence base.

**Front matter.** Title stating population, intervention, comparator, outcome; Structured abstract; Registration number and protocol DOI; Keywords.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | Introduction | Justify the review and state the question. | 700 | Why the question matters; what existing reviews miss; the PICO question; the review's contribution. |
| 2 | Methods | Everything a reader needs to repeat the search. | 1600 | Protocol and registration; eligibility criteria; information sources and dates; full search strategy per database; selection process and reviewers; data items; risk-of-bias tool; effect measures; synthesis method; certainty assessment. |
| 3 | Results | From records to findings, with numbers that reconcile. | 3000 | Study selection with a PRISMA flow diagram (identified, screened, excluded with reasons, included); characteristics of included studies in a table; risk of bias; results of syntheses with forest plots; certainty of evidence. |
| 4 | Discussion | What the evidence supports, and what it does not. | 1200 | Main findings; certainty; comparison with other reviews; limitations of the evidence and of the review process; implications for practice and research. |
| 5 | Conclusion | The answer, with its confidence level. | 200 | One paragraph. |

**Back matter.** PRISMA 2020 checklist with page numbers; Full search strategies; Excluded studies with reasons; Data extraction form; Funding and conflicts.

**Furniture.** Running head: review short title; Folio bottom centre; Flow diagram as Figure 1; Evidence tables in landscape appendix if wide.

**Evidence.** PRISMA 2020 items 1 to 27; every count in the flow diagram reconciles; GRADE or equivalent certainty rating for each outcome.

**Checks.** PRISMA checklist complete and page-referenced; Flow diagram numbers add up; Search strategy reproducible with dates; Risk of bias assessed for every included study; Certainty rated for every outcome.

**Sources.** https://www.prisma-statement.org/ , https://www.equator-network.org/

### Clinical case report (CARE)

`academic-case-report` &middot; 4-6 pages, about 2000 words &middot; style: Research paper &middot; theme: `paper` &middot; A4 portrait, 1 column

**Use for.** Describe one case that changes what a clinician would do next time. **Reader.** Clinicians in the specialty; reviewers checking consent and novelty.

**Front matter.** Title: the diagnosis, the intervention and the outcome; Keywords; Abstract: what is unique, what it adds; Patient consent statement.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | Introduction | Why this case is worth a reader's ten minutes. | 300 | The condition, its usual course, and the specific reason this case is not ordinary. |
| 2 | Patient information | De-identified demographics and history. | 300 | Age band, sex, chief complaint, history, comorbidities, relevant family and social history. No identifiers. |
| 3 | Clinical findings | What the examination showed. | 250 | Physical findings, relevant negatives, baseline measurements. |
| 4 | Timeline | The case as a dated sequence. | 200 | A table or figure with dates, events and interventions. This is the section reviewers look at first. |
| 5 | Diagnostic assessment | How the diagnosis was reached and what else was considered. | 350 | Tests with values and reference ranges, differential, the reasoning that discriminated. |
| 6 | Therapeutic intervention | Exactly what was done. | 350 | Drug, dose, route, duration; procedure details; changes and why. |
| 7 | Follow-up and outcomes | What happened, measured. | 300 | Timeline of response, adverse events, patient-assessed outcomes. |
| 8 | Discussion | What this case adds, and its limits. | 600 | Strengths and limitations of the evidence a single case provides; comparison with the literature; the clinical message. |
| 9 | Patient perspective | The patient's own account, if offered. | 150 | Quoted with consent. |

**Back matter.** Informed consent statement; References; CARE checklist.

**Furniture.** Running head: short title; Timeline as a figure, not a paragraph; Folio bottom centre.

**Evidence.** CARE 2013 items; every clinical claim dated; no identifiable detail; consent documented.

**Checks.** CARE checklist complete; No identifying information anywhere, including images; Timeline figure present; Consent statement present; Discussion names the limits of a single case.

**Sources.** https://www.care-statement.org/ , https://www.equator-network.org/

### Literature review (narrative or critical)

`academic-literature-review` &middot; 8-15 pages, about 6000 words &middot; style: Research paper &middot; theme: `paper` &middot; A4 portrait, 1 column

**Use for.** Map what is known about a question and say what should be studied next. **Reader.** Researchers entering the area, and reviewers of a grant or thesis.

**Front matter.** Title; Abstract; Scope statement: years, databases, inclusion logic.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | Introduction | Define the question and the boundary. | 600 | The question, why it matters, what is in scope and out, and the review's organising idea. |
| 2 | Method | How the literature was found and selected. | 600 | Databases, search strings, dates, inclusion and exclusion, how many records, how themes were derived. A table of sources. |
| 3 | Thematic synthesis | The body: 3 to 6 themes, each an argument. | 3500 | Each theme: what the studies show, where they disagree, what explains the disagreement (method, sample, measure), and the strength of the evidence. |
| 4 | Gaps and agenda | What is missing and what to do about it. | 800 | Three to five specific gaps, each with a study design that would close it. |
| 5 | Conclusion | The state of knowledge in one paragraph. | 200 |  |

**Back matter.** Full reference list; Table of included studies: design, sample, measure, finding; Search strategy appendix.

**Furniture.** Running head with the theme name; Folio bottom centre; Theme headings as H2, studies as H3.

**Evidence.** Every claim about the literature cites the study; disagreements are attributed to method, not to authors' competence; no study counted twice.

**Checks.** Scope statement matches what is actually reviewed; Every included study appears in the table; Gaps are specific and actionable; No claim without a citation.

**Sources.** https://www.equator-network.org/ , https://apastyle.apa.org/style-grammar-guidelines/paper-format

### Grant proposal

`academic-grant-proposal` &middot; 10-25 pages, about 7000 words &middot; style: Research paper &middot; theme: `paper` &middot; A4 portrait, 1 column

**Use for.** Convince a panel that the question matters, the plan will answer it, and you can deliver. **Reader.** A multidisciplinary review panel, most of whom are not in your subfield.

**Front matter.** Title; Applicant and institution; Summary for a non-specialist (200 words); Amount requested and duration.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | Significance | Why this question, why now. | 1200 | The problem, the cost of not knowing, the gap, and what changes if the work succeeds. |
| 2 | Innovation | What is new, precisely. | 600 | Conceptual, methodological or empirical novelty, stated against the closest existing work. |
| 3 | Approach | Aims, design and analysis that a reviewer can audit. | 2500 | Two or three aims, each with hypothesis, design, sample, measures, analysis and the result that would falsify it. Include a timeline figure and a risk table with mitigations. |
| 4 | Feasibility and environment | Evidence you can do it. | 700 | Preliminary data, team roles, facilities, access to participants or data. |
| 5 | Budget justification | Every line explained by the work it pays for. | 500 | Personnel, equipment, consumables, travel, dissemination. No unexplained lump sums. |
| 6 | Ethics and data management | Approvals and how data will be handled. | 500 | Ethics approval or exemption, consent, data storage, sharing plan, retention. |

**Back matter.** References; Biosketches; Letters of support; Timeline Gantt; Risk register.

**Furniture.** Running head with the scheme name and applicant; Folio bottom centre; Aims numbered 1, 2, 3 with matching headings.

**Evidence.** Every claim about the state of the art cited; preliminary data labelled as preliminary; budget arithmetic shown.

**Checks.** Summary readable by a non-specialist; Every aim has a design, an analysis and a falsifier; Timeline matches the budget period; Page and word limits respected; Ethics and data statements present.

**Sources.** https://grants.nih.gov/grants/how-to-apply-application-guide.htm , https://www.equator-network.org/

### Thesis or dissertation chapter

`academic-thesis-chapter` &middot; 20-40 pages, about 10000 words &middot; style: Monograph &middot; theme: `book` &middot; A4 portrait, 1 column

**Use for.** One argument, fully evidenced, as part of a longer work. **Reader.** Examiners who will read the whole thesis and check that chapters cohere.

**Front matter.** Chapter number and title; Chapter abstract (150 words); A one-paragraph bridge from the previous chapter.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | Introduction | What this chapter argues and how it fits the thesis. | 800 | The chapter question, its place in the overall argument, and the chapter's structure in one paragraph. |
| 2 | Literature and framework | The part of the field this chapter uses. | 2500 | Only the work this chapter engages; the analytical framework and why it fits. |
| 3 | Method | What was done and why it is adequate. | 2000 | Design, data, sample, instruments, analysis, validity threats. |
| 4 | Findings | The evidence, organised by the argument. | 3500 | Each finding with its evidence; tables and figures; the disconfirming cases, not only the supporting ones. |
| 5 | Discussion | What the findings mean for the thesis claim. | 1500 | Interpretation, comparison, limitations, and what the next chapter does. |

**Back matter.** Chapter endnotes or footnotes; References for the chapter; Appendix items specific to this chapter.

**Furniture.** Running head: chapter title on the recto, thesis short title on the verso; Folio outer bottom; Chapter opener with a drop folio; Numbered 3.1, 3.1.1.

**Evidence.** Consistent citation style through the whole thesis; page references to the appendix for every dataset; no claim that the data cannot support.

**Checks.** Chapter answers the question it opens with; Every figure numbered and cited; Limitations stated; Cross-references to other chapters correct; Style identical to the other chapters.

**Sources.** https://apastyle.apa.org/style-grammar-guidelines/paper-format , https://www.icmje.org/recommendations/

### Conference poster

`academic-conference-poster` &middot; 1 pages, about 500 words &middot; style: Portfolio &middot; theme: `editorial` &middot; A0 portrait (841 x 1189mm), 3 columns

**Use for.** Get a reader from across the room, then hold them for ninety seconds. **Reader.** Conference attendees walking past, then a small group at the session.

**Front matter.** Title in 72pt or more; Authors and institutions; A one-line takeaway under the title; QR code to the paper or data.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | Question | One sentence a passer-by can read at 3 metres. | 60 | The question, in plain language, at 28pt or more. |
| 2 | Why it matters | Two sentences of context. | 80 | The problem and the gap. |
| 3 | Method | A diagram, not a paragraph. | 80 | Participants, design, measures, analysis, as a flow diagram. |
| 4 | Results | Two figures that carry the finding. | 60 | The primary result as the largest figure; one secondary. Axis labels at 18pt or more. |
| 5 | Conclusion | Three bullets, each under 12 words. | 60 | What to do differently, and what is next. |
| 6 | Contact and funding | How to reach you and who paid. | 40 | Email, QR code, funder logos at a consistent size. |

**Back matter.** References in 18pt at the foot, five maximum.

**Furniture.** Column rules only if they aid reading; No folio; Logo strip at the foot, aligned to the grid.

**Evidence.** Every number in a figure also stated in text at 18pt or more; no citation without a reference at the foot.

**Checks.** Body text 24pt or more, headings 36pt or more; Readable at 3 metres (print it at A4 to test); Two figures maximum; No paragraph longer than 60 words; QR code tested on a phone.

**Sources.** https://www.nature.com/nature/for-authors/formatting-guide , https://www.icmje.org/recommendations/

### Registered report

`academic-registered-report` &middot; 10-20 pages, about 7000 words &middot; style: Research paper &middot; theme: `paper` &middot; A4 portrait, 1 column

**Use for.** Get the design accepted before the data exist, so the result cannot be the reason for publication. **Reader.** Reviewers at stage 1, then the same reviewers at stage 2.

**Front matter.** Title; Stage label: Stage 1 (pre-data) or Stage 2 (post-data); Abstract; Registration DOI.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | Introduction | The question and why it is worth pre-registering. | 1200 | Background, gap, hypotheses stated as predictions with direction. |
| 2 | Methods | The full design, fixed in advance. | 2500 | Sample size and power calculation, stopping rule, randomisation, blinding, measures, exclusions, procedure. |
| 3 | Analysis plan | Every test, named before the data. | 1500 | Primary and secondary outcomes, model specification, covariates, multiple-comparison correction, missing-data handling, robustness checks, and what counts as support for each hypothesis. |
| 4 | Pilot data | Feasibility evidence, not a result. | 600 | Recruitment rate, task comprehension, measure reliability; labelled as pilot and not used for hypothesis tests. |
| 5 | Results and discussion | Stage 2 only, added without changing stage 1. | 2500 | Results exactly as pre-specified, then exploratory analyses clearly separated, then discussion. |

**Back matter.** Stage 1 protocol as accepted, unchanged; Deviations log with dates and reasons; Data and code availability.

**Furniture.** Stage label on the cover and in the running head; Folio bottom centre; Pre-registered sections visually marked as fixed.

**Evidence.** Every hypothesis maps to one named analysis; deviations reported with dates; exploratory and confirmatory results never mixed.

**Checks.** Each hypothesis has a stated analysis and a stated falsifier; Power calculation shown; Deviations logged; Stage 2 changes to stage 1 visible in a diff table.

**Sources.** https://www.equator-network.org/ , https://www.icmje.org/recommendations/

## Technical

### Technical design document

`tech-design-doc` &middot; 6-15 pages, about 4000 words &middot; style: Corporate report &middot; theme: `report` &middot; A4 portrait, 1 column

**Use for.** Get agreement on a design before code, and leave a record of why it is shaped that way. **Reader.** Engineers who will implement or maintain it, and reviewers who must approve it.

**Front matter.** Title, status (draft, in review, accepted, superseded), author, reviewers; One-paragraph summary; Decision requested, if the document is asking for one.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | Summary | The design in five sentences. | 150 | What is being built, for whom, and the shape of the solution. |
| 2 | Motivation | Why now, and what fails without it. | 400 | The current behaviour, its cost, the requirement that forces a change. |
| 3 | Goals and non-goals | The boundary of the design. | 300 | Numbered goals with success measures; explicit non-goals, because scope creep starts here. |
| 4 | Proposed design | The design at two levels: the idea, then the detail. | 1500 | Guide-level explanation for a new engineer; reference-level explanation with components, data model, APIs, failure modes, and a diagram. |
| 5 | Alternatives considered | Prove the design was chosen, not defaulted to. | 600 | Two or three real alternatives, each with why it was rejected. Include doing nothing. |
| 6 | Drawbacks and risks | What this design costs. | 400 | Complexity, performance, operational burden, migration pain, lock-in. Each with a mitigation. |
| 7 | Rollout and migration | How it lands without an outage. | 500 | Phases, feature flags, backfill, rollback plan, observability, and who is on call. |
| 8 | Unresolved questions | What reviewers must settle. | 200 | Numbered questions with the decision owner and a deadline. |

**Back matter.** Appendix: API sketches, schema, capacity arithmetic, benchmark data.

**Furniture.** Status and version in the running head; Folio bottom right; Decision log table if the document is long-lived.

**Evidence.** Every performance claim measured or labelled as an estimate; every requirement traced to a goal; no invented benchmark numbers.

**Checks.** Non-goals stated; Alternatives include doing nothing; Rollback plan present; Every unresolved question has an owner; Diagram has a caption and a stated grammar.

**Sources.** https://www.rfc-editor.org/rfc/rfc7322 , https://developers.google.com/style , https://c4model.com/

### Architecture decision records (ADR set)

`tech-adr-set` &middot; 2-20 pages, about 2500 words &middot; style: Corporate report &middot; theme: `report` &middot; A4 portrait, 1 column

**Use for.** Record each architectural decision, its context and its consequences, so the reasoning survives the team. **Reader.** Future engineers and reviewers who need to know why the system is the way it is.

**Front matter.** Cover with the decision log: number, title, status, date; One-paragraph scope: which system, which period.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | Decision log | Every decision in one table. | 200 | ID, title, status (proposed, accepted, deprecated, superseded by ADR-nnn), date, owner. |
| 2 | ADR template | One page per decision, identical every time. | &mdash; | Title; Status; Context (the forces at play, including constraints and numbers); Decision (active voice: we will...); Consequences (what becomes easier, what becomes harder, what we now owe). |
| 3 | Each decision | One ADR per decision, numbered ADR-001 onward. | 300 | Never rewrite an accepted ADR. Supersede it with a new one and link both ways. |

**Back matter.** Index by status; Links to the design doc and the code.

**Furniture.** ADR number and status in the running head; Folio bottom right; One ADR starts on a new page.

**Evidence.** Each consequence named concretely (a cost, a constraint, a follow-up task); no decision without a context that explains the forces.

**Checks.** Every ADR has a status and a date; Superseded ADRs link to their replacement; Consequences include at least one negative; Template identical across ADRs.

**Sources.** https://adr.github.io/ , https://c4model.com/

### API reference

`tech-api-reference` &middot; 10-60 pages, about 6000 words &middot; style: Datasheet &middot; theme: `paper` &middot; A4 portrait, 1 column

**Use for.** Let a developer make a correct call without reading the source. **Reader.** Developers integrating the API, often under time pressure.

**Front matter.** Title, version, base URL; Authentication in one paragraph; Changelog link and deprecation policy.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | Overview | What the API does and its model. | 400 | Resources, the object graph, the identifier scheme, idempotency rules. |
| 2 | Authentication | Exactly how to authenticate. | 300 | Scheme, token lifetime, scopes, rotation, and a working example request. |
| 3 | Conventions | Rules that apply to every endpoint. | 400 | Pagination, filtering, sorting, rate limits with headers, error envelope, versioning, timestamps and time zones. |
| 4 | Errors | A table of codes and what to do about each. | 300 | HTTP status, machine code, message, retryable yes/no, and the fix. |
| 5 | Endpoints | One block per endpoint, same order every time. | 4000 | Method and path; description; path and query parameters in a table (name, type, required, default, description); request body with a schema and an example; response with a schema and an example; errors specific to the endpoint; rate limit. |
| 6 | Webhooks and events | If the API pushes, say how. | 400 | Event types, payload, signature verification, retry policy, ordering. |

**Back matter.** Full schema appendix; SDK links; Deprecation schedule.

**Furniture.** Version in the running head; Method and path as H3, in mono; Folio bottom right.

**Evidence.** Every parameter has a type and a required flag; every example is a real, runnable request; response examples match the schema.

**Checks.** Every endpoint has request and response examples; Every parameter typed and described; Error table covers every documented error; Version and base URL on the cover; Code samples tested.

**Sources.** https://spec.openapis.org/oas/latest.html , https://developers.google.com/style

### User guide (Diataxis)

`tech-user-guide` &middot; 20-60 pages, about 8000 words &middot; style: Manual &middot; theme: `brief` &middot; A4 portrait, 1 column

**Use for.** Take a user from never having installed it to doing their work, and give them a place to look things up. **Reader.** Users of the product, in three modes: learning, doing a task, checking a fact.

**Front matter.** Title and version; Who this guide is for and what it assumes; Contents with page numbers.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | Tutorial: your first result | Learning by doing, with no choices to make. | 1200 | One path, from install to a working result. Every step has the exact command or click, and the expected output. |
| 2 | How-to guides | One page per real task. | 3000 | Title states the goal ('Export a report as PDF'). Preconditions; numbered steps; what success looks like; what to do when it fails. |
| 3 | Reference | Lookup, not reading. | 2500 | Settings, flags, fields, limits, error messages, in tables. Complete, consistent, no narrative. |
| 4 | Explanation | Why it works this way. | 1200 | Concepts, architecture, trade-offs, and the model the user needs to predict behaviour. |

**Back matter.** Troubleshooting table: symptom, cause, fix; Glossary; Version history.

**Furniture.** Chapter number and title in the running head; Folio outer bottom; Step numbers in the inner margin; Callouts: note, warning, stop.

**Evidence.** Every instruction tested on a clean install; every screenshot current; no step that assumes unstated knowledge.

**Checks.** Tutorial works from a clean install; Every how-to has a success criterion; Reference is complete against the settings list; No marketing language; Screenshots at current version.

**Sources.** https://diataxis.fr/ , https://developers.google.com/style , https://learn.microsoft.com/en-us/style-guide/welcome/

### Runbook or standard operating procedure

`tech-runbook-sop` &middot; 4-12 pages, about 2500 words &middot; style: Manual &middot; theme: `brief` &middot; A4 portrait, 1 column

**Use for.** Let someone who did not write it perform the procedure correctly, including when it goes wrong. **Reader.** An on-call engineer or operator, under pressure, possibly at 3am.

**Front matter.** Title, service, owner, last reviewed date, review cadence; When to use this runbook, and when not to.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | Purpose and scope | What this procedure does and where it stops. | 200 | The operation, the systems touched, the blast radius. |
| 2 | Prerequisites | What must be true before step 1. | 200 | Access, tools, versions, backups, a change ticket, a second person. |
| 3 | Procedure | Numbered steps, each with a verification. | 1200 | One action per step; exact command in mono; expected output; what to do if the output differs. No step combines two actions. |
| 4 | Verification | How you know it worked. | 300 | Checks with expected values, and where to look (dashboard, log, endpoint). |
| 5 | Rollback | How to undo it, step by step. | 400 | The reverse procedure, its own verification, and the point of no return. |
| 6 | Escalation | Who to wake, and when. | 200 | Thresholds, contacts by role, what to include in the page. |

**Back matter.** Change log with dates and authors; Related runbooks; Known failure modes.

**Furniture.** Last reviewed date in the running head; Folio bottom right; Warnings in a bordered callout, never inline.

**Evidence.** Every command copy-pasteable; every expected output shown; the procedure tested end to end by someone other than the author.

**Checks.** A second person completed it from the document alone; Every step has a verification; Rollback tested; Escalation contacts current; Review date within the cadence.

**Sources.** https://sre.google/sre-book/postmortem-culture/ , https://csrc.nist.gov/pubs/sp/800/115/final

### Incident postmortem

`tech-incident-postmortem` &middot; 4-10 pages, about 2500 words &middot; style: Corporate report &middot; theme: `report` &middot; A4 portrait, 1 column

**Use for.** Turn an incident into changed systems, not a blamed person. **Reader.** Engineering leadership and the teams who own the affected systems.

**Front matter.** Title: date and short description; Severity, duration, customer impact in one line; Status: draft, reviewed, actions closed.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | Summary | What happened, in five sentences, for someone who was not there. | 150 | The failure, the impact, the duration, the cause, the fix. |
| 2 | Impact | Quantified, in the reader's units. | 250 | Users affected, requests failed, revenue, data loss, SLA breach, support tickets. |
| 3 | Timeline | A dated table in UTC. | 400 | Detection, acknowledgement, diagnosis, mitigation, resolution, follow-up. Include the times things went wrong, not only the fix. |
| 4 | Root causes | Contributing factors, plural. | 500 | The technical trigger and the conditions that let it happen: missing test, unclear ownership, alerting gap, deploy process. No individual named as a cause. |
| 5 | Detection and response | How it was found, and how fast. | 300 | What alerted, what did not, time to detect, time to mitigate, what slowed the response. |
| 6 | What went well | Reinforce what worked. | 200 | Specific behaviours, not generic praise. |
| 7 | Action items | Each with an owner, a date and a tracker link. | 300 | Prevent, detect, mitigate. Every action has one owner and a due date. Actions with no owner are wishes. |

**Back matter.** Appendix: logs, graphs, chat excerpts with timestamps.

**Furniture.** Severity and date in the running head; Folio bottom right; Timeline as a table, not prose.

**Evidence.** Every claim about the incident traceable to a log or a graph; times in UTC with the zone stated; impact numbers sourced.

**Checks.** No blame language; Timeline in UTC with zones; Every action has an owner and a date; Impact quantified; Contributing factors, not a single root cause.

**Sources.** https://sre.google/sre-book/postmortem-culture/

### Test plan and test report

`tech-test-plan-report` &middot; 8-20 pages, about 4000 words &middot; style: Corporate report &middot; theme: `report` &middot; A4 portrait, 1 column

**Use for.** Say what will be tested, then say what was found, with enough detail to trust the conclusion. **Reader.** Engineering leads, QA, auditors, and the release approver.

**Front matter.** Title, build or version under test, date, environment; Scope and out of scope; Approval and sign-off block.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | Scope | What is and is not tested. | 300 | Features, interfaces, platforms, data volumes, and the explicit exclusions with reasons. |
| 2 | Strategy | How the risk is covered. | 600 | Levels (unit, integration, system, acceptance), types (functional, performance, security, accessibility), techniques, and the risk each addresses. |
| 3 | Environment and data | Where it ran and with what. | 300 | Versions, configuration, test data provenance, isolation. |
| 4 | Cases | A matrix, not a list of prose. | 1200 | ID, requirement, precondition, steps, expected, actual, status. Traceability to requirements. |
| 5 | Results | Pass, fail, blocked, not run, with numbers. | 600 | Coverage against requirements, defect counts by severity, and the exit criteria verdict. |
| 6 | Defects | Each with reproduction and severity. | 600 | ID, title, severity, steps, expected, actual, environment, status, owner. |
| 7 | Conclusion | Ship or do not ship, with the evidence. | 200 | Exit criteria met or not, residual risk, and what is deferred. |

**Back matter.** Appendix: full case list, logs, performance graphs, environment manifest.

**Furniture.** Build number in the running head; Folio bottom right; Status chips using the band colours with text labels.

**Evidence.** Every case traceable to a requirement; every defect reproducible; every number counted, not estimated.

**Checks.** Exit criteria stated and assessed; Every requirement has at least one case; Defect severities defined; Environment reproducible; No unqualified pass.

**Sources.** https://www.iso.org/standard/81291.html , https://csrc.nist.gov/pubs/sp/800/115/final

### Security assessment report

`tech-security-assessment` &middot; 10-30 pages, about 5000 words &middot; style: Corporate report &middot; theme: `report` &middot; A4 portrait, 1 column

**Use for.** Report what was tested, what was found, how bad it is, and what to fix first. **Reader.** The system owner, the security team, and an auditor who may be adversarial.

**Front matter.** Title, target, assessment window, classification; Scope and rules of engagement; Assessor and authorisation reference.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | Executive summary | The risk in business terms. | 400 | Overall posture, the two or three findings that matter, and the decision the reader must make. |
| 2 | Scope and methodology | What was tested and how, per NIST SP 800-115 phases. | 500 | Targets, exclusions, techniques (review, target identification, service enumeration, vulnerability analysis, exploitation), tools with versions, constraints. |
| 3 | Findings summary | A table sorted by severity. | 200 | ID, title, severity, CVSS vector and score, affected asset, status. |
| 4 | Detailed findings | One block per finding, same structure every time. | 2500 | Description; affected component; evidence (request, response, screenshot, log); impact in business terms; CVSS vector with the arithmetic; remediation with a concrete change; references. |
| 5 | Positive observations | What was done well. | 200 | Controls that worked, so the report is not only a list of failures. |
| 6 | Remediation plan | Sequenced by risk and effort. | 400 | Immediate, 30-day, 90-day. Each item with an owner and a verification method. |
| 7 | Retest | How the fixes will be verified. | 200 | Scope, date, criteria for closure. |

**Back matter.** Appendix: raw output, tool versions, evidence index; Glossary; Assessment team and contact.

**Furniture.** Classification in the running head and the footer; Finding ID in the running head; Folio bottom right.

**Evidence.** Every finding has reproducible evidence; every CVSS score shows its vector; no finding without a remediation; no severity without a stated basis.

**Checks.** Every finding has evidence and a CVSS vector; Severities consistent with the vectors; Remediation actionable and owned; Scope and exclusions explicit; Classification marked on every page.

**Sources.** https://csrc.nist.gov/pubs/sp/800/115/final , https://www.first.org/cvss/

### Product datasheet or specification

`tech-datasheet` &middot; 2-4 pages, about 900 words &middot; style: Datasheet &middot; theme: `paper` &middot; A4 portrait, 2 columns

**Use for.** Let an engineer decide, from one or two pages, whether the part fits. **Reader.** Design engineers and procurement, comparing options.

**Front matter.** Model name and number, revision, date; One-line description; Key figures strip: 3 to 5 headline numbers.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | Overview | What it is and what it is for. | 120 | Three sentences, no marketing adjectives. |
| 2 | Key specifications | The table the reader came for. | 250 | Parameter, value, tolerance, unit, conditions, test method. Aligned decimals, units in the header. |
| 3 | Dimensions | A drawing with dimensions. | 60 | Orthographic views, dimensions with tolerances, units stated once. |
| 4 | Interfaces and connectivity | How it connects. | 150 | Connectors, pinout, protocols, voltage levels, cable types. |
| 5 | Environmental and compliance | Limits and certifications. | 150 | Operating and storage temperature, humidity, ingress protection, EMC, safety marks, RoHS and REACH status. |
| 6 | Ordering information | How to buy the right variant. | 100 | Part number table with options and accessories. |
| 7 | Revision history | What changed and when. | 80 | Revision, date, change, author. |

**Back matter.** Footnotes defining test conditions; Links to full manual and certificates.

**Furniture.** Model and revision in the running head on every page; Folio bottom right; Specification table spans the full width.

**Evidence.** Every figure with a tolerance and a condition; every compliance claim with a certificate reference; no number without units.

**Checks.** Every specification has units and conditions; Dimension drawing to scale with tolerances; Ordering table matches the variants; Revision history present; No marketing claims in the specification table.

**Sources.** https://www.iso.org/standard/75839.html , https://developers.google.com/style

### Architecture overview (C4)

`tech-architecture-overview` &middot; 10-25 pages, about 4500 words &middot; style: Corporate report &middot; theme: `report` &middot; A4 portrait, 1 column

**Use for.** Give a new engineer, or a reviewer, the map of the system at the right level of zoom. **Reader.** Engineers joining the team, architects, and reviewers assessing risk.

**Front matter.** Title, system name, version, date; Audience and what this document assumes; A one-paragraph system summary.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | Context | The system and who uses it, at level 1. | 400 | Actors, external systems, the boundary. One diagram, no internal detail. |
| 2 | Containers | The deployable units, at level 2. | 900 | Applications, services, data stores, queues. Responsibilities, technology, interfaces, and why the boundaries sit where they do. |
| 3 | Components | Inside the containers that matter, at level 3. | 900 | Only for containers with non-obvious internals. Components, responsibilities, dependencies. |
| 4 | Data | What is stored, where, and for how long. | 500 | Entities, ownership, retention, backup and restore, personal data and its lawful basis. |
| 5 | Runtime and deployment | How it runs. | 600 | Environments, topology, scaling, failure domains, deployment pipeline, rollback. |
| 6 | Cross-cutting concerns | The things that break silently. | 700 | Authentication and authorisation, observability, rate limiting, configuration, secrets, cost model. |
| 7 | Decisions and risks | Links to the reasoning. | 400 | Table of ADRs, and a risk register with mitigations. |

**Back matter.** Appendix: full diagrams at A3 if needed; Glossary; Service catalogue with owners.

**Furniture.** Diagram numbering (Figure 1: System context); Folio bottom right; Each C4 level starts a new page.

**Evidence.** Every diagram states its level and notation; every interface names its protocol; every claim about scale has a number and a source.

**Checks.** One diagram per C4 level, labelled; Every container has an owner; Data retention stated; Risks have mitigations; Diagrams legible at 100 percent, not only when zoomed.

**Sources.** https://c4model.com/ , https://adr.github.io/

## Business

### Strategy memo

`biz-strategy-memo` &middot; 3-6 pages, about 1500 words &middot; style: Corporate report &middot; theme: `report` &middot; A4 portrait, 1 column

**Use for.** Get a decision from a senior reader in five minutes. **Reader.** An executive or board who will decide, not read.

**Front matter.** To, from, date, subject; The recommendation in bold in the first three lines.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | Recommendation | The answer, before the argument. | 120 | What to do, how much it costs, what it returns, and by when. One paragraph. |
| 2 | Why now | The forcing function. | 200 | The change in the market, the deadline, or the cost of waiting. |
| 3 | Options | Three real options against shared criteria. | 600 | A table: option, cost, time to value, risk, reversibility. Include doing nothing. |
| 4 | Analysis | The evidence behind the recommendation. | 400 | The two or three numbers that decide it, with sources and assumptions stated. |
| 5 | Risks and mitigations | What could make this wrong. | 200 | Each risk with likelihood, impact and the mitigation. |
| 6 | Decision and next steps | What you need from the reader. | 150 | The decision requested, the date needed, and the first three actions with owners. |

**Back matter.** Appendix: model, sources, sensitivity table.

**Furniture.** 'Decision required' flag at the top right of page 1; Folio bottom right; One page maximum for the recommendation.

**Evidence.** Every number sourced and dated; assumptions listed explicitly; ranges rather than single-point forecasts.

**Checks.** Recommendation in the first three lines; Options include doing nothing; Every number has a source and a date; Decision requested is unambiguous; Fits in 6 pages.

**Sources.** https://www.barbaraminto.com/concept , https://www.oecd.org/content/dam/oecd/en/publications/reports/2025/08/oecd-style-guide-fourth-edition_c090cd0c/2ca15c7e-en.pdf

### Business plan

`biz-business-plan` &middot; 15-30 pages, about 7000 words &middot; style: Corporate report &middot; theme: `report` &middot; A4 portrait, 1 column

**Use for.** Show that the business can work and that the money asked for is enough and well used. **Reader.** Investors, lenders, or an internal approval committee.

**Front matter.** Cover with the company name, date, confidentiality line; One-page executive summary with the ask; Contents.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | Executive summary | The whole plan on one page. | 400 | Problem, solution, market, traction, team, ask, use of funds, the return. |
| 2 | Problem and solution | Why the customer hurts and why this fixes it. | 700 | The job to be done, current alternatives and their failure, the product in one diagram. |
| 3 | Market | Size, segments, and how you reached the number. | 800 | TAM, SAM, SOM with the arithmetic shown and every assumption named; segment definitions; growth rates with sources and years. |
| 4 | Competition and positioning | Who else solves this and why you win. | 600 | A matrix on the criteria customers actually use; positioning statement; moat and how long it lasts. |
| 5 | Go-to-market | How customers arrive and what they cost. | 700 | Channels, pricing, sales cycle, CAC, conversion assumptions, first 12 months plan. |
| 6 | Operations | How the product is delivered. | 600 | Supply chain or infrastructure, key suppliers, capacity, quality, regulatory. |
| 7 | Team | Why these people. | 400 | Founders, key hires, gaps and the plan to fill them, advisors with their actual role. |
| 8 | Financial plan | Three years, monthly for year one. | 800 | Revenue build, unit economics, P&L, cash flow, headcount, break-even, sensitivity on the two assumptions that matter. |
| 9 | Funding ask and use of funds | Exactly what the money buys. | 400 | Amount, instrument, valuation basis, allocation by category, milestones the money reaches. |
| 10 | Risks | What kills this, and what you are doing. | 400 | Market, execution, regulatory, key-person; each with a mitigation and an early warning indicator. |

**Back matter.** Appendix: financial model, cohort data, letters of intent, cap table.

**Furniture.** Company name and 'Confidential' in the running head; Folio bottom right; Financial tables in landscape if wide.

**Evidence.** Every market figure sourced with year and definition; every forecast labelled as a forecast; unit economics with the formula shown.

**Checks.** TAM arithmetic shown, not asserted; Every assumption listed; Financial statements tie to the model; Use of funds matches the milestones; Risks include the one that kills the business.

**Sources.** https://www.barbaraminto.com/concept , https://www.oecd.org/content/dam/oecd/en/publications/reports/2025/08/oecd-style-guide-fourth-edition_c090cd0c/2ca15c7e-en.pdf

### Annual report

`biz-annual-report` &middot; 40-120 pages, about 20000 words &middot; style: Annual report &middot; theme: `report` &middot; A4 portrait, bleed, spreads

**Use for.** Account for the year to owners and regulators, in a document they can navigate. **Reader.** Shareholders, analysts, regulators, employees.

**Front matter.** Cover; Key figures for the year (3 to 5); Chair's letter; CEO review; Contents with page numbers and section tabs.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | Strategic report | What the business is and how it performed. | 3000 | Business model, markets, strategy, KPIs with prior-year comparatives, principal risks. |
| 2 | Performance review | The year in numbers and explanation. | 3000 | Revenue, margin, cash, capex, segment performance; variance against prior year and guidance, with causes. |
| 3 | Governance | How decisions are made and controlled. | 2500 | Board composition, committees, remuneration policy, audit, internal control, related-party transactions. |
| 4 | Financial statements | The audited accounts. | &mdash; | Primary statements, notes in the required order, auditor's report. Never reformat statutory statements beyond the allowed presentation. |
| 5 | Sustainability and stakeholders | Impact, measured against a recognised framework. | 2500 | Material topics, targets, performance data with methodology and assurance, stakeholder engagement. |
| 6 | Shareholder information | The practical end matter. | 600 | Share price history, registrar, dividend record, calendar, contacts. |

**Back matter.** Five-year summary; Glossary of measures; Assurance statements; Cross-reference table to the reporting framework.

**Furniture.** Section tabs in the outer margin; Folio with section name; Running head with the company name; Data pages on a consistent grid.

**Evidence.** Every KPI defined, with the formula and the prior-year restatement if the definition changed; every non-financial claim backed by data with a methodology note.

**Checks.** Every KPI has a definition and a comparative; Financial statements tie to the notes; Framework cross-reference complete; Contents page numbers correct; Charts use the band palette and are labelled.

**Sources.** https://www.sec.gov/files/form10-k.pdf , https://www.globalreporting.org/standards/ , https://www.ifrs.org/

### Investor memo

`biz-investor-memo` &middot; 6-12 pages, about 3000 words &middot; style: Corporate report &middot; theme: `report` &middot; A4 portrait, 1 column

**Use for.** Give an investor the thesis, the evidence and the risk in one sitting. **Reader.** A partner or analyst who sees a hundred of these a month.

**Front matter.** Company, round, date, amount sought; One-line thesis; Contents.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | Thesis | Why this, why now, why you. | 300 | Three sentences a partner could repeat. |
| 2 | Problem | The pain, sized. | 400 | Who hurts, how much it costs them, what they do today. |
| 3 | Product | What it does, shown. | 600 | Two or three screenshots with captions that state the value, not the feature. |
| 4 | Market | The number, with its arithmetic. | 500 | Bottom-up sizing preferred; top-down only with the source and the year. |
| 5 | Traction | Evidence the market wants it. | 600 | Cohort retention, revenue by month, logo count, payback, NRR. Charts, not adjectives. |
| 6 | Unit economics | Whether growth creates or destroys value. | 500 | CAC, LTV with the formula, gross margin, payback months, contribution margin by segment. |
| 7 | Competition | Why you win and for how long. | 400 | Matrix on customer criteria; the moat and its half-life. |
| 8 | Team | Why this team can do it. | 300 | Relevant prior outcomes, not logos. |
| 9 | Ask and use of funds | What the money buys and what it proves. | 300 | Amount, milestones, runway, the next round's evidence. |
| 10 | Risks | The honest list. | 300 | Three risks with mitigations; the one that kills the company named first. |

**Back matter.** Appendix: cohort tables, financial model summary, references.

**Furniture.** Confidential in the running head; Folio bottom right; Charts at half width, caption below.

**Evidence.** Every traction number from the company's own system with the date; every market number sourced; no projection without the assumption behind it.

**Checks.** Every chart has a source and a date; Cohort data shown, not just totals; Unit economics formula shown; Risks include the fatal one; 12 pages maximum.

**Sources.** https://www.barbaraminto.com/concept , https://www.oecd.org/content/dam/oecd/en/publications/reports/2025/08/oecd-style-guide-fourth-edition_c090cd0c/2ca15c7e-en.pdf

### Market research report

`biz-market-research` &middot; 15-30 pages, about 6000 words &middot; style: Corporate report &middot; theme: `report` &middot; A4 portrait, 1 column

**Use for.** Answer a commercial question with evidence someone else can check. **Reader.** Product, marketing and leadership, who will act on the findings.

**Front matter.** Title, date, client or owner; Research questions (numbered); Method summary in five lines; Contents.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | Objectives | The questions, precisely. | 300 | What decision the research informs, and what would count as an answer. |
| 2 | Method | How the evidence was gathered. | 800 | Design (qualitative, quantitative, mixed), sample and recruitment, instruments, fieldwork dates, analysis approach, limitations. |
| 3 | Sample | Who was studied and how representative they are. | 400 | A table of segments, n, and the quotas; the population compared. |
| 4 | Findings | Four to seven findings, each an assertion with evidence. | 2500 | One finding per section: the claim, the data (chart or table), verbatim quotes with respondent IDs, and the confidence. |
| 5 | Sizing | The commercial number, with its arithmetic. | 800 | TAM, SAM, SOM or demand estimate; every assumption listed; a sensitivity range. |
| 6 | Implications | What to do about it. | 600 | Three to five recommendations, each tied to a finding, with the cost and the expected effect. |
| 7 | Limitations | What this research cannot tell you. | 300 | Sampling, self-report, timing, coverage gaps. |

**Back matter.** Appendix: questionnaire, discussion guide, full data tables, coding frame.

**Furniture.** Section and finding number in the running head; Folio bottom right; Quote blocks in a tinted panel with the respondent ID.

**Evidence.** Every finding cites its data; every quote has an ID; every market number has a source, a year and a definition; qualitative and quantitative evidence never merged into one claim.

**Checks.** Each research question answered explicitly; Every finding has evidence and a confidence; Sample table matches n in the text; Recommendations trace to findings; Limitations honest and specific.

**Sources.** https://www.oecd.org/content/dam/oecd/en/publications/reports/2025/08/oecd-style-guide-fourth-edition_c090cd0c/2ca15c7e-en.pdf , https://www.barbaraminto.com/concept

### Competitive teardown

`biz-competitive-teardown` &middot; 10-20 pages, about 4000 words &middot; style: Corporate report &middot; theme: `report` &middot; A4 portrait, 1 column

**Use for.** Compare a set of products on the criteria customers use, and say where the opening is. **Reader.** Product and leadership deciding what to build or how to position.

**Front matter.** Title, date, scope: which competitors and why; Method: what was tested, on what date, by whom; Contents.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | Scope and method | How the comparison was done, so it can be repeated. | 400 | Products, versions, plans, dates, test scenarios, evaluation rubric with weights. |
| 2 | Criteria matrix | Everything at a glance. | 300 | One row per competitor, one column per criterion, scores with the evidence reference. Colour bands with numeric labels. |
| 3 | Competitor cards | One page each, same structure. | 1800 | Positioning, target user, pricing, core flow with screenshots, strengths, weaknesses, what they will do next. |
| 4 | Positioning map | Where the space is empty. | 300 | Two axes that matter to buyers, every competitor plotted, and the gap named. |
| 5 | Implications | What to build, copy or avoid. | 600 | Table stakes, differentiators, anti-patterns, and the three moves worth making. |

**Back matter.** Appendix: screenshots with capture dates, pricing tables, source URLs.

**Furniture.** Competitor name in the running head per card; Folio bottom right; Screenshots at a consistent scale.

**Evidence.** Every claim about a competitor dated and sourced; pricing as captured on a stated date with the plan named; no inference presented as fact.

**Checks.** Every competitor scored on the same rubric; Capture dates on all evidence; Pricing includes plan and date; Positioning map axes defined; Recommendations trace to evidence.

**Sources.** https://www.barbaraminto.com/concept , https://www.oecd.org/content/dam/oecd/en/publications/reports/2025/08/oecd-style-guide-fourth-edition_c090cd0c/2ca15c7e-en.pdf

### Financial analysis memo

`biz-financial-analysis` &middot; 8-15 pages, about 3500 words &middot; style: Corporate report &middot; theme: `report` &middot; A4 portrait, 1 column

**Use for.** Turn a set of accounts or a model into a recommendation with the arithmetic visible. **Reader.** A finance lead, an investment committee, or a founder.

**Front matter.** Title, company, period, currency and units; One-line conclusion; Basis of preparation: audited, management, or model.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | Summary | The conclusion and the three numbers behind it. | 250 | Verdict, the metric that drives it, the main risk. |
| 2 | Assumptions | Everything the analysis rests on. | 600 | A table of assumptions with the source for each and a range. Growth, margin, discount rate, tax, FX. |
| 3 | Historical performance | What the numbers did. | 900 | Revenue build, margins, working capital, cash conversion, leverage. Charts with the prior three years. |
| 4 | Unit economics | Whether each sale creates value. | 600 | Contribution margin, CAC, LTV, payback, with the formula and the period. |
| 5 | Forecast and scenarios | Base, upside, downside. | 900 | Three scenarios with the driver that differs, not just different totals. Show the model's sensitivity to the two variables that matter. |
| 6 | Valuation or viability | The number the reader needs. | 700 | Method stated (DCF, comparables, or covenant headroom), the inputs, and the range. Comparables with their multiples and dates. |
| 7 | Recommendation | What to do. | 300 | The decision, the conditions, and the trigger that would change it. |

**Back matter.** Appendix: full model, source documents, definitions of every ratio.

**Furniture.** Currency and units in the running head; Folio bottom right; Tables right-aligned, negatives in brackets, units in the header.

**Evidence.** Every figure traceable to a source document or a named assumption; every ratio defined; forecast clearly separated from actual; no single-point projection without a range.

**Checks.** Assumptions table complete with sources; Historical figures tie to the accounts; Scenarios differ by drivers, not just outcomes; Every ratio defined; Recommendation has a stated trigger to reverse it.

**Sources.** https://www.ifrs.org/ , https://www.sec.gov/files/form10-k.pdf

## Policy and civic

### Policy brief

`policy-brief` &middot; 2-4 pages, about 1500 words &middot; style: Policy brief &middot; theme: `brief` &middot; A4 portrait, 2 columns

**Use for.** Give a decision-maker the problem, the options and the recommendation in two to four pages. **Reader.** A minister, adviser or committee member with ten minutes.

**Front matter.** Title stating the recommendation, not the topic; Date, author, series; One-sentence bottom line in a box.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | The problem | Why this needs a decision now. | 250 | The issue, who it affects, the scale, and the cost of inaction. |
| 2 | What the evidence says | The three or four findings that decide it. | 500 | Each finding as a bold assertion, then the evidence with sources and years. A key-figures strip or one chart. |
| 3 | Options | Real choices, including doing nothing. | 400 | Two to four options, each with cost, effect, feasibility, distributional impact and who supports or opposes it. |
| 4 | Recommendation | What to do, and how. | 300 | The option, the mechanism, the implementing body, the timeline, the cost, and the first three steps. |
| 5 | Risks and how to manage them | What could go wrong. | 200 | Three risks with mitigation and an early warning indicator. |

**Back matter.** Notes and sources; About the authors; Contact.

**Furniture.** No folio on page 1; Rule under the masthead; Recommendation box in the tint, labelled.

**Evidence.** Every number with a year and a source; official statistics separated from estimates; disagreements between sources shown rather than averaged.

**Checks.** Recommendation appears on page 1; Every figure has a year and a source; Options include doing nothing; Costs stated; Fits within 4 pages.

**Sources.** https://www.reading.ac.uk/research-innovation-hub/-/media/project/functions/research-support/documents/best-practice---writing-a-policy-brief_july-2025_final.pdf , https://www.oecd.org/content/dam/oecd/en/publications/reports/2025/08/oecd-style-guide-fourth-edition_c090cd0c/2ca15c7e-en.pdf

### Policy white paper

`policy-white-paper` &middot; 15-30 pages, about 7000 words &middot; style: Corporate report &middot; theme: `report` &middot; A4 portrait, 1 column

**Use for.** Set out a position and the evidence for it, in a form that survives scrutiny. **Reader.** Stakeholders, civil servants, journalists, and opponents looking for the weak joint.

**Front matter.** Title and subtitle; Executive summary (one page); About this paper: who wrote it, for whom, and the consultation status; Contents.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | The issue | Define the problem precisely. | 900 | Scale, affected groups, current policy, and why the current approach falls short. |
| 2 | Evidence | What is known, and how well. | 2000 | Official statistics first, then research, then stakeholder evidence. Separate official data, estimates and anecdote explicitly. |
| 3 | International comparison | What others did and what happened. | 900 | Three or four comparable jurisdictions, the policy, the outcome, and the limits of the comparison. |
| 4 | Options and appraisal | The choices, appraised consistently. | 1500 | Options with costs, benefits, distributional effects, feasibility and delivery risk. A scoring table. |
| 5 | Proposed approach | The recommendation in operational detail. | 1200 | Mechanism, eligibility, delivery body, timeline, cost, funding, legislation if needed. |
| 6 | Implementation and evaluation | How it will be run and judged. | 600 | Milestones, governance, metrics, evaluation design, review point. |
| 7 | Risks | What could fail, and what you would see first. | 400 | Risk, likelihood, impact, mitigation, indicator. |

**Back matter.** Consultation questions; References; Annexes: data tables, methodology.

**Furniture.** Section numbers in the running head; Folio bottom right; Evidence tables with source, year and definition.

**Evidence.** Official statistics cited with the collection and year; estimates labelled; every comparison states its limits; no claim from a single anecdote.

**Checks.** Executive summary stands alone; Every statistic has a source and a year; Options appraised on the same criteria; Costs and funding stated; Evaluation plan present.

**Sources.** https://www.oecd.org/content/dam/oecd/en/publications/reports/2025/08/oecd-style-guide-fourth-edition_c090cd0c/2ca15c7e-en.pdf , https://www.gov.uk/guidance/style-guide

### Impact report (GRI-aligned)

`policy-impact-report` &middot; 20-50 pages, about 9000 words &middot; style: Annual report &middot; theme: `report` &middot; A4 portrait, 1 column

**Use for.** Report what the organisation did, what changed, and how it knows. **Reader.** Funders, regulators, beneficiaries, and staff.

**Front matter.** Cover; About this report: period, boundary, framework, assurance; A message from leadership; Contents.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | Organisation and strategy | Who you are and what you are trying to change. | 1200 | Mission, activities, governance, theory of change as a diagram. |
| 2 | Material topics | What matters most, and how you decided. | 1000 | The materiality process, stakeholders consulted, the topics selected and why. |
| 3 | Performance by topic | One section per material topic. | 4000 | Target, performance against target, data table with prior years, methodology, what did not work. |
| 4 | Governance and ethics | How decisions are made and controlled. | 1000 | Board, committees, policies, complaints, anti-corruption, data protection. |
| 5 | Stakeholder engagement | Who was consulted and what they said. | 800 | Groups, methods, frequency, what changed as a result. |
| 6 | Assurance and data notes | How far the numbers can be trusted. | 600 | Assurance scope and provider, data limitations, restatements, GRI content index. |

**Back matter.** GRI content index with page references; Data tables; Glossary; Methodology notes.

**Furniture.** Topic in the running head; Folio bottom right; Data tables on the tint, one topic per spread.

**Evidence.** Every indicator with a definition, a unit, a boundary and a prior-year figure; restatements explained; qualitative claims tied to data.

**Checks.** GRI content index complete with page numbers; Every indicator defined and bounded; Prior-year comparatives present; Restatements explained; Assurance statement present or its absence stated.

**Sources.** https://www.globalreporting.org/standards/ , https://www.ifrs.org/

### Consultation response

`policy-consultation-response` &middot; 4-12 pages, about 3000 words &middot; style: Policy brief &middot; theme: `brief` &middot; A4 portrait, 1 column

**Use for.** Answer a government or regulator consultation in the form they will actually process. **Reader.** Civil servants compiling responses, and the minister who reads the summary.

**Front matter.** Respondent name, type (organisation or individual), date; Whether the response may be published; Summary of position in five bullets.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | About the respondent | Who is answering and why they are qualified to. | 200 | Organisation, remit, members, relevant experience. |
| 2 | Summary position | The answer up front. | 300 | Support, support with changes, or oppose, and the three reasons. |
| 3 | Response by question | The consultation's own numbering, verbatim questions. | 2000 | Quote each question exactly as asked, then the answer, then the evidence. Never merge two questions into one answer. |
| 4 | Alternative proposal | What you would do instead, if opposing. | 400 | The mechanism, the cost, the evidence it would work. |
| 5 | Next steps | What you will do and what you ask for. | 200 | Meetings offered, data supplied, review point. |

**Back matter.** Appendix: evidence, case studies, data tables; Contact details.

**Furniture.** Question number in the running head; Folio bottom right; Quoted questions in a tinted panel.

**Evidence.** Every answer addresses the question asked; evidence cited with source and year; no claim without support; the respondent's interest disclosed.

**Checks.** Every consultation question answered in order; Questions quoted verbatim; Position stated in the summary; Evidence cited; Publication preference stated.

**Sources.** https://www.gov.uk/guidance/style-guide , https://www.oecd.org/content/dam/oecd/en/publications/reports/2025/08/oecd-style-guide-fourth-edition_c090cd0c/2ca15c7e-en.pdf

## Health and care

### Clinical guideline summary

`health-clinical-guideline-summary` &middot; 6-12 pages, about 3000 words &middot; style: Corporate report &middot; theme: `report` &middot; A4 portrait, 1 column

**Use for.** Turn a long guideline into the recommendations a clinician can act on today. **Reader.** Clinicians in the specialty, and commissioners deciding whether to adopt it.

**Front matter.** Title, guideline source and version, date of this summary; Scope: population, setting, exclusions; How to use this summary and where it differs from the full guideline.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | Scope and population | Who the recommendations apply to. | 300 | Population, age range, setting, and the groups deliberately excluded. |
| 2 | Recommendations | Each recommendation, with its strength and evidence quality. | 1200 | One table or block per recommendation: the action, the strength (strong or conditional), the certainty of evidence, and the practical note. Never paraphrase a recommendation into something stronger than it is. |
| 3 | Evidence base | What the recommendations rest on. | 600 | Key trials or reviews, their size, and their limits. A summary-of-findings table. |
| 4 | Implementation | What it takes to follow this. | 500 | Resources, training, pathway changes, and the audit measures that show adherence. |
| 5 | Where this differs from current practice | The changes a clinician must notice. | 400 | A table: previous practice, new recommendation, reason, evidence strength. |

**Back matter.** Full reference list; Method note: how the guideline was developed and graded; Date of next review.

**Furniture.** Guideline ID and version in the running head; Folio bottom right; Strength and certainty as a two-column badge, with words not colour alone.

**Evidence.** Every recommendation carries a strength and a certainty grade; every grade traceable to the source guideline; no recommendation without a citation.

**Checks.** Every recommendation has strength and certainty; Grades match the source guideline; Population and exclusions explicit; Audit measures stated; Review date present.

**Sources.** https://www.nice.org.uk/guidance , https://www.gradeworkinggroup.org/

### Patient information leaflet

`health-patient-information-leaflet` &middot; 2-6 pages, about 900 words &middot; style: Policy brief &middot; theme: `brief` &middot; A4 portrait, 1 column, large type

**Use for.** Tell a patient what will happen, what to do, and when to worry, in language they can read at a hard moment. **Reader.** Patients and carers, often anxious, sometimes with low health literacy.

**Front matter.** Title in plain words; Who the leaflet is for; A one-line summary of what to do.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | What this is and why you need it | Plain explanation, no jargon. | 120 | What the test, treatment or condition is, in one short paragraph. |
| 2 | What happens | The sequence, in order. | 250 | Numbered steps, each one action. Say how long it takes and what it feels like. |
| 3 | What you need to do | Instructions the patient controls. | 200 | Before, during, after. Checkboxes for anything that must be remembered. |
| 4 | Risks and benefits | Honest numbers, in natural frequencies. | 200 | 'About 1 in 100 people' rather than percentages. Compare with the risk of not doing it. |
| 5 | When to get help | The red flags, unmissable. | 150 | A bordered stop callout with the exact symptoms and who to call, including out of hours. |
| 6 | Questions and contacts | Where to ask. | 100 | Clinic contact, out-of-hours number, reliable website, and a space for notes. |

**Back matter.** Glossary of the few terms used; Version and review date; Accessibility statement: large print, other languages, easy read on request.

**Furniture.** Body text 12pt minimum; Headings 16pt minimum; One column, 60 to 70 characters; No folio unless over 4 pages.

**Evidence.** Reading level checked (target school year 6 to 8); every number as a natural frequency; no instruction that depends on clinical knowledge.

**Checks.** Body 12pt or larger; Reading level at or below grade 8; Red flags in a bordered stop callout; Every instruction actionable; Contact numbers current.

**Sources.** https://www.nhs.uk/ , https://www.plainenglish.co.uk/

## Product and design

### Product requirements document

`product-prd` &middot; 6-12 pages, about 3500 words &middot; style: Corporate report &middot; theme: `report` &middot; A4 portrait, 1 column

**Use for.** Agree what is being built, for whom, and how success is measured, before design starts. **Reader.** Engineering, design, data and the approving product lead.

**Front matter.** Title, version, owner, status, date; One-paragraph summary; Decision requested, if approval is needed.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | Problem | The user problem, evidenced. | 400 | Who has it, how often, what it costs them, and the evidence (research, tickets, data). |
| 2 | Goals and success metrics | What changes if this works. | 300 | One primary metric with a baseline and a target; two guardrail metrics that must not get worse. |
| 3 | Non-goals | What this release will not do. | 200 | Explicit, because scope creep starts here. |
| 4 | Users and use cases | Who exactly, doing what exactly. | 600 | Two or three personas with the job to be done; the primary flow; edge cases that must not break. |
| 5 | Requirements | Numbered, testable, prioritised. | 1200 | Must, should, could. Each requirement one sentence, testable, with an ID for traceability to tests. |
| 6 | Experience | What the user sees, at the level of flow not pixels. | 600 | Flow diagram, states (empty, loading, error, success), copy for the critical messages. |
| 7 | Dependencies and constraints | What this needs from elsewhere. | 300 | Systems, teams, legal, data, platform versions, accessibility requirements. |
| 8 | Launch and measurement | How it gets out and how you will know. | 400 | Rollout, flags, instrumentation events, review date. |
| 9 | Open questions | What is not settled. | 200 | Question, owner, deadline. |

**Back matter.** Appendix: research links, technical notes, competitive references.

**Furniture.** Version and status in the running head; Folio bottom right; Requirement IDs in the margin.

**Evidence.** Every requirement testable; every metric has a baseline and a source; every user claim traced to research or data, not to opinion.

**Checks.** Primary metric has a baseline and a target; Non-goals stated; Every requirement has an ID and is testable; Edge states designed; Open questions owned.

**Sources.** https://www.atlassian.com/agile , https://www.nngroup.com/articles/

### UX research report

`product-ux-research-report` &middot; 10-20 pages, about 4000 words &middot; style: Corporate report &middot; theme: `report` &middot; A4 portrait, 1 column

**Use for.** Turn sessions with users into decisions the team will act on. **Reader.** Product, design and engineering, who need to know what to change.

**Front matter.** Title, study name, date, researchers; Research questions; Method and sample in five lines; Contents.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | Background and questions | Why this study, and what it had to answer. | 300 | The decision it informs, the questions, and what would change the team's mind. |
| 2 | Method | How the sessions ran. | 600 | Design, tasks, prototype or product version, participants and recruitment, session length, analysis method, limitations. |
| 3 | Participants | Who was studied. | 200 | A table: ID, segment, relevant experience, date. No names, no identifying detail. |
| 4 | Findings | Each finding an assertion with evidence and severity. | 1800 | Finding, evidence (quotes with participant IDs, observed behaviour, task metrics), severity (blocks the task, slows it, annoys), and confidence. |
| 5 | Recommendations | What to change, ranked. | 800 | Each tied to a finding, with the expected effect and the effort. Distinguish fix now, test next, monitor. |
| 6 | Limitations | What this study cannot support. | 200 | Sample, prototype fidelity, task artefact, timing. |

**Back matter.** Appendix: discussion guide, task list, raw severity table, recordings index.

**Furniture.** Finding number in the running head; Folio bottom right; Quotes in a tinted panel with the participant ID.

**Evidence.** Every finding cites at least two participants or a measured task metric; quotes verbatim and attributed by ID; no recommendation without a finding.

**Checks.** Each research question answered; Every finding has evidence and a severity; Recommendations ranked; Participant IDs used, no names; Limitations stated.

**Sources.** https://www.nngroup.com/articles/ , https://diataxis.fr/

### Brand guidelines

`product-brand-guidelines` &middot; 15-40 pages, about 3000 words &middot; style: Annual report &middot; theme: `editorial` &middot; A4 portrait, 3mm bleed

**Use for.** Let anyone produce work that looks like it came from the same organisation. **Reader.** Designers, agencies, developers, and anyone making a slide.

**Front matter.** Cover with the mark; Version and date; Contents.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | The idea | What the brand is for, in one page. | 200 | Positioning in one sentence, three personality traits, and the tone that follows. |
| 2 | The mark | How to use it and how not to. | 500 | Primary, secondary and single-colour versions; clear space measured in a unit derived from the mark; minimum size in mm and px; placement; the do-not grid with six real misuses. |
| 3 | Colour | Exact values, and the rules. | 400 | Primary, secondary, neutrals; HEX, RGB, CMYK and a spot name; contrast pairs that are approved; tints allowed and banned. |
| 4 | Typography | Which faces, which sizes, which spacing. | 400 | Families with licence notes, the scale, weights allowed, fallbacks, and what never to do. |
| 5 | Layout | The grid and the page. | 400 | Grid, margins, spacing scale, image ratios, corner radius, elevation if any. |
| 6 | Imagery | What to show and what not to. | 300 | Subject, treatment, cropping, and the stock imagery that is banned. |
| 7 | Voice | How the organisation sounds. | 400 | Three principles, with a do and a do-not example for each, in real sentences. |
| 8 | Applications | The rules applied. | 400 | Letterhead, slide, social post, signage, email signature, each with a measured specification. |

**Back matter.** Asset index and download links; Licence notes for fonts and images; Change log.

**Furniture.** Section tab in the outer margin; Folio bottom outer; Specimen pages on the tint.

**Evidence.** Every colour has four values and a contrast note; every rule has a visual example; every font has a licence status.

**Checks.** Every colour has HEX, RGB, CMYK and spot; Clear space defined in a measured unit; Minimum sizes in mm and px; Do-not examples present; Font licences stated.

**Sources.** https://m3.material.io/ , https://designsystem.digital.gov/

### Design system documentation

`product-design-system-doc` &middot; 20-60 pages, about 6000 words &middot; style: Datasheet &middot; theme: `paper` &middot; A4 portrait, 1 column

**Use for.** Let a team build consistent interfaces without asking a designer every time. **Reader.** Front-end engineers and designers, and new joiners.

**Front matter.** Title, version, last updated; What the system covers and what it does not; How to contribute.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | Principles | The four or five rules that settle arguments. | 300 | Each principle with a consequence: what it makes you do. |
| 2 | Tokens | The single source of truth. | 800 | Colour, type, spacing, radius, elevation, motion. Name, value, and where it is used. Every token with a contrast note if it carries text. |
| 3 | Foundations | Type, colour, layout, iconography. | 800 | The scale, the palette, the grid, the icon grid and stroke. |
| 4 | Components | One entry per component, same structure. | 3000 | Anatomy diagram; variants and states (default, hover, focus, active, disabled, loading, error, empty); sizes; content rules; accessibility notes; do and do-not. |
| 5 | Patterns | How components combine. | 800 | Forms, tables, navigation, empty states, errors, notifications. |
| 6 | Accessibility | The requirements, not the aspiration. | 400 | Focus order, labels, contrast, target size, motion, screen reader notes per component. |
| 7 | Contribution | How to add or change something. | 300 | Proposal, review criteria, deprecation policy, versioning. |

**Back matter.** Appendix: token table in full, changelog, migration notes.

**Furniture.** Component name in the running head; Folio bottom right; Anatomy diagrams at a fixed scale.

**Evidence.** Every component states its states and its accessibility behaviour; every token value is the implementation value, not an approximation.

**Checks.** Every component lists all states; Accessibility note per component; Tokens match the code; Do-not examples present; Changelog current.

**Sources.** https://designsystem.digital.gov/ , https://m3.material.io/ , https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html

## Editorial and publishing

### Longform feature

`editorial-longform-feature` &middot; 6-15 pages, about 4000 words &middot; style: Magazine &middot; theme: `editorial` &middot; A4 portrait, 3 columns, bleed

**Use for.** Carry a reader through a story or an argument for twenty minutes. **Reader.** A general but intelligent reader who chose to read it.

**Front matter.** Headline, standfirst (one sentence), byline, date; A full-bleed opener image or a pull quote.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | Lede | Earn the next paragraph. | 150 | A scene, a fact or a question. No throat clearing, no 'in recent years'. |
| 2 | Nut graf | Tell the reader what the piece argues and why now. | 120 | The stakes in three sentences. |
| 3 | Body sections | Three to six movements, each with a subject. | 3000 | Report, evidence, scene, quote. Each section advances the argument; subheads every 400 to 600 words. |
| 4 | Kicker | Land it. | 200 | Return to the opening image or pose the next question. No summary of what was just read. |

**Back matter.** Fact box or timeline; Methodology note if data-driven; Author bio.

**Furniture.** Running head with the section; Folio outer bottom; Drop cap on the first paragraph; Pull quotes at 1.6x body.

**Evidence.** Every factual claim attributed in the text; every number sourced; quotes verbatim and on the record unless stated.

**Checks.** Standfirst states the argument; Subheads every 400 to 600 words; Every fact attributed; No paragraph over 120 words; Kicker does not summarise.

**Sources.** https://www.chicagomanualofstyle.org/ , https://www.oecd.org/content/dam/oecd/en/publications/reports/2025/08/oecd-style-guide-fourth-edition_c090cd0c/2ca15c7e-en.pdf

### Non-fiction book proposal

`editorial-book-proposal` &middot; 15-30 pages, about 6000 words &middot; style: Monograph &middot; theme: `book` &middot; A4 portrait, 1 column

**Use for.** Sell the book before it is written. **Reader.** An acquisitions editor, then a sales and marketing meeting.

**Front matter.** Title and subtitle; Author name and platform numbers; One-page overview; Contents.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | Overview | The book in 400 words. | 400 | The argument, why it is new, who it is for, why you are the person to write it. |
| 2 | The market | Who buys it and what else they buy. | 700 | Audience segments with size evidence, comparable titles with publication year and sales where known, and the gap. |
| 3 | Competing titles | A table that shows the space. | 400 | Title, author, publisher, year, angle, what it misses. |
| 4 | Table of contents | Chapter by chapter, with a paragraph each. | 1200 | Chapter title, the argument of that chapter, and its length. |
| 5 | Sample chapter | The writing itself. | 2500 | The chapter that best shows the voice and the argument. Usually the introduction or chapter one. |
| 6 | Author | Why you, and who will hear about it. | 400 | Biography, relevant expertise, platform (audience numbers, speaking, media), and what you will do to promote it. |
| 7 | Practicalities | Length, delivery, and what you need. | 200 | Word count, delivery date, artwork, permissions, index. |

**Back matter.** Appendix: full outline, research notes, endorsements.

**Furniture.** Author name in the running head; Folio bottom right; Sample chapter in the body face at book size.

**Evidence.** Every market claim sourced; comparable sales figures dated and attributed; platform numbers from the actual accounts with the date.

**Checks.** Overview under 500 words; Competing titles table complete; Every chapter has a paragraph; Sample chapter present; Platform numbers dated.

**Sources.** https://www.chicagomanualofstyle.org/

## Personal and education

### CV or resume

`personal-cv` &middot; 1-2 pages, about 700 words &middot; style: Datasheet &middot; theme: `paper` &middot; A4 portrait, 1 column

**Use for.** Get a specific reader to shortlist you in under a minute. **Reader.** A recruiter skimming, then a hiring manager reading for evidence.

**Front matter.** Name, one line of contact details, portfolio or GitHub link; A three-line summary aimed at the target role.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | Summary | Who you are and what you do, for this role. | 60 | Role, years, domain, and the one thing you are known for. No adjectives. |
| 2 | Experience | Evidence, newest first. | 400 | Role, organisation, dates. Three to five bullets each: action, method, measured outcome. Start with the verb; end with the number. |
| 3 | Selected projects | Work that proves the claim. | 150 | Two or three projects with the problem, what you built, and the result. Link to the artefact. |
| 4 | Skills | Tools and methods, honestly graded. | 60 | Grouped, no bars or stars. Only what you would defend in an interview. |
| 5 | Education and certifications | Qualification, institution, year. | 60 | Reverse chronological. Include relevant coursework only if early career. |

**Back matter.** Optional: publications, talks, open source.

**Furniture.** Name and contact in the running head on page 2; No folio on page 1; One column, 10pt minimum, 1.3 leading.

**Evidence.** Every bullet has an outcome with a number; every number defensible in an interview; dates continuous and honest.

**Checks.** One or two pages; Every role has dates; Bullets lead with verbs and end with outcomes; No skill bar graphics; Text selectable and ATS-readable (no text in images).

**Sources.** https://learn.microsoft.com/en-us/style-guide/welcome/ , https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html

### Portfolio case study

`personal-portfolio-case-study` &middot; 4-8 pages, about 1200 words &middot; style: Portfolio &middot; theme: `editorial` &middot; A4 portrait, 3 columns

**Use for.** Show how you think, not just what it looked like at the end. **Reader.** A hiring manager or client deciding whether to work with you.

**Front matter.** Project name, your role, dates, team; One image that shows the outcome; A one-sentence result with a number.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | Context | What the situation was. | 150 | The client or product, the constraint, and why it mattered. |
| 2 | Problem | The problem, precisely framed. | 150 | What was failing, for whom, with evidence if you have it. |
| 3 | My role | What you actually did. | 100 | Scope, team size, your decisions versus the team's. Be exact; overclaiming is the fastest way to fail the interview. |
| 4 | Process | The decisions, with the alternatives. | 400 | Three to five decision points: the option chosen, the option rejected, and why. Include the dead ends that taught you something. |
| 5 | Outcome | What changed, measured. | 200 | The result with a number and its source; what shipped; what you would do differently. |
| 6 | Reflection | What you took from it. | 100 | One specific lesson, not a platitude. |

**Back matter.** Credits and collaborators; Links to the live artefact.

**Furniture.** Project name in the running head; Folio outer bottom; Images at consistent ratios, full column or full bleed.

**Evidence.** Every result number sourced (analytics, client figure, or your own measurement, stated); every image credited; role stated precisely.

**Checks.** Result has a number and a source; Role stated without overclaiming; At least one rejected alternative per decision; Images at consistent ratio; No more than 8 pages.

**Sources.** https://www.nngroup.com/articles/ , https://www.chicagomanualofstyle.org/

### Course pack or syllabus

`edu-course-pack` &middot; 6-15 pages, about 3000 words &middot; style: Manual &middot; theme: `brief` &middot; A4 portrait, 1 column

**Use for.** Tell a student what they will be able to do, how they will be assessed, and what to do each week. **Reader.** Students on day one, then weekly; and an accreditor.

**Front matter.** Course title, code, term, credits, instructor and contact; Meeting times and rooms; One-paragraph course description.

| # | Section | Job | Words | What goes in it |
|---|---|---|---|---|
| 1 | Learning outcomes | What a student can do at the end, measurably. | 200 | Four to six outcomes, each with an action verb at the right level (define, apply, analyse, evaluate, design), each mapped to an assessment. |
| 2 | Schedule | The term at a glance. | 800 | A table: week, date, topic, reading, assessment due. Every session has a topic and a reading. |
| 3 | Assessment | How the grade is built. | 600 | Components with weights, the rubric for each, deadlines, late policy, resubmission rules, and the mapping from outcomes to assessments. |
| 4 | Readings and resources | What to get and when. | 300 | Required and optional, with editions and library access; what must be read before which session. |
| 5 | Policies | The rules students will ask about. | 400 | Attendance, academic integrity, accessibility and accommodations, communication expectations, AI use. |
| 6 | Support | Where to get help. | 200 | Office hours, tutoring, wellbeing, disability services, with locations and links. |

**Back matter.** Appendix: full assignment briefs, rubrics, reading list with citations.

**Furniture.** Course code in the running head; Folio bottom right; Schedule as a full-width table with repeating header.

**Evidence.** Every outcome mapped to an assessment; every weight sums to 100; every deadline in the schedule matches the assessment section.

**Checks.** Outcomes are measurable; Outcome to assessment mapping complete; Weights sum to 100; Schedule and deadlines agree; Accessibility statement present.

**Sources.** https://www.cmu.edu/teaching/ , https://www.oecd.org/content/dam/oecd/en/publications/reports/2025/08/oecd-style-guide-fourth-edition_c090cd0c/2ca15c7e-en.pdf
