# API Business Rules Specification

## 1. Document Information

| Attribute | Description |
|---|---|
| Project | Testing QA Kelompok 4 |
| SUT | Wave Projects Center.ID |
| Document | API Business Rules Specification |
| Contributor | Fiyado Yudha Witama |
| Contributor Code | FY |
| Role | Domain Expert |
| Day | D13 |
| Phase | P12 |
| Version | 1.0 |
| Status | Draft - Pending Review |

## 2. Background

API testing is required to ensure that the application
provides consistent, valid, and reliable data to its
frontend components.

This document defines candidate business rules,
expected API responses, validation requirements,
and traceability for the available API endpoints.

The specification complements the Postman Collection
and Newman Schema Validation prepared by the Test Designer.

## 3. Objectives

- Identify available API endpoints.
- Define expected API response behavior.
- Identify relevant business rules.
- Establish API validation criteria.
- Maintain requirement traceability.
- Support keyword-driven API testing.
- Prevent unauthorized production transactions.

## 4. System Under Test

| Attribute | Value |
|---|---|
| Application | Wave Projects Center.ID |
| Base URL | https://wave-projects-center-id.vercel.app |
| API Style | REST API |
| Data Format | JSON |
| Testing Approach | Gray-box Testing |
| Execution Policy | Read-only |
| Execution Status | NOT RUN |

## 5. Reference Documents

- docs/02-design/graybox-analysis.md
- docs/02-design/requirements-inventory.md
- docs/01-planning/risk-register.csv
- docs/02-design/business-rules-test-data.md
- docs/02-design/integration-business-rules-validation.md
- api-tests/postman/collection.json
- logs/daily/fitrah/d13.md

## 6. API Endpoint Inventory

| API ID | Method | Endpoint | Expected Status | Scope |
|---|---|---|---|---|
| API-001 | GET | /api/v1/portfolios | 200 | Read-only |
| API-002 | GET | /api/v1/settings | 200 | Read-only |
| API-003 | GET | /api/v1/packages | 200 | Read-only |

Consultation submission, checkout transactions,
authentication requests, and other write operations
are excluded from D13 execution.

## 7. General API Business Rules

| Rule ID | Business Rule | Expected Result |
|---|---|---|
| BR-API-001 | Public GET endpoint is accessible | HTTP 200 |
| BR-API-002 | Response uses JSON format | Valid JSON Content-Type |
| BR-API-003 | Response body can be parsed | Valid JSON |
| BR-API-004 | Response follows documented schema | Schema validation passes |
| BR-API-005 | Read-only requests do not intentionally modify data | GET operation only |
| BR-API-006 | Sensitive information must not be exposed publicly | No unauthorized secrets |

BR-API-006 requires a separate authorized security
review and is not considered verified in this document.

## 8. Portfolio API Business Rules

Endpoint: GET /api/v1/portfolios

| Rule ID | Business Rule | Status |
|---|---|---|
| BR-PORT-001 | Endpoint returns HTTP 200 | NOT RUN |
| BR-PORT-002 | Response Content-Type indicates JSON | NOT RUN |
| BR-PORT-003 | Response contains valid JSON | NOT RUN |
| BR-PORT-004 | Portfolio data follows approved business schema | PENDING SCHEMA |

The detailed portfolio response structure has not
been confirmed. Mandatory fields must not be invented
before the API contract is available.

## 9. Settings API Business Rules

Endpoint: GET /api/v1/settings

| Rule ID | Business Rule | Status |
|---|---|---|
| BR-SET-001 | Endpoint returns HTTP 200 | NOT RUN |
| BR-SET-002 | Response Content-Type indicates JSON | NOT RUN |
| BR-SET-003 | Response contains valid JSON | NOT RUN |
| BR-SET-004 | Settings follow the approved public schema | PENDING SCHEMA |

The detailed settings schema requires confirmation
from the system owner or API documentation.

## 10. Packages API Business Rules

Endpoint: GET /api/v1/packages

| Rule ID | Business Rule | Expected Result |
|---|---|---|
| BR-PKG-001 | Package response is successful | HTTP 200 |
| BR-PKG-002 | Response contains valid JSON | JSON parsing succeeds |
| BR-PKG-003 | Package response follows documented schema | Schema validation passes |
| BR-PKG-004 | Package data is available | Data collection is not empty |
| BR-PKG-005 | Package identifiers are unique | No duplicate IDs |
| BR-PKG-006 | Package names contain meaningful values | Non-empty names |
| BR-PKG-007 | Package prices are valid | Numeric and non-negative |
| BR-PKG-008 | Package active status is valid | Matches approved schema |
| BR-PKG-009 | Package price matches approved business data | Matches current approved baseline |
| BR-PKG-010 | Package information is consistent with the UI | API and UI data match |

BR-PKG-005 through BR-PKG-010 are candidate business
rules requiring review and owner confirmation.

## 11. Historical Package Baseline

The following values were documented during the
previous D04 gray-box analysis.

| Package ID | Package Name | Historical Price (IDR) |
|---|---|---:|
| 3 | Starter | 750000 |
| 2 | Professional | 2500000 |
| 4 | E-Commerce | 3500000 |
| 1 | Custom Enterprise | 25000000 |

These values are historical observations, not guaranteed
current production prices.

The baseline must be reconfirmed before using exact
prices as automated assertions.

## 12. Package Response Field Inventory

| Field | Validation Focus |
|---|---|
| success | Response success indicator |
| data | Package data collection |
| id | Package identifier |
| name | Package name |
| price | Package price |
| is_active | Package availability status |
| code | Package code |
| created_at | Creation timestamp |
| updated_at | Update timestamp |
| tag | Package label |
| desc | Package description |
| popular | Popular package indicator |
| estimated_days | Estimated completion duration |
| features | Package feature information |

Field types, required properties, and nullable values
must follow the actual approved JSON Schema.

## 13. Requirement Traceability

| API ID | Requirement ID | Related Function |
|---|---|---|
| API-001 | FR-002 | Portfolio information |
| API-002 | TBD | Public application settings |
| API-003 | FR-004 | Service package information |

The settings requirement mapping requires confirmation.

## 14. Acceptance Criteria

### AC-API-001 - Portfolio API

Given the public portfolio endpoint is available
When an authorized GET request is performed
Then the response returns HTTP 200
And the response contains valid JSON.

### AC-API-002 - Settings API

Given the public settings endpoint is available
When an authorized GET request is performed
Then the response returns HTTP 200
And the response contains valid JSON.

### AC-API-003 - Packages API

Given the public packages endpoint is available
When an authorized GET request is performed
Then the response returns HTTP 200
And the response follows the documented JSON Schema
And the package data collection is not empty.

### AC-API-004 - Package Price Consistency

Given an approved current package price baseline exists
When package information is retrieved
Then the package price matches the approved baseline.

## 15. Risk and Safety Constraints

- Use authorized read-only requests only.
- Do not execute POST consultation requests.
- Do not execute checkout transactions.
- Do not initiate payment requests.
- Do not modify production data.
- Do not expose tokens, credentials, or internal prompts.
- Follow the repository request throttling policy.
- Obtain approval before live API execution.

## 16. Findings and Limitations

| Finding ID | Description | Status |
|---|---|---|
| D13-F01 | Portfolio response schema not confirmed | OPEN |
| D13-F02 | Settings response schema not confirmed | OPEN |
| D13-F03 | Historical package prices require reconfirmation | OPEN |
| D13-F04 | Settings requirement mapping incomplete | OPEN |
| D13-F05 | Candidate business rules require approval | OPEN |
| D13-F06 | Live API execution not performed by FY | NOT RUN |

## 17. Conclusion

This specification establishes a business-oriented
foundation for API keyword test case design.

Three read-only API endpoints have been identified.
The package endpoint has documented response fields,
while portfolio and settings require further schema
confirmation.

No live API execution was performed as part of this
document preparation.

## 18. Approval

| Role | Name | Status |
|---|---|---|
| Domain Expert | Fiyado Yudha Witama | Prepared |
| QA Lead | Doni Nasution | Pending Review |
| Test Designer | Fitrah | Pending Review |
| System Owner | TBD | Pending Confirmation |

## 19. Revision History

| Version | Description | Author |
|---|---|---|
| 1.0 | Initial API business rules specification | FY |