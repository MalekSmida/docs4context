# Where the templates come from

Find a document under its accountable function. Section notes identify a source specific to that part of the outline.

Docs4Context introduced the shared Definition and Content subsections so authors can see the catalog question alongside their project’s answer. [Docs4Context authoring guide](docs4context/README.md#how-to-edit-the-documentation)

## Customer Success & Support

### Support Playbook

Docs4Context follows a support case from intake through triage and escalation to the evidence needed to close it. [Docs4Context worked example](<src/docs4context/example/customer-success/Support Playbook.md>)

### User Guide

Diátaxis informs the guided first task in Getting started. Docs4Context then groups repeat tasks, administration, troubleshooting and support for readers who already use the product. [Diátaxis tutorials](https://diataxis.fr/tutorials/)

## Data & Analytics

### Dashboard Specification

Docs4Context starts with the decision a viewer needs to make and connects each dashboard view to its inputs and their freshness. [Docs4Context worked example](<src/docs4context/example/data/dashboards/Dashboard Specification - Refund operations.md>)

### Data Dictionary

The sections follow the contents the guidance lists: data objects, properties of data elements, reference data, missing-data and quality codes, and business rules. Entity-relationship diagrams stay in the Database Design page. [USGS guidance on data dictionaries](https://www.usgs.gov/data-management/data-dictionaries)

### Data Lifecycle

Docs4Context follows data across boundaries from collection to deletion. It asks authors to account for retained copies and exceptions alongside the main processing path. [Worked example from Docs4Context’s original inventory](<src/docs4context/example/data/Data Lifecycle.md>)

### Database Design

Docs4Context puts a model of the stored data alongside ownership, integrity rules, access patterns and links to the actual schema so readers can check the design against implementation. [Worked example from Docs4Context’s original inventory](<src/docs4context/example/data/Database Design.md>)

- **Integrity**. PostgreSQL illustrates the keys, uniqueness and referential constraints this section asks authors to identify in their own store. [PostgreSQL constraints](https://www.postgresql.org/docs/current/ddl-constraints.html)

### Event Tracking Plan

Docs4Context traces an emitted event through its lineage and quality checks to the dashboard that uses it. Metric formulas live in the Metrics Dictionary. [Worked example from Docs4Context’s original inventory](<src/docs4context/example/data/Event Tracking Plan.md>)

### Experiment Report

Docs4Context separates the hypothesis and design from observed results so readers can inspect the evidence for the resulting decision. [Docs4Context worked example](<src/docs4context/example/data/experiments/Experiment Report - Host calendar pilot.md>)

### Funnel and Growth Model

The stage table classifies each stage in McClure’s five categories: acquisition, activation, retention, referral and revenue. The North Star metric, the measured results by period, the drop-off diagnostics and the loops are the kit’s additions. [Dave McClure’s Startup Metrics for Pirates](https://www.slideshare.net/dmc500hats/startup-metrics-for-pirates-long-version)

### Metrics Dictionary

Docs4Context puts the definition of each metric beside the exclusions and reconciliation rules that explain why two reports might differ. [Docs4Context worked example](<src/docs4context/example/data/Metrics Dictionary.md>)

## Design & Research

### Accessibility Audit

The page follows the template’s executive summary, scope of review, review process, and results and recommended actions. The kit records the reviewers under the review process and adds remediation and retest. [W3C template for accessibility evaluation reports](https://www.w3.org/WAI/test-evaluate/report-template/)

### Customer Journey Map

Nielsen Norman Group’s actor, scenario and journey phases inform the actors, goals and stages. Docs4Context adds handoffs and recovery paths to expose who helps when a step fails. [Journey Mapping 101](https://www.nngroup.com/articles/journey-mapping-101/)

### Design System

Docs4Context groups reusable foundations and component states with usage examples and writing guidance so authors can apply a design decision consistently. [Docs4Context worked example](<src/docs4context/example/design/Design System.md>)

### Information Architecture

Docs4Context starts with the site map, then records the content types behind it, the labels that lead to each destination, and the address and classification rules that keep them stable. [Docs4Context worked example](<src/docs4context/example/design/Information Architecture.md>)

### User Experience (UX) Design Specification

Docs4Context starts with navigation and screens, then asks what changes during interaction and how a reader can verify design and accessibility decisions. [Worked example from Docs4Context’s original inventory](<src/docs4context/example/design/User Experience (UX) Design Specification.md>)

### User Experience (UX) Research Plan

Docs4Context works backward from the research objective to participant selection, the discussion guide and how the team will analyze the answers. [Docs4Context worked example](<src/docs4context/example/design/research-plans/User Experience (UX) Research Plan - Refund visibility.md>)

### User Experience (UX) Research Report

Docs4Context links a research question to observations, maps and recommendations so a reader can trace a proposed change back to the study. [Docs4Context worked example](<src/docs4context/example/design/research-reports/User Experience (UX) Research Report - Refund visibility.md>)

- **Journey**. Nielsen Norman Group’s journey map relates an actor to phases of a scenario. The kit asks for the stages and participants observed in the study. [Journey Mapping 101](https://www.nngroup.com/articles/journey-mapping-101/)
- **Empathy map**. The empathy map distinguishes what a participant says and does from what the researcher infers. The kit captures the evidence in a table. [Nielsen Norman Group on empathy mapping](https://www.nngroup.com/articles/empathy-mapping/)

### User Persona

Docs4Context pairs goals and observed behavior with an evidence section so readers can judge where the persona applies. [Docs4Context worked example](<src/docs4context/example/design/personas/User Persona - Disrupted guest.md>)

## Documentation maintainer

### Company documentation

Docs4Context maintains a common entry point to the inventory and the editing procedure. [Worked example from Docs4Context’s original inventory](src/docs4context/example/README.md)

## Engineering

### Application Programming Interface (API) Specification

Docs4Context puts the machine-readable contract alongside its consumers, failure responses, compatibility promises and a worked interaction so a client developer can use the contract. [Worked example from Docs4Context’s original inventory](<src/docs4context/example/engineering/interfaces/api-specifications/Application Programming Interface (API) Specification - Booking.md>)

- **Application programming interface (API) contract**. OpenAPI defines the HTTP API description format accepted here. The kit also accepts a link to a supported contract. [OpenAPI Specification](https://spec.openapis.org/oas/latest.html)

### Architecture Decision Record (ADR)

Adapted from Michael Nygard’s Status, Context, Decision and Consequences. Docs4Context adds the optional Related decisions section for links to other records. [Michael Nygard’s ADR format](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions)

### Command-Line Interface (CLI) or Module Contract

Docs4Context designed one outline for commands and callable modules. Readers can trace an entry point from accepted inputs to effects, errors and a runnable example. [Worked example from Docs4Context’s original inventory](<src/docs4context/example/engineering/interfaces/Command-Line Interface (CLI) or Module Contract.md>)

### Configuration Reference

Docs4Context starts with precedence because the same setting can have several sources. The remaining sections explain the winning value, its effect and how to verify a change. [Worked example from Docs4Context’s original inventory](<src/docs4context/example/engineering/Configuration Reference.md>)

### Defect Report

The ISTQB syllabus covers defect reporting, including expected and actual results. The kit groups the report into context and impact, observed behavior, and investigation and verification. [ISTQB Foundation Level syllabus](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf#page=57)

### Deployment Topology

The arc42 deployment view maps software to infrastructure. The kit adds resource ownership, network paths and environment differences so an operator can locate a running component. [arc42 deployment view](https://docs.arc42.org/section-7/)

### Development Guide

Docs4Context follows a contributor’s first successful change through setup, verification and review. Troubleshooting pairs each observed symptom with a remedy. [Worked example from Docs4Context’s original inventory](<src/docs4context/example/engineering/Development Guide.md>)

### Domain Model

Docs4Context connects each concept’s responsibility to a business invariant and the mechanism that enforces it. The class diagram expresses relationships among those concepts. [Docs4Context worked example](<src/docs4context/example/engineering/architecture/Domain Model.md>)

- **Unified Modeling Language (UML) class diagram**. UML supplies associations and multiplicities. The kit asks authors to use them to explain one business rule. [OMG UML specification](https://www.omg.org/spec/UML/2.5.1/)

### Events and Messaging

Docs4Context follows a message from producer to consumer, then asks what delivery promises hold and how to recover a failed delivery. [Worked example from Docs4Context’s original inventory](<src/docs4context/example/engineering/interfaces/Events and Messaging.md>)

- **Channels and messages**. AsyncAPI supplies a model for describing channels and messages. The kit asks for a reference to the authoritative definitions. [AsyncAPI document](https://www.asyncapi.com/docs/concepts/asyncapi-document)

### External Integrations

Docs4Context groups each outside dependency with the data it receives, its authentication mechanism, its contract and the customer impact of an outage. [Worked example from Docs4Context’s original inventory](<src/docs4context/example/engineering/interfaces/External Integrations.md>)

### How-to Guide

The page follows the template’s overview, before you start, task steps and see also. The template names the steps section after the task, and the kit gives it a fixed heading. [The Good Docs Project how-to template](https://gitlab.com/tgdp/templates/-/raw/main/how-to/template_how-to.md)

### Quality Attributes and Risks

The sections follow arc42’s quality requirements overview, quality scenarios, and risks and technical debt. The kit asks for a measurable response in each scenario and adds trade-offs, linking each to a decision. [arc42 quality requirements and risks](https://docs.arc42.org/section-10/)

### Release Notes

Keep a Changelog informs the dated release entries and grouping of user-visible changes. The kit adds space for migration guidance and a supported-versions table. [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)

### Request for Comments (RFC)

The page follows the template’s sections. The kit asks for a diagram in the reference-level explanation and adds a Decision section, because the page also records the outcome of the review. [Rust RFC template](https://github.com/rust-lang/rfcs/blob/master/0000-template.md)

### Runtime Interactions

The starting point is arc42’s runtime view of architecturally significant scenarios. The kit asks authors to trace one exchange and record what survives a failure or retry. [arc42 runtime view](https://docs.arc42.org/section-6/)

### System Architecture Document (SAD)

From arc42 the kit takes system context, building blocks, constraints and solution strategy. It adds an ownership table and links to the separate runtime and deployment pages. [arc42 template overview](https://arc42.org/overview/)

- **System context diagram in the C4 model**. C4 defines this view around one system, the people who use it and the other systems it interacts with. [C4 system context diagram](https://c4model.com/diagrams/system-context)
- **C4 container diagram**. C4 uses containers to show the applications and data stores inside a system and how they communicate. [C4 container diagram](https://c4model.com/diagrams/container)
- **Package dependency diagram**. UML supplies the package and dependency concepts. The kit pairs the diagram with a rule explaining where a change belongs. [OMG UML specification](https://www.omg.org/spec/UML/2.5.1/)
- **C4 component diagram**. C4 narrows this view to the components inside a single container. [C4 component diagram](https://c4model.com/diagrams/component)

### Technical Design Document (TDD)

Docs4Context follows a proposed change across interactions, data and interfaces, then asks how the team will verify and release it. [Docs4Context worked example](<src/docs4context/example/engineering/technical-designs/Technical Design Document (TDD) - Refund receipts.md>)

### Tenant Architecture

Docs4Context follows a tenant from identification through isolation, use of shared resources and eventual removal. The cross-tenant operations table records where exceptions are allowed. [Worked example from Docs4Context’s original inventory](<src/docs4context/example/engineering/architecture/Tenant Architecture.md>)

### Test Plan

Docs4Context starts with potential failures, maps them to tests and owners, and asks what a passing run leaves unverified. [Worked example from Docs4Context’s original inventory](<src/docs4context/example/engineering/Test Plan.md>)

- **Operational Acceptance Testing (OAT)**. Docs4Context added this optional table to make the trigger, verifier, pass condition and retained evidence explicit. [Docs4Context worked example](<src/docs4context/example/engineering/Test Plan.md#operational-acceptance-testing-oat>)

## Executive

### Budget

The guidance separates expected income, fixed costs and variable costs. The kit adds the period and assumptions, and the review of actual figures. [business.gov.au guidance on creating a budget](https://business.gov.au/finance/financial-tools-and-templates/create-a-budget)

### Company Vision & Strategy Memo

Docs4Context connects an opportunity and a target customer to the surrounding ecosystem, strategic horizons and the measures executives will review. [Docs4Context worked example](<src/docs4context/example/executive/Company Vision & Strategy Memo.md>)

### Risk Register

NIST supplies a cybersecurity risk register and schema. Docs4Context adapts the register to risks across the company and gives escalation its own section. [NIST IR 8286 Rev. 1](https://csrc.nist.gov/pubs/ir/8286/r1/final)

## Legal & Privacy

### Consent Record

Paragraph 108 names what a controller can keep to demonstrate consent: how and when it was obtained, the information provided at the time, and documentation of the consent workflow. The kit turns these into sections and adds verification. [EDPB Guidelines 05/2020 on consent](https://www.edpb.europa.eu/system/files/documents/files/file1/edpb_guidelines_202005_consent_en.pdf)

### Cookie Notice

CNIL guidance informs the focus on tracker purposes and user choices. The kit adds publication details so the owner can identify the notice a visitor sees. [CNIL guidance on cookies and trackers](https://www.cnil.fr/en/cookies-and-other-tracking-devices-cnil-publishes-new-guidelines)

### Data Processing Agreement (DPA)

The kit draws on the ICO’s topics for processing instructions, assistance and end-of-contract provisions. Its final section points readers to the executed agreement. [ICO guidance on processor contracts](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/accountability-and-governance/contracts-and-liabilities-between-controllers-and-processors-multi/what-needs-to-be-included-in-the-contract/)

### Data Protection Impact Assessment (DPIA)

The ICO assessment process informs the processing description, necessity assessment, risks, mitigations and consultation. Docs4Context also asks for a diagram of the data flows. [ICO guidance on DPIAs](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/accountability-and-governance/guide-to-accountability-and-governance/data-protection-impact-assessments/)

- **Data flow diagram (DFD) and trust boundaries**. The kit uses the data flows and trust boundaries familiar from OWASP threat modeling to show where personal data crosses a boundary. [OWASP threat modeling](https://owasp.org/www-community/Threat_Modeling)

### Privacy Notice

Article 13 lists the information a person receives when their data is collected. The kit groups those items into sections. The published notice remains the authoritative text. [UK GDPR Article 13](https://www.legislation.gov.uk/eur/2016/679/article/13)

### Privacy and Controls

Docs4Context connects each data use to a commitment, an accountable control and evidence. The final sections cover third parties and requests that cross those boundaries. [Worked example from Docs4Context’s original inventory](<src/docs4context/example/legal/Privacy and Controls.md>)

### Record of Processing Activities (RoPA)

The kit groups processing activities, recipients, transfers, retention and safeguards under three headings using the record-keeping topics in ICO guidance. [ICO guidance on documentation](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/accountability-and-governance/documentation/what-do-we-need-to-document-under-article-30-of-the-gdpr/)

### Terms of Service (ToS)

The sections follow the standard terms’ service, restrictions, payment, termination, warranty and liability topics. The provider, price, cancellation and complaint items follow the information that Schedule 2 of the UK Consumer Contracts Regulations 2013 requires before a consumer contract. The kit copies no clause text, and the published terms remain authoritative. [Common Paper Cloud Service Agreement](https://commonpaper.com/standards/cloud-service-agreement/)

## Marketing

### Competitive Analysis Report

The competitor profile chart informs the side-by-side comparison. The kit adds the decision being made, the sources for observations and the limits of the comparison. [Business Queensland competitor profile chart](https://www.business.qld.gov.au/running-business/marketing-sales/marketing/strategy-planning/competitive-advantage/competitor-profile-chart)

- **Positioning map**. The kit added this optional two-axis comparison and asks authors to explain the evidence behind each placement. [Docs4Context worked example](<src/docs4context/example/marketing/competitive-analysis/Competitive Analysis Report - Short-stay booking alternatives.md#positioning-map>)

### Competitive Battlecard

Docs4Context follows a sales conversation from identifying the alternative through evidence for differentiation to discovery questions and objections. [Docs4Context worked example](<src/docs4context/example/marketing/battlecards/Competitive Battlecard - Direct booking.md>)

### Market Research Report

The market research guide informs the questions about customers and demand and the choice of research methods. The kit asks authors to expose sizing assumptions and connect findings to a decision. [Australian Government market research guide](https://business.gov.au/marketing-and-advertising/do-market-research)

- **Market ecosystem map**. The kit added this optional diagram to show which exchanges among buyers, suppliers and intermediaries affect the decision. [Docs4Context worked example](<src/docs4context/example/marketing/market-research/Market Research Report - Independent host demand.md#market-ecosystem-map>)

### Marketing Plan

Business Queensland’s planning guidance connects marketing activities, timing and resources. The kit adds the decisions an owner will make from the results. [Business Queensland marketing plan guide](https://www.business.qld.gov.au/running-business/marketing-sales/marketing/strategy-planning/writing-strategy-plan)

### Marketing Strategy

Business Queensland distinguishes strategic direction from planned activities. The kit uses the strategy page for audience, channel choices and the measures that would justify revisiting them. [Business Queensland marketing strategy guide](https://www.business.qld.gov.au/running-business/marketing-sales/marketing/strategy-planning/writing-strategy-plan)

### Positioning & Messaging

Docs4Context asks which alternatives the audience considers, why the product is valuable to that audience and what evidence supports each claim. [Docs4Context worked example](<src/docs4context/example/marketing/Positioning & Messaging.md>)

## Operations

### Audit Report

Paragraph 9.10 lists what an audit report contains: the objectives, scope and methodology, then the findings, conclusions and recommendations. The kit groups them into three sections and follows each corrective action to its verification. [GAO Government Auditing Standards, 2024 revision](https://www.gao.gov/assets/gao-24-106786.pdf)

### Decision Log

PM² supplies the decision log as a project record. Docs4Context sets its own fields and asks who has authority to make the decisions recorded here. [European Commission PM² artefacts](https://pm2.europa.eu/pm2-artefacts_en)

### Progress Report

PM² supplies the project progress report as a recurring record. The kit organizes it around the baseline, evidence of results and decisions needed next. [European Commission PM² artefacts](https://pm2.europa.eu/pm2-artefacts_en)

### Standard Operating Procedure (SOP)

The EPA’s SOP guidance informs purpose, preparation, procedural steps, quality checks and records. Docs4Context groups these elements under three headings. [US EPA guidance on SOPs](https://www.epa.gov/sites/default/files/2015-06/documents/g6-final.pdf)

## Platform & Reliability

### Backup and Recovery Plan

The plan follows the guide’s activation and notification, recovery and reconstitution phases. The kit records the guide’s supporting information as recovery objectives and a backup inventory, and adds the evidence from the last exercise. [NIST SP 800-34 Rev. 1 contingency plan](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final)

### Capacity and Cost

Docs4Context relates workload and cost drivers to bottlenecks and scaling decisions. Authors link the measurements that support their limits. [Worked example from Docs4Context’s original inventory](<src/docs4context/example/platform/Capacity and Cost.md>)

### Incident Postmortem

Google’s postmortem practice informs the impact summary, timeline, contributing factors and corrective actions. The kit groups response and lessons so a reviewer can trace actions back to the incident. [Google SRE Workbook on postmortems](https://sre.google/workbook/postmortem-culture/)

### Incident Response

Google’s incident response practice informs the roles and coordination during an incident. Docs4Context adds a severity matrix, customer updates and a handoff to review. [Google SRE Workbook on incident response](https://sre.google/workbook/incident-response/)

### Observability

Docs4Context starts with the question a health signal answers and connects actionable alerts to owners and runbooks. The final section records what operators cannot observe. [Worked example from Docs4Context’s original inventory](src/docs4context/example/platform/Observability.md)

### Operator Runbook

Docs4Context organizes a procedure around the operator’s decisions about when to start, stop, recover, declare success or escalate. [Worked example from Docs4Context’s original inventory](<src/docs4context/example/platform/runbooks/Operator Runbook - Booking reconciliation.md>)

### Release and Rollback

Docs4Context follows one release artifact from its origin through deployment, verification, compatibility checks and recovery. [Worked example from Docs4Context’s original inventory](<src/docs4context/example/platform/Release and Rollback.md>)

### Service Catalog

Docs4Context connects each critical function to its owner, customer commitments and support coverage so a caller knows who can respond. Targets live in the Service Level Objectives page. [Worked example from Docs4Context’s original inventory](<src/docs4context/example/platform/Service Catalog.md>)

### Service Level Objectives (SLOs)

Google’s SLO guidance connects user experience to indicators, targets and error budgets. The kit puts review and response beside those definitions. [Google SRE Workbook on implementing SLOs](https://sre.google/workbook/implementing-slos/)

### Transition Checklist

PM² supplies the transition checklist as a handover artefact. The kit organizes it around responsibility, evidence of readiness and acceptance of exceptions. [European Commission PM² artefacts](https://pm2.europa.eu/pm2-artefacts_en)

## Product

### Capability Specification

Docs4Context pairs a successful scenario with decision tables, exceptions and worked examples so a reader can trace one capability to observable behavior. [Worked example from Docs4Context’s original inventory](<src/docs4context/example/product/capabilities/Capability Specification - Direct booking blocks.md>)

### Current Product Specification

Docs4Context organized this outline around what has shipped. Scope, capability links, measures and limitations let a reviewer check what a user can do today. [Worked example from Docs4Context’s original inventory](<src/docs4context/example/product/Current Product Specification.md>)

### Domain Glossary

arc42 asks for a table of terms and definitions. The kit adds an example for each term and a separate section for aliases and easily confused terms. [arc42 glossary](https://docs.arc42.org/section-12/)

### Pricing & Packaging

Docs4Context designed this outline to connect the unit a customer buys to their entitlements, billing rules and what happens when the subscription changes. [Worked example from Docs4Context’s original inventory](<src/docs4context/example/product/Pricing & Packaging.md>)

### Product Breakdown Structure (PBS)

A product breakdown structure is a hierarchy of what a project delivers. The kit applies the hierarchy to a software product’s areas, capabilities and features, and adds a feature matrix that links each feature to its specification. [Association for Project Management on product breakdown structures](https://www.apm.org.uk/resources/find-a-resource/use-of-product-breakdown-structures-and-work-breakdown-structures/)

### Product Requirements Document (PRD)

Atlassian’s guidance informs the objectives, user stories, requirements and success measures. Docs4Context makes room for workflow diagrams, edge cases and rollout questions. [Atlassian’s PRD guidance](https://www.atlassian.com/agile/product-management/requirements)

- **Actor-to-goal diagram**. The actors and goals draw on UML use cases. The kit uses a Mermaid subgraph to show the system boundary. [OMG UML specification](https://www.omg.org/spec/UML/2.5.1/)

### Product Roadmap

The guidance says a roadmap shows what the team is trying to achieve and what it is not doing, uses fixed time periods, is clear about priority, and explains who maintains it. The kit turns each point into a section and adds delivery status and dependencies. [GOV.UK Service Manual on developing a roadmap](https://www.gov.uk/service-manual/agile-delivery/developing-a-roadmap)

- **User story map**. A story map arranges user activities and tasks in narrative order and slices them into releases. The kit records the map as a table. [Jeff Patton on story mapping](https://jpattonassociates.com/the-new-backlog/)

### Product Strategy

Docs4Context asks for a target customer, an explicit choice about what to leave out and the evidence that would justify continuing the strategy. [Docs4Context worked example](<src/docs4context/example/product/Product Strategy.md>)

### Release Plan

Docs4Context connects the intended audience and scope to delivery milestones, release gates and a recovery decision. [Docs4Context worked example](<src/docs4context/example/product/release-plans/Release Plan - Refund visibility.md>)

## Security

### Identity and Access Management (IAM)

Docs4Context organized this page around the life of an identity, from authentication and permission checks to revocation and emergency access. [Worked example from Docs4Context’s original inventory](<src/docs4context/example/security/Identity and Access Management (IAM).md>)

### Incident Response Plan (IRP)

IR-8 lists what an incident response plan contains: the structure of the response capability, reportable incidents, information sharing, metrics, and review and approval. The kit adds the containment and investigation procedure with its diagram. [NIST SP 800-53 Rev. 5, control IR-8](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final)

### Information Security Policy

Docs4Context groups policy scope and assigned responsibilities with control requirements, then records how exceptions are reviewed. [Docs4Context worked example](<src/docs4context/example/security/Information Security Policy.md>)

### Secrets and Audit

Docs4Context pairs credential ownership and rotation with an audit trail so operators can explain who can revoke access and who can review its use. [Worked example from Docs4Context’s original inventory](<src/docs4context/example/security/Secrets and Audit.md>)

### Threat Model

OWASP’s threat-modeling questions guide the sequence from system modeling to threats, mitigations and verification. The kit adds a place for an owner to record residual risk. [OWASP threat modeling](https://owasp.org/www-community/Threat_Modeling)

### Vulnerability Management Policy

Docs4Context follows a finding through triage, remediation and verification so the team can state what evidence permits closure. [Docs4Context worked example](<src/docs4context/example/security/Vulnerability Management Policy.md>)

## Source reuse

Docs4Context licenses its own work under [MIT](LICENSE). Linked publications retain their own terms.
The catalog review on 1 December 2026 found no third-party template text, illustrations or forms in the shipped examples requiring a separate notice.

- **Architecture.** The kit uses arc42 concepts in four independently organized pages. Its diagrams and examples are original. Adaptations of the arc42 template, including its structure, are subject to CC BY-SA 4.0. [arc42 license FAQ](https://faq.arc42.org/questions/A-2/)
- **Decision records.** The kit credits Michael Nygard for the familiar ADR fields and supplies its own questions and decisions. Cognitect dedicated the cited article to the public domain under CC0. [Article and dedication](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions)
- **Defect and privacy records.** The kit uses its own fields and fictional examples. The ISTQB syllabus limits reuse of extracts to noncommercial purposes. Check the applicable terms before copying text from ISTQB or the ICO. [ISTQB notice, page 2](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf#page=2) · [ICO terms](https://ico.org.uk/global/copyright-and-re-use-of-materials/)
- **Outlines aligned on 10 December 2026.** Nine outlines use the section names of their sources, with the kit’s own questions and fictional examples and no copied body text. The Rust RFC template is dual-licensed under MIT and Apache-2.0. NIST publications are public information, and USGS guidance is in the US public domain. UK legislation and the GOV.UK Service Manual are under the Open Government Licence v3.0. The Common Paper Cloud Service Agreement is under CC BY 4.0. Check the W3C document licence before copying text from the evaluation report template.

Of the 46 external URLs cited at that review, it compared 39 directly and inspected four through public web versions.
The GitLab data-team page, ICO guidance index and ICO DPIA overview were unavailable for direct comparison.
A further review on 10 December 2026 replaced 34 document references in the catalog with sources opened that day. Where the table above names such a source for a structure, the outline follows it. Otherwise the reference is further reading. The ICO and ISO sites refused automated access during that review, so their pages were not read again.
The DPIA outline was checked against the ICO’s [published procedure](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/accountability-and-governance/data-protection-impact-assessments-dpias/how-do-we-do-a-dpia/).
