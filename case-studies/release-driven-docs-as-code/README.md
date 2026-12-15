# Case Study: Keeping API Documentation in Sync with Every Release

**Domain:** B2B SaaS with a public REST API (regulated industry, US market)
**My role:** Business Analyst / Technical Writer
**Type of case:** Process improvement — Docs-as-Code
**Skills shown:** process modeling (As-Is / To-Be), root cause analysis, requirements with traceability, option analysis, documentation audit method, CI/CD for documentation

> **About this case.** This is a generalized case based on my experience as a Business Analyst / Technical Writer in software projects. It does not describe a specific company, client, product, technology stack or internal document. All diagrams, examples, codes and figures are illustrative.

---

## TL;DR

| | |
|---|---|
| **Problem** | In teams with short release cycles, documentation is often updated after the release: through demos, hand-written release notes and searching for old wiki pages. API reference, internal pages and release notes slowly drift apart. |
| **Approach** | Model the As-Is process, find the root cause, audit the documentation with a drift checklist, define requirements, compare solution options. |
| **Solution** | Docs-as-Code: documentation lives with the code, changes in the same pull request as the feature, is checked automatically, and is published with every release together with generated release notes. |
| **Target outcome** | Docs published on release day; release notes reviewed in minutes instead of written by hand; one source of truth for endpoints, fields and error codes. |

---

## 1. Context

A typical B2B SaaS platform in a regulated industry has several audiences for its documentation:

```mermaid
flowchart LR
    T[Product team<br/>developers, QA, BA] --> D[Documentation]
    D --> C[Client integration teams<br/>API reference]
    D --> S[Support team<br/>error codes, release notes]
    D --> U[End users<br/>product guides]
    D --> A[Compliance<br/>change history]
```

| Audience | What they need |
|---|---|
| Client integration teams | Accurate API reference: endpoints, fields, error codes, versions |
| Support team | Correct error descriptions and release notes on release day |
| End users | Guides for new features |
| Developers and QA | Current functional requirements and business rules |
| Compliance | Traceable changes; no personal or sensitive data in examples |

In a regulated domain, a wrong field description or error code is not only an inconvenience: it can cause failed integrations, delays for end customers and compliance risks.

## 2. My role

- Wrote functional requirements and feature pages: user stories, acceptance criteria, context diagrams, workflows.
- Documented REST APIs: request/response parameters, error handling, logging.
- Prepared release notes for each release.
- Created system and process diagrams.
- In this case: analyzed the documentation process and designed the To-Be workflow.

## 3. Typical documentation landscape (As-Is)

| Document type | Where it usually lives | Who updates | When |
|---|---|---|---|
| Public API manual | Word/PDF file | Different developers over the years | When someone remembers |
| Feature and integration pages | Wiki | BA / technical writer | After sprint demos |
| Release notes | Wiki or email | BA / technical writer, by hand | Every release |
| Support know-how | Personal notes, chats | Individuals | Ad hoc |
| Diagrams | Separate diagram files | BA / technical writer | Rarely |

## 4. Problem

### As-Is process

```mermaid
flowchart TD
    A[Sprint: developers implement features<br/>no documentation tasks in the backlog] --> B[Sprint demo<br/>writer learns what changed]
    B --> C[Writer searches the wiki<br/>for old pages on the topic]
    C --> D[Manual updates in the wiki;<br/>API manual edited separately]
    D --> E[Release notes written by hand]
    E --> F((Docs lag behind the code<br/>and contradict each other))

    style F fill:#FAECE7,stroke:#993C1D,color:#712B13
```

### Documentation drift checklist

To make the problem measurable, I use a checklist of typical drift patterns. Each pattern is easy to find in a manual audit and easy to prevent with automation.

| # | Drift pattern | How to detect it | Risk |
|---|---|---|---|
| 1 | Several version labels in one document (cover, header, file name, revision log) | Compare all version mentions | Readers cannot tell which version they use |
| 2 | Revision log not linked to releases or tasks | Compare log dates with the release calendar | Unknown which product release is described |
| 3 | Overview out of sync with the body | Compare the method list with the method sections | Readers miss features |
| 4 | Copy-paste errors in field descriptions (e.g. first/last name swapped) | Read descriptions next to field names | Integration mistakes on key fields |
| 5 | The same error code means different things in different documents | Compare all error tables | Wrong error handling by clients and support |
| 6 | Several error codes share one message | Look for duplicate messages | Clients cannot react to different errors |
| 7 | Reference data available only on request | Check how clients get lookup lists | Extra support load |
| 8 | Client-specific values in a shared document | Search for hard-coded values | Confusion; confidentiality risk |
| 9 | Environment URLs typed by hand (e.g. `localhost`) | Search for hosts and ports | Wrong URLs when pages are reused |
| 10 | No documentation tasks in the backlog | Check stories for docs tasks | Docs work is invisible and always late |

### Root cause (5 Whys)

| Why? | Answer |
|---|---|
| Why do readers see outdated or conflicting information? | Docs are updated after the release, by different people, in different tools. |
| Why after the release? | The writer learns about changes at the demo, not during development. |
| Why only at the demo? | Docs are not part of the backlog or the Definition of Done. |
| Why are they not part of the workflow? | Docs live in files and a wiki, separate from the code and the pull requests. |
| Why does nothing catch errors? | Fields, error codes and versions are typed by hand, and nothing checks them automatically. |

**Root cause:** documentation is disconnected from the code in **time** (after the sprint), in **tools** (files and wiki vs repository) and in **planning** (no tasks), and reference information is typed by hand.

## 5. Stakeholders

| Stakeholder | Interest | Influence |
|---|---|---|
| Development team and team lead | Little extra work, clear rules | High |
| BA / Technical writer | See changes early, review rights | Medium |
| QA | Docs that match tested behavior | Medium |
| Support team | Correct error codes and release notes on release day | Medium |
| Product owner | Faster client onboarding, fewer support questions | High |
| Client integration teams | Current, versioned API reference | High (external) |
| Compliance | Traceability, no sensitive data in docs | High |

## 6. Requirements

### Business requirements

| ID | Requirement |
|---|---|
| BR-01 | Client-facing API documentation must match every released version. |
| BR-02 | Release notes must be ready on release day. |
| BR-03 | Endpoints, fields, error codes and reference data must have one source of truth. |
| BR-04 | Every documentation change must be traceable to a task and a release. |

### Functional requirements

| ID | Requirement | Traces to |
|---|---|---|
| FR-01 | Documentation is stored as Markdown in the same repository as the code (`/docs`). | BR-01, BR-04 |
| FR-02 | The OpenAPI specification, including field descriptions, is generated from code annotations at build time. | BR-01, BR-03 |
| FR-03 | The methods overview is generated from the specification. | BR-01, BR-03 |
| FR-04 | Error codes are kept in one catalogue per API layer and rendered into the docs. | BR-03 |
| FR-05 | Reference lists are available to clients through an endpoint or a generated page. | BR-03 |
| FR-06 | The docs version is set automatically from the release version. | BR-01, BR-04 |
| FR-07 | Each story that changes behavior has a docs task or a "Docs updated" item in its Definition of Done. | BR-01 |
| FR-08 | A pull request that changes the API cannot be merged without changes in `/docs` or the spec. | BR-01 |
| FR-09 | The BA / technical writer is a required reviewer for `/docs`. | BR-04 |
| FR-10 | Commit and PR titles follow Conventional Commits and include the task ID. | BR-02, BR-04 |
| FR-11 | On each release, the pipeline generates release notes from merged PRs and publishes versioned docs. | BR-01, BR-02 |
| FR-12 | Endpoint base URLs come from environment configuration. | BR-01 |

### Non-functional requirements

| ID | Requirement |
|---|---|
| NFR-01 | **Data protection:** examples use synthetic data only; the pipeline scans docs for patterns that look like personal data. |
| NFR-02 | **Confidentiality:** no client names or client-specific values in public docs. |
| NFR-03 | **Access:** internal pages stay private; only the client API reference is public. |
| NFR-04 | **Quality:** broken links and style issues fail the docs build. |
| NFR-05 | **Speed:** docs preview is available within minutes of a push. |

## 7. Solution options

| Criteria | A. Keep files and wiki, add process rules | B. Docs-as-Code | C. Hybrid: Markdown in Git, auto-published to the wiki |
|---|---|---|---|
| Docs linked to code version | No | Yes | Yes |
| Field descriptions from code | No | Yes | Yes |
| Release notes automated | No | Yes | Yes |
| Versioned docs | Manual copies | Yes | Limited |
| Change for readers | None | New docs site | None |
| Effort | Low, but rules are easy to skip | Medium (setup) | Medium–high (sync tooling) |

**Recommendation: B for client-facing API docs; the wiki stays for discovery and meeting notes.** Option C is a fallback if stakeholders want to keep reading everything in the wiki — see the [working example](example/).

## 8. To-Be process

```mermaid
flowchart TD
    A[Story in the backlog<br/>with docs task / DoD item] --> B[One pull request:<br/>code + annotations + /docs]
    B --> C[Pipeline checks:<br/>OpenAPI generated, link check,<br/>data scan, docs-changed rule, preview]
    C --> D[Review: developer + BA/TW<br/>required reviewer on /docs]
    D --> E[Merge: Conventional Commit<br/>with task ID]
    E --> F[Release]
    F --> G[Release notes generated<br/>from merged PRs]
    F --> H[Versioned API docs published<br/>version taken from the release]
    G --> I((Docs and release notes<br/>ship together with the code))
    H --> I

    style A fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style B fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style C fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style D fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style E fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style G fill:#EEEDFE,stroke:#534AB7,color:#3C3489
    style H fill:#EEEDFE,stroke:#534AB7,color:#3C3489
```

### Where the documentation lives in the To-Be

```mermaid
flowchart LR
    subgraph Repo[Code repository]
        Code[API code<br/>+ annotations] -->|build| Spec[openapi.json]
        Data[error-codes.yml<br/>reference data]
        Docs[Markdown guides in /docs]
    end
    Spec --> Site[Versioned docs site]
    Data --> Site
    Docs --> Site
    Repo -->|merged PRs| RN[Release notes]
    Site --> Clients[Client integration teams]
    RN --> Support[Support and clients]
```

### Example: one page, two outputs

The [`example/`](example/) folder shows Option C in practice. One page is written in Markdown and converted to Confluence storage format by a script; a CI workflow publishes it after each merge.

| | |
|---|---|
| Source (edit here) | [`example/address-validation.md`](example/address-validation.md) |
| Generated Confluence version | [`example/address-validation.confluence.xhtml`](example/address-validation.confluence.xhtml) |
| Conversion script | [`example/md_to_confluence.py`](example/md_to_confluence.py) |
| Publishing workflow | [`example/publish-to-confluence.yml`](example/publish-to-confluence.yml) |

### How the To-Be prevents each drift pattern

| Drift pattern | Prevented by |
|---|---|
| 1. Several version labels | FR-06: version set by the release pipeline |
| 2. Log not linked to releases | FR-10, FR-11: history built from PRs and tasks |
| 3. Overview out of sync | FR-03: overview generated from the spec |
| 4. Copy-paste errors in fields | FR-02: descriptions live next to the field in code and are reviewed in the PR |
| 5–6. Conflicting or ambiguous error codes | FR-04: one catalogue per layer, reviewed by BA/TW |
| 7. Reference data on request | FR-05: self-service endpoint or generated page |
| 8. Client-specific values | NFR-02 + review checklist |
| 9. Hand-typed URLs | FR-12: environment variables |
| 10. No docs tasks | FR-07, FR-08: DoD item and merge rule |

## 9. Gap analysis

| Area | As-Is | To-Be | How the gap is closed |
|---|---|---|---|
| Planning | No docs tasks | Docs task / DoD item per story | Update the story template |
| Discovery of changes | Sprint demo | Pull request | Docs in the same PR as code |
| API reference | Word/PDF, edited by hand | Generated OpenAPI, versioned | Spec generator + docs site |
| Field descriptions | Typed by hand | Annotations in code | Review in PR |
| Error codes | Separate tables | One catalogue per layer | Agree codes, render into docs |
| Release notes | Written by hand | Generated, short review | Conventional Commits + generator |
| Support know-how | Personal notes | `/docs/support/` pages | Convert notes into a guide |

## 10. Implementation roadmap (2-week sprints)

| Sprint | Scope |
|---|---|
| 1 | "Docs updated" in the Definition of Done; docs task in the story template; agree commit format |
| 2 | Generate OpenAPI from code; move field descriptions into annotations |
| 3 | Create one error-code catalogue per layer |
| 4 | Migrate the API manual to Markdown guides + generated reference; set up versioning |
| 5 | Self-service reference data; remove client-specific values from public docs |
| 6 | Merge rules (required reviewer, docs-changed check); automated release notes |
| Ongoing | Measure KPIs; retrospective after 3 releases |

## 11. KPIs (targets)

| KPI | Typical starting point | Target |
|---|---|---|
| Time to prepare release notes | About an hour per release, by hand | A few minutes of review |
| Delay between release and updated docs | Days to weeks | Same day |
| Stories with a docs task / DoD item | Not tracked | 100% of behavior-changing stories |
| Drift patterns found in audit | Baseline from the first audit | 0 for patterns 1–4 and 9 (prevented by automation) |
| Sources of truth for error codes | Several tables | 1 per layer |

## 12. Risks and mitigations

| Risk | Mitigation |
|---|---|
| Developers see docs as extra work | Small doc edits per PR; BA/TW helps with wording during review |
| Error-code differences are intentional (different layers) | Separate catalogues per layer, clearly named and linked |
| Sensitive data copied into examples | Synthetic data policy, automated scan, review checklist |
| Migration takes too long | Migrate the public API first, internal pages later |
| Stakeholders prefer the wiki | Option C: publish Markdown to the wiki automatically |

## 13. What I learned

- Documentation problems are usually **process** problems: if docs have no place in the sprint, they will always be late.
- A simple audit checklist turns "the docs feel outdated" into concrete, countable findings.
- Anything that changes often (fields, error codes, reference lists, URLs, versions) should be generated from one source, not typed by hand.
- In a regulated domain, the documentation process itself must protect data: synthetic examples and automated checks are requirements, not extras.

## Artifacts in this folder

| File | What it shows |
|---|---|
| [`example/`](example/) | One page in Markdown converted to Confluence (Option C in practice) |
| [`artifacts/error-codes.yml`](artifacts/error-codes.yml) | Error-code catalogue separated by API layer (fictional codes) |
| [`artifacts/docs-ci.yml`](artifacts/docs-ci.yml) | Sample CI workflow: docs-changed rule, data scan, docs build |
| [`artifacts/pull_request_template.md`](artifacts/pull_request_template.md) | PR template with a documentation checklist |
