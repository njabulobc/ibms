1. Introduction
1.1 Purpose
This document defines the functional and non-functional requirements for the Insurance Brokerage Management System (IBMS). IBMS supports the end-to-end operational lifecycle of a short-term insurance brokerage, from client onboarding through quotation, policy issuance, premium collection, insurer interaction, claims handling, accounting controls, and reporting.
1.2 Scope
IBMS shall provide capabilities across the following domains:
•	Client Management
•	Exposure (Insured Item) Management
•	Insurer Offerings (Product/Cover Catalogue)
•	Quotation Management
•	Policy Administration
•	Premium Billing, Receipting and Allocation
•	Insurer Communication and Evidence Logging
•	Endorsements and Renewals
•	Claims Management
•	Accounting Controls and Reconciliation Support
•	Reporting and Analytics
1.3 Definitions and Key Distinctions
To avoid common implementation errors, IBMS distinguishes between client-owned exposures and insurer-defined offerings. The system must preserve this separation throughout workflows, documents, and reporting.
Term	Meaning
Client	A legal/financial entity serviced by the broker; anchor for all records.
Exposure / Insured Item	A client-owned object or liability proposed for cover (e.g., vehicle, property, liability).
Insurer Offering	Insurer-defined product/cover structure, sections, clauses, exclusions, and eligibility rules.
Quotation (Quote)	A non-binding proposal mapping exposures to an insurer offering with proposed price and terms.
Policy	A binding insurance contract created only from an accepted quotation and issued/activated with insurer backing.
Endorsement	A controlled post-inception change that creates a new contractual state and may change premium/terms.
Receipt	Evidence of money received from a client (or on behalf of a client).
Allocation	Assignment of receipt value to one or more policies and premium components (premium, levies, stamp duty, fees).
Reversal	A corrective financial entry that negates a prior receipt/allocation; never a destructive edit.
Dispatch Log	Evidence record of a communication sent to an insurer (what/when/how/proof).
Claim	A policy-linked loss event tracked from notification through settlement or repudiation.

1.4 System Principles
1.	Client anchoring: no business record exists without a client association.
2.	Exposure before cover: exposures must exist before quoting or issuing cover.
3.	Offering governs coverage: cover structures and eligibility come from insurer offerings.
4.	Quote is not a contract: a quote never creates cover.
5.	Policy is legal cover: legal insurance begins at policy issuance/activation.
6.	Money is immutable: financial records are not edited; corrections occur via reversals with audit trail.
7.	Contracts are versioned: endorsements and renewals preserve historical states.
8.	Evidence-first communication: insurer interactions are recorded with proof.
9.	Controlled operations: sensitive financial actions require approvals and separation of duties.
10.	Reporting reflects portfolio reality: operational and financial reports reflect recorded transactions and contract states.
 
2. System Overview
2.1 High-Level Operational Chain
The brokerage lifecycle supported by IBMS is operationally represented as:
Client → Exposure → Quote → Policy → Receipt/Allocation → Insurer Dispatch → Claims → Accounting Controls → Reports
2.2 Actors and Roles
IBMS shall support at minimum the following roles (configurable):
•	Front Office / Client Services
•	Underwriting / Placement Officer
•	Claims Handler
•	Cashier
•	Finance Supervisor
•	Branch/Operations Manager
•	System Administrator
•	Auditor (read-only)
2.3 External Systems (Optional Integrations)
IBMS may integrate with external services where available:
•	Email/SMS gateways for quote issuance, reminders, and insurer dispatch notifications
•	Insurer portals/APIs for document submission and policy/claim notifications
•	Accounting systems (e.g., Pastel/Sage) for posting batches and reconciliation support
•	Payment gateways/mobile money for receipt capture (where applicable)
 
3. Functional Requirements
3.1 Client Management
The system shall manage clients as legal and financial entities that anchor all operations.
•	The system shall capture and maintain client identity, contact, and compliance details.
•	The system shall classify clients by segment (e.g., Individual, Corporate, SSB, ZNA, etc.).
•	The system shall support client status management (Draft, Active, Suspended, Archived).
•	The system shall support attachment of client documents (IDs, company registration, mandates, etc.).
•	The system shall maintain an immutable audit history of client changes (who/when/what).
•	The system shall prevent creation of exposures, quotes, policies, receipts, allocations, and claims without a client link.
3.2 Exposure (Insured Item) Management
An exposure is a client-owned insured item or liability. Exposures are the broker’s representation of what is being insured.
•	The system shall register exposures belonging to exactly one client.
•	The system shall support exposure types (Vehicle, Property, Liability, Personal Accident, Travel, etc.).
•	The system shall capture type-specific underwriting attributes (e.g., VIN/registration, location, sum insured, usage).
•	The system shall support attachment of exposure documents (valuations, logbooks, photos, certificates).
•	The system shall allow an exposure to be referenced by multiple quotations over time.
•	The system shall prevent quotation or policy issuance without at least one exposure.
•	The system shall support exposure state gating: Draft → Quotable, based on required attributes/documents.
Recommendation (technical alignment)
•	Existing IBS schemas represent exposures in product-specific tables (e.g., assets vs vehicles).
•	Implement a unified Exposure abstraction (service layer and/or database view) so workflows are consistent across lines of business.

3.3 Insurer Offerings (Product/Cover Catalogue)
Insurer offerings define available cover structures, sections/subsections, clauses, exclusions, eligibility rules, and (optionally) rating inputs.
•	The system shall maintain insurers and their offerings.
•	An offering shall define line of business/class, sections/subsections, standard clauses/exclusions, and document requirements.
•	The system shall support insurer-specific eligibility constraints (e.g., maximum sum insured, required security, territorial limits).
•	The system shall allow offerings to be activated/deactivated per insurer.
•	The system shall support offering versioning when insurers change terms over time.
3.4 Quotation Management
A quotation is a non-binding proposal mapping exposures to one or more insurer offerings with proposed prices and terms.
•	The system shall create and manage quote drafts for a client.
•	A quote shall reference one or more exposures.
•	The system shall support multiple insurer options per quote (each option = offering + premium/terms).
•	The system shall allow editing of quotes while in Draft/Negotiation status.
•	The system shall support quote issuance (print/email/export) including a clear disclaimer that it is not cover.
•	The system shall support quote expiry and prevent conversion after expiry unless revalidated.
•	The system shall support quote outcomes: Accepted, Rejected, Expired, Withdrawn.
•	The system shall maintain a quote change history (who/when/what).
Recommendation (quote expiry)
•	Persist a QuoteExpiryDate (or equivalent) to make expiry deterministic and auditable.
•	If derived (e.g., DateCreated + X days), the derivation rule must be configurable and recorded per quote.

3.5 Policy Administration
A policy is a binding insurance contract created only from an accepted quote and issued/activated under an insurer offering.
•	The system shall create a policy only from an Accepted quote.
•	Each policy shall have a unique policy number and insurer reference where applicable.
•	A policy shall record cover start and end dates and the insurer(s) providing cover.
•	A policy shall attach insured exposures as per the accepted quote.
•	A policy shall store contract documents: schedule, cover note, debit note, endorsements, renewal documents.
•	The system shall support the policy lifecycle states: Active, Endorsed, Suspended, Cancelled, Expired, Renewed.
•	The system shall preserve historical policy states (no destructive edits of contractual history).
•	The system shall support renewals as new contractual instances linked to prior policies.
Recommendation (policy state model)
•	Represent policy lifecycle as an explicit state code (not only boolean flags).
•	Where legacy schemas use multiple flags/dates, define a single derived PolicyState consistently across the application and reports.

3.6 Premium Billing, Receipting and Allocation
The system shall manage premium billing and money received in a deterministic, auditable manner.
•	The system shall generate premium billing artefacts (debit notes) per policy, endorsement, and renewal as required.
•	The system shall support premium components: premium, levies, stamp duty, and broker fees/charges (configurable).
•	The system shall record receipts for payments received, including method, reference, cashier, timestamps, and client association.
•	The system shall allocate receipt amounts to one or more policies and to premium components.
•	The system shall support partial payments and multi-policy allocations.
•	The system shall compute outstanding balances per policy and per client based on billed amounts and allocations.
•	The system shall support bulk receipt import (e.g., Excel) with validation and error reporting.
•	The system shall prohibit deletion of receipts/allocations; corrections shall be performed via reversals with reason codes.
•	Reversals shall require supervisor approval and shall be fully auditable.
Recommendation (allocation model)
•	Where existing schemas use reconciliation/matching tables, introduce (or emulate) a dedicated allocation ledger for clarity: Receipt → Allocation(s) → Policy/Component.
•	Ensure allocation totals reconcile to receipt totals and billed totals; expose unallocated balances explicitly.

3.7 Insurer Communication and Evidence Logging
The system shall record all insurer interactions as evidence-grade entries suitable for audit and dispute resolution.
•	The system shall log dispatches to insurers, including debit notes, instructions, claim notifications, and document submissions.
•	Each dispatch entry shall record: communication type, channel, timestamp, sender, and proof of dispatch (message ID/upload receipt/scanned proof).
•	The system shall allow linking dispatch entries to policies, endorsements, renewals, and claims.
•	The system shall support retrieval of complete communication history per insurer, client, policy, and claim.
Recommendation (communication log)
•	Introduce an InsurerDispatchLog (or CommunicationLog) entity and link stored documents/proof records to it.
•	Do not rely on free-text notes alone for evidence; store structured dispatch metadata.

3.8 Endorsements and Renewals
Policies are living contracts. Endorsements modify in-force policies and renewals create new contractual instances.
•	The system shall create endorsements only for Active policies.
•	Endorsements shall support changes to exposures, sums insured, coverage limits, terms/excesses, and premiums/charges.
•	Each endorsement shall have an effective date, type/reason, and approval metadata as configured.
•	Each endorsement shall create a new policy state and preserve the prior state for audit/legal traceability.
•	The system shall generate debit/credit artefacts resulting from endorsements where applicable.
•	Renewals shall create a new policy linked to the prior policy and support renewal notices and tracking.
3.9 Claims Management
Claims represent insured loss events under a policy and are tracked through settlement or repudiation.
•	The system shall register claims against a specific policy and client.
•	The system shall record notification date, loss date, description, cause, and exposures involved where applicable.
•	The system shall support attachment of claim documents (photos, police reports, assessor reports, invoices).
•	The system shall support claim workflow statuses, including: Notified, Under Review, Submitted to Insurer, In Assessment, Settled, Repudiated (configurable).
•	The system shall support diary follow-ups (next action date) and reminders.
•	The system shall support claim severity classification with at minimum: Green (Fresh), Orange (Delayed), Red (Critical).
•	Severity rules shall be configurable and shall drive escalations and reporting.
Recommendation (severity field)
•	Persist a SeverityCode (Green/Orange/Red) or compute deterministically from diary dates and SLAs; ensure the rule is consistent across reports.

3.10 Accounting Controls and Reconciliation Support
The system shall enforce controls for cash handling, approvals, and reconciliation to reduce fraud and error.
•	The system shall support day-end close workflows for cashiers (close session, compute totals, produce day-end report).
•	The system shall enforce separation of duties (e.g., cashier cannot approve their own reversals or close verification).
•	The system shall require supervisor approval for reversals, day-end close verification, and write-offs/credits where configured.
•	The system shall support bank deposit recording and reconciliation support by period.
•	The system shall provide discrepancy reporting (cash vs expected, allocations vs receipts, insurer remittance due vs paid).
•	The system shall support optional posting/export of batches to accounting systems (e.g., Pastel/Sage) where required.
Recommendation (cashier sessions)
•	Introduce explicit CashierSession and SupervisorApproval records (open/close, declared vs expected totals, verification timestamps).
•	Where posting tables exist, link postings to the approved day-end session for traceability.

3.11 Reporting and Analytics
The system shall provide operational intelligence and compliance reporting across portfolio, finance, and service delivery.
•	The system shall provide premium written reports by period, insurer, class, and broker/agent where applicable.
•	The system shall provide outstanding premium/aged debtors reports per client and policy.
•	The system shall provide receipt and allocation summaries, including unallocated receipts and unresolved balances.
•	The system shall provide portfolio reports: active, lapsed, cancelled, expired, renewed, suspended policies.
•	The system shall provide endorsement activity reports including premium deltas.
•	The system shall provide claims dashboards including status distribution, severity, and turnaround time.
•	The system shall provide supervisory oversight reports (reversals, approvals, day-end closures).
 
4. Operational Workflows and State Gates
4.1 Client Onboarding Workflow
Workflow: Client walks in → Capture details → Upload ID/documents → Classify client type → Activate profile
•	The system shall support Draft → Active client activation once required details and documents are captured.
•	The system shall prevent issuing quotes/policies for non-Active clients unless a privileged override is granted and logged.
4.2 Exposure Capture Workflow
Workflow: Select client → Capture exposure → Attach documents → Exposure becomes quotable
•	The system shall validate exposure completeness (attributes and required documents) before marking the exposure as Quotable.
•	Required documents may depend on insurer offering rules or product configuration.
4.3 Quotation Workflow
Workflow: Select client + exposure(s) → Select insurer(s)/offering(s) → Price options → Issue quote
•	The system shall present insurer options that are compatible with the exposure type and eligibility rules.
•	All quote outputs shall state clearly that the quotation is not cover.
4.4 Quote to Policy Conversion Workflow
Workflow: Client accepts quote → Convert to policy → Generate cover note and debit note → Policy becomes Active
•	The system shall require quote acceptance and validation gates (expiry, required documents, and insurer confirmation where configured).
•	Policy activation marks the point at which legal cover begins.
4.5 Policy Lifecycle Workflow
Workflow: Active → Endorsement/Cancellation/Expiry → Renewal
•	Endorsements shall create a new contractual state and preserve the prior state.
•	Cancellation shall record effective date and reason.
•	Renewal shall produce a new policy linked to the prior contract.
4.6 Premium and Receipting Workflow
Workflow: Client pays → Receipt → Allocation to components → Balances updated
•	Allocations shall support premium, levies, stamp duty, and fees.
•	Partial payments, bulk uploads, and reversals (with supervisor approval) shall be supported.
4.7 Insurer Communication Workflow
Workflow: Policy created → Send debit note/instructions → Attach documents → Record dispatch log
•	Dispatch logs shall record what was sent, how it was sent, and proof of dispatch.
4.8 Claims Workflow
Workflow: Claim reported → Insurer notified → Documents uploaded → Diary follow-up → Severity tracking → Settlement/repudiation
•	The system shall support Green/Orange/Red severity classification with configurable rules.
•	Diary follow-ups shall drive reminders and escalation reports.
4.9 Day-End Accounting Workflow
Workflow: Cashier closes day → Day-end report → Verify totals → Supervisor approval → Optional posting to accounting system
•	Day-end closure and supervisor verification shall be recorded with immutable audit trails.
•	Optional posting/export shall be linked to the approved day-end closure where used.
4.10 Reporting Workflow
Workflow: System aggregates → Premium reports → Performance dashboards → Segmentation → Claims dashboards → Supervisor overview
•	Reports must reflect the same allocation, state, and lifecycle rules used operationally.
 
5. Non-Functional Requirements
5.1 Security
•	Role-based access control with least-privilege permissions.
•	Strong authentication and credential security.
•	Audit logging for all high-risk actions (finance, contract changes, approvals).
•	Data access segregation where multiple branches/divisions exist (optional).
5.2 Integrity and Reliability
•	Financial operations shall be atomic and consistent (receipt + allocation + reversal).
•	Contract changes shall preserve historical policy states.
•	The system shall validate referential consistency among clients, exposures, quotes, policies, receipts, and claims.
5.3 Performance and Availability
•	Support concurrent users typical of brokerage operations.
•	Operational screens should respond within business-acceptable timeframes.
•	Reports should be optimized; heavy reports may be scheduled/exported.
5.4 Compliance and Auditability
•	Support audit trails for financial and contractual actions.
•	Support dispute resolution via communication logs with proof of dispatch.
•	Support reconciliation workflows and supervisory controls.
5.5 Maintainability and Extensibility
•	Modular architecture aligned to domains (client, exposures, offerings, quotes, policies, finance, claims).
•	Configurable status flows, document requirements, and approval rules.
•	Extensible to insurer APIs and additional payment methods.
 
6. Technical Validation Notes (Alignment with Existing IBS Tables)
This section summarizes how the requirements align with existing IBS schema structures and highlights where additional structures or application modules are recommended to meet auditability and workflow requirements.
6.1 Domain-to-Table Alignment (Summary)
Domain/Flow	Existing IBS Tables (examples)	Notes / Gaps
Client onboarding	tblClients, tblClientsDocs, tblClients_Events	Supported; use ClientStatus/clientArchived as activation gate.
Exposure capture	tblAssets, tblvehicles (product-specific)	Supported but fragmented; recommend unified Exposure abstraction/view.
Quotation	tblQuotes (+ quote-linked assets/vehicles via QuoteNo/isQuote)	Quote expiry not explicit; recommend QuoteExpiryDate or recorded rule.
Policy admin	tblClientPolicy, tblDebitNotes, tblCreditNotes	Lifecycle state spread across flags/dates; recommend explicit PolicyStateCode/derived state.
Receipting/allocation	tblPayments, tblPaymentsSplit, tblPaymentRecons, tblDNRecons, tblRCRecons	Supported via reconciliation; recommend explicit allocation ledger model + approval records.
Insurer communication	(No first-class dispatch log table present)	Recommend InsurerDispatchLog/CommunicationLog + proof storage.
Endorsements/renewals	tblEndorseLog, tblEndorsedAssets, tblEndorsedVehicles, tblRenewals	Supported; ensure endorsement creates new contract state and premium artefacts.
Claims	tblSIClaims, tblSIClaims_Events	Supported; severity flag not explicit; add/derive SeverityCode + SLA rules.
Day-end accounting	tblPosted, tblPostedDNDetails	Posting supported; day-end cashier session + supervisor approval records recommended.
Reporting	tblrptPolicyUptakes, tblrptMarketingStats + operational tables	Mostly query-driven; ensure state/alloc rules consistent across reports.
6.2 Recommended Additions (Where Needed)
To meet the requirements fully (especially audit and legal evidence), the following additions are recommended:
•	QuoteExpiryDate (or equivalent) and QuoteStatus for explicit expiry and acceptance lifecycle.
•	PolicyStateCode (or a consistent derived PolicyState view) to represent lifecycle deterministically.
•	InsurerDispatchLog/CommunicationLog with proof-of-dispatch references and document linking.
•	SeverityCode on claims (Green/Orange/Red) or deterministic derivation rules based on diary dates and SLAs.
•	CashierSession and SupervisorApproval records to support day-end close, verification, and separation of duties.
•	ReceiptAllocation ledger model (even if implemented as a logical layer over reconciliation tables) for clarity and auditability.
•	Unified Exposure abstraction/view across product-specific exposure tables to standardize workflows and reporting.
 
7. Acceptance Criteria
11.	No quote, policy, receipt/allocation, or claim can exist without a valid client association.
12.	Exposures must be captured and meet quotable criteria before they can be quoted or placed.
13.	Quotes can be created, issued, expired, and accepted/rejected; quotes are never treated as cover.
14.	Policies can only be created from accepted quotes and must follow the lifecycle rules with preserved history.
15.	Receipts can be captured and allocated; corrections are made only by reversals with approvals and audit trail.
16.	Endorsements create new policy states and generate financial artefacts where premium changes occur.
17.	Claims are policy-linked, documented, diary-managed, severity-classified, and tracked to settlement/repudiation.
18.	Insurer dispatches are logged with proof and retrievable per policy/claim.
19.	Day-end accounting controls enforce segregation of duties and supervisor approvals, with optional posting support.
20.	Reports reflect consistent portfolio state and financial allocation logic across the system.

7. Baseline Implementation Scaffold
This repository now includes a baseline modular structure aligned to section 1.2 and 3.x domains.
- Domain modules are available under `modules/` and mirror each functional domain.
- Shared cross-cutting modules are also under `modules/`.
- API and DTO conventions are documented in `docs/api-boundary-and-dto.md`.
- Migration scaffolding is available in `migrations/` with baseline schema initialization.
- A minimal healthcheck and module registry wiring are available in `src/ibms/http_server.py` and `src/ibms/bootstrap.py`.
