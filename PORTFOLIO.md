# Software Portfolio

**Owner:** kuyarigs  
**Portfolio status:** Public portfolio — review-ready  
**Last reviewed:** 2026-12-31

This index records software projects that exist in this GitHub account. Planned work is explicitly separated from implemented repositories.

## Current projects

### 1. TALAS — Transparent AI Language Assessment System

- **Repository:** [kuyarigs/talas-ai-evaluation-framework](https://github.com/kuyarigs/talas-ai-evaluation-framework)
- **Discipline:** Developer tools, AI evaluation
- **Current version:** 0.1.0
- **Scope:** Python command-line harness for deterministic, rubric-based response scoring, configurable scenarios, JSON reports, input validation, and unit-test fixtures.
- **Validation:** Latest GitHub Actions test workflow passed on Python 3.10, 3.11, 3.12, and 3.13.
- **Status:** Initial implementation and CI validation complete; further design review and feature development remain.
- **Limitation:** Bundled scenarios are illustrative. They are not an official Aribase rubric and must not be represented as such.

### 2. API Sentinel

- **Repository:** [kuyarigs/api-sentinel](https://github.com/kuyarigs/api-sentinel)
- **Discipline:** Backend engineering, API security, reliability
- **Current version:** 1.3.0
- **Scope:** FastAPI service demonstrating API-key authentication, request validation, bounded request bodies, per-client request limiting, independent failed-authentication throttling, and bounded security-event history.
- **Documentation:** README, security assessment/threat model, deployment and operations guide, and environment configuration example.
- **Validation:** Latest GitHub Actions test workflow completed successfully on the current default-branch commit.
- **Status:** Initial implementation and documented security controls complete; further design review and feature development remain.
- **Limitations:** Process-local state; no distributed rate limiting, durable audit store, managed identity, or production certification. See the repository's SECURITY.md and DEPLOYMENT.md.

### 3. PulsePipe — Reproducible Data Engineering Pipeline

- **Repository:** [kuyarigs/pulsepipe-data-pipeline](https://github.com/kuyarigs/pulsepipe-data-pipeline)
- **Discipline:** Data engineering, batch processing, analytics
- **Current version:** 0.1.0
- **Scope:** CSV, JSON, and JSONL ingestion; data-contract validation; normalization; deterministic deduplication; invalid-record quarantine; DuckDB batch loading; and data-quality reporting.
- **Documentation:** README, architecture guide, data-contract specification, release guide, and changelog.
- **Validation:** Latest GitHub Actions CI workflow passed on Python 3.10, 3.11, 3.12, and 3.13, including package build and installation checks. The latest dependency and static-analysis security workflow also passed.
- **Status:** Initial implementation, release documentation, CI, and security workflow validation complete; further engineering review and feature development remain.
- **Limitations:** Local batch processing and local DuckDB storage; no distributed orchestration or concurrent multi-worker design.

## Development roadmap

The following is proposed work, not completed software:

1. **Full-stack application:** a practical business operations application with a documented backend, usable interface, and automated tests.

A project moves into the inventory only after its source code exists, core functionality is implemented, and its tests and documentation have been checked.

## Quality and ownership standards

For each project, the portfolio aims to include:

- A clear problem statement, scope, and architecture.
- Reproducible setup and run instructions.
- Automated tests and recorded test results.
- Dependency and security considerations.
- Examples or sample data that do not expose private information.
- Accurate disclosure of limitations and third-party components.

Only submit code for which the owner has the necessary rights. Review any external evaluation or licensing agreement before accepting terms that affect ownership, exclusivity, redistribution, or payment.
