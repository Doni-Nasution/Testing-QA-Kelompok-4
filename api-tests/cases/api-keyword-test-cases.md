# API Keyword Test Cases

## 1. Document Information

| Attribute | Description |
|---|---|
| Project | Testing QA Kelompok 4 |
| System Under Test | Wave Projects Center.ID |
| Contributor | Fiyado Yudha Witama |
| Contributor Code | FY |
| Role | Domain Expert |
| Day | D13 |
| Phase | P12 |
| Version | 1.0 |
| Testing Method | Keyword-Driven Testing |
| Document Status | Draft - Pending Review |
| Execution Status | NOT RUN |

## 2. Introduction

This document defines keyword-driven API test cases
for Wave Projects Center.ID.

The test cases are designed based on documented
API endpoints, functional requirements, candidate
business rules, and existing gray-box analysis.

This document complements the Postman Collection
and Newman Schema Validation prepared by the
Test Designer.

## 3. Objectives

- Validate expected HTTP response status.
- Validate JSON response format.
- Validate documented API response schema.
- Validate package data availability.
- Identify package business rule violations.
- Maintain requirement and test case traceability.
- Support future API test automation.
- Prevent unauthorized production operations.

## 4. Reference Documents

- docs/02-design/api-business-rules.md
- docs/02-design/graybox-analysis.md
- docs/02-design/requirements-inventory.md
- docs/01-planning/risk-register.csv
- docs/02-design/integration-business-rules-validation.md
- api-tests/postman/collection.json
- logs/daily/fitrah/d13.md

## 5. API Testing Environment

| Attribute | Value |
|---|---|
| Base URL | https://wave-projects-center-id.vercel.app |
| API Protocol | HTTPS |
| API Style | REST API |
| Response Format | JSON |
| Request Method | GET |
| Automation Tool | Robot Framework / Postman |
| Execution Policy | Authorized read-only |
| Execution Status | NOT RUN |

## 6. API Endpoint Inventory

| API ID | Method | Endpoint | Expected Status |
|---|---|---|---|
| API-001 | GET | /api/v1/portfolios | 200 |
| API-002 | GET | /api/v1/settings | 200 |
| API-003 | GET | /api/v1/packages | 200 |

## 7. Proposed API Keyword Inventory

The following keywords are conceptual test design
keywords. Their implementation and naming must
be aligned with the existing automation resources.

| Keyword ID | Keyword Name | Parameters |
|---|---|---|
| AK-001 | Send Read Only GET Request | endpoint |
| AK-002 | Verify HTTP Status | response, expected_status |
| AK-003 | Verify JSON Content Type | response |
| AK-004 | Parse JSON Response | response |
| AK-005 | Verify JSON Schema | json, schema |
| AK-006 | Verify Collection Is Not Empty | collection |
| AK-007 | Verify Package IDs Are Unique | collection |
| AK-008 | Verify Package Names Are Valid | collection |
| AK-009 | Verify Package Prices Are Valid | collection |
| AK-010 | Verify Package Active Status | collection, schema |
| AK-011 | Verify Package Price Baseline | collection, baseline |

All keywords are proposed and have not been
implemented or executed by FY during D13.

## 8. Detailed API Keyword Test Cases

### KTC-API-001 - Verify Portfolio HTTP Status

| Attribute | Description |
|---|---|
| API ID | API-001 |
| Requirement | FR-002 |
| Business Rule | BR-PORT-001 |
| Test Type | Positive |
| Priority | High |
| Readiness | Design Ready |
| Execution Status | NOT RUN |

Preconditions:

- API execution has been authorized.
- The portfolio endpoint is available.

| Step | Keyword | Test Data | Expected Result |
|---|---|---|---|
| 1 | Send Read Only GET Request | /api/v1/portfolios | Response received |
| 2 | Verify HTTP Status | 200 | Status equals 200 |

Expected Result:

The portfolio endpoint returns HTTP 200.

---

### KTC-API-002 - Verify Portfolio JSON Response

| Attribute | Description |
|---|---|
| API ID | API-001 |
| Requirement | FR-002 |
| Business Rule | BR-PORT-002, BR-PORT-003 |
| Test Type | Positive |
| Priority | High |
| Readiness | Design Ready |
| Execution Status | NOT RUN |

| Step | Keyword | Test Data | Expected Result |
|---|---|---|---|
| 1 | Send Read Only GET Request | /api/v1/portfolios | Response received |
| 2 | Verify HTTP Status | 200 | Status equals 200 |
| 3 | Verify JSON Content Type | application/json | JSON media type detected |
| 4 | Parse JSON Response | Response body | JSON parsing succeeds |

Expected Result:

The response contains valid JSON.

Detailed portfolio schema validation remains
pending until the API contract is confirmed.

---

### KTC-API-003 - Verify Settings HTTP Status

| Attribute | Description |
|---|---|
| API ID | API-002 |
| Requirement | TBD |
| Business Rule | BR-SET-001 |
| Test Type | Positive |
| Priority | Medium |
| Readiness | Design Ready |
| Execution Status | NOT RUN |

| Step | Keyword | Test Data | Expected Result |
|---|---|---|---|
| 1 | Send Read Only GET Request | /api/v1/settings | Response received |
| 2 | Verify HTTP Status | 200 | Status equals 200 |

Expected Result:

The settings endpoint returns HTTP 200.

---

### KTC-API-004 - Verify Settings JSON Response

| Attribute | Description |
|---|---|
| API ID | API-002 |
| Requirement | TBD |
| Business Rule | BR-SET-002, BR-SET-003 |
| Test Type | Positive |
| Priority | Medium |
| Readiness | Design Ready |
| Execution Status | NOT RUN |

| Step | Keyword | Test Data | Expected Result |
|---|---|---|---|
| 1 | Send Read Only GET Request | /api/v1/settings | Response received |
| 2 | Verify HTTP Status | 200 | Status equals 200 |
| 3 | Verify JSON Content Type | application/json | JSON media type detected |
| 4 | Parse JSON Response | Response body | JSON parsing succeeds |

Expected Result:

The settings response contains valid JSON.

The detailed settings schema remains unconfirmed.

---

### KTC-API-005 - Verify Packages HTTP Status

| Attribute | Description |
|---|---|
| API ID | API-003 |
| Requirement | FR-004 |
| Business Rule | BR-PKG-001 |
| Test Type | Positive |
| Priority | High |
| Readiness | Design Ready |
| Execution Status | NOT RUN |

| Step | Keyword | Test Data | Expected Result |
|---|---|---|---|
| 1 | Send Read Only GET Request | /api/v1/packages | Response received |
| 2 | Verify HTTP Status | 200 | Status equals 200 |

Expected Result:

The packages endpoint returns HTTP 200.

---

### KTC-API-006 - Verify Packages JSON Schema

| Attribute | Description |
|---|---|
| API ID | API-003 |
| Requirement | FR-004 |
| Business Rule | BR-PKG-002, BR-PKG-003 |
| Test Type | Positive |
| Priority | High |
| Readiness | Pending Schema Review |
| Execution Status | NOT RUN |

| Step | Keyword | Test Data | Expected Result |
|---|---|---|---|
| 1 | Send Read Only GET Request | /api/v1/packages | Response received |
| 2 | Verify HTTP Status | 200 | Status equals 200 |
| 3 | Verify JSON Content Type | application/json | JSON media type detected |
| 4 | Parse JSON Response | Response body | Valid JSON |
| 5 | Verify JSON Schema | Existing package schema | Schema validation passes |

Expected Result:

The response follows the reviewed package JSON schema.

The schema must be taken from the existing Postman
Collection and reviewed before implementation.

---

### KTC-API-007 - Verify Packages Data Availability

| Attribute | Description |
|---|---|
| API ID | API-003 |
| Requirement | FR-004 |
| Business Rule | BR-PKG-004 |
| Test Type | Positive |
| Priority | High |
| Readiness | Design Ready |
| Execution Status | NOT RUN |

| Step | Keyword | Test Data | Expected Result |
|---|---|---|---|
| 1 | Send Read Only GET Request | /api/v1/packages | Response received |
| 2 | Verify HTTP Status | 200 | Status equals 200 |
| 3 | Parse JSON Response | Response body | Valid JSON |
| 4 | Verify Collection Is Not Empty | data | At least one package |

Expected Result:

The package data collection is not empty.

---

### KTC-API-008 - Verify Unique Package IDs

| Attribute | Description |
|---|---|
| API ID | API-003 |
| Requirement | FR-004 |
| Business Rule | BR-PKG-005 |
| Test Type | Data Integrity |
| Priority | High |
| Readiness | Pending Rule Approval |
| Execution Status | NOT RUN |

| Step | Keyword | Test Data | Expected Result |
|---|---|---|---|
| 1 | Send Read Only GET Request | /api/v1/packages | Response received |
| 2 | Verify HTTP Status | 200 | Status equals 200 |
| 3 | Parse JSON Response | Response body | Valid JSON |
| 4 | Verify Collection Is Not Empty | data | Packages available |
| 5 | Verify Package IDs Are Unique | data[].id | No duplicate IDs |

Expected Result:

Every package has a unique identifier.

---

### KTC-API-009 - Verify Package Name

| Attribute | Description |
|---|---|
| API ID | API-003 |
| Requirement | FR-004 |
| Business Rule | BR-PKG-006 |
| Test Type | Data Integrity |
| Priority | Medium |
| Readiness | Pending Rule Approval |
| Execution Status | NOT RUN |

| Step | Keyword | Test Data | Expected Result |
|---|---|---|---|
| 1 | Send Read Only GET Request | /api/v1/packages | Response received |
| 2 | Verify HTTP Status | 200 | Status equals 200 |
| 3 | Parse JSON Response | Response body | Valid JSON |
| 4 | Verify Collection Is Not Empty | data | Packages available |
| 5 | Verify Package Names Are Valid | data[].name | Non-empty strings |

Expected Result:

Package names contain non-empty values after trimming.

---

### KTC-API-010 - Verify Package Price

| Attribute | Description |
|---|---|
| API ID | API-003 |
| Requirement | FR-004 |
| Business Rule | BR-PKG-007 |
| Test Type | Business Rule |
| Priority | High |
| Readiness | Pending Rule Approval |
| Execution Status | NOT RUN |

| Step | Keyword | Test Data | Expected Result |
|---|---|---|---|
| 1 | Send Read Only GET Request | /api/v1/packages | Response received |
| 2 | Verify HTTP Status | 200 | Status equals 200 |
| 3 | Parse JSON Response | Response body | Valid JSON |
| 4 | Verify Collection Is Not Empty | data | Packages available |
| 5 | Verify Package Prices Are Valid | data[].price | Numeric and non-negative |

Expected Result:

Package prices are numeric and non-negative
according to the proposed business rule.

---

### KTC-API-011 - Verify Package Active Status

| Attribute | Description |
|---|---|
| API ID | API-003 |
| Requirement | FR-004 |
| Business Rule | BR-PKG-008 |
| Test Type | Business Rule |
| Priority | High |
| Readiness | Pending Rule Approval |
| Execution Status | NOT RUN |

| Step | Keyword | Test Data | Expected Result |
|---|---|---|---|
| 1 | Send Read Only GET Request | /api/v1/packages | Response received |
| 2 | Verify HTTP Status | 200 | Status equals 200 |
| 3 | Parse JSON Response | Response body | Valid JSON |
| 4 | Verify Collection Is Not Empty | data | Packages available |
| 5 | Verify Package Active Status | data[].is_active | Matches approved schema |

Expected Result:

The active status field follows the approved
API schema and business rule.

Whether inactive packages may appear in the
public response requires owner confirmation.

---

### KTC-API-012 - Verify Package Price Consistency

| Attribute | Description |
|---|---|
| API ID | API-003 |
| Requirement | FR-004 |
| Business Rule | BR-PKG-009 |
| Test Type | Business Rule |
| Priority | High |
| Readiness | Blocked - Baseline Confirmation |
| Execution Status | NOT RUN |

Preconditions:

- Current package prices have been approved.
- The baseline includes package identifiers.
- Read-only API execution has been authorized.

| Step | Keyword | Test Data | Expected Result |
|---|---|---|---|
| 1 | Send Read Only GET Request | /api/v1/packages | Response received |
| 2 | Verify HTTP Status | 200 | Status equals 200 |
| 3 | Parse JSON Response | Response body | Valid JSON |
| 4 | Verify Collection Is Not Empty | data | Packages available |
| 5 | Verify Package Price Baseline | Approved baseline | Prices match |

Historical reference:

| Package ID | Package Name | Historical Price (IDR) |
|---|---|---:|
| 3 | Starter | 750000 |
| 2 | Professional | 2500000 |
| 4 | E-Commerce | 3500000 |
| 1 | Custom Enterprise | 25000000 |

Expected Result:

Package prices match the approved current baseline.

Historical values must not be used as fixed
assertions without reconfirmation.

## 9. Requirement Traceability Matrix

| Test Case ID | API ID | Requirement | Business Rule | Execution |
|---|---|---|---|---|
| KTC-API-001 | API-001 | FR-002 | BR-PORT-001 | NOT RUN |
| KTC-API-002 | API-001 | FR-002 | BR-PORT-002/003 | NOT RUN |
| KTC-API-003 | API-002 | TBD | BR-SET-001 | NOT RUN |
| KTC-API-004 | API-002 | TBD | BR-SET-002/003 | NOT RUN |
| KTC-API-005 | API-003 | FR-004 | BR-PKG-001 | NOT RUN |
| KTC-API-006 | API-003 | FR-004 | BR-PKG-002/003 | NOT RUN |
| KTC-API-007 | API-003 | FR-004 | BR-PKG-004 | NOT RUN |
| KTC-API-008 | API-003 | FR-004 | BR-PKG-005 | NOT RUN |
| KTC-API-009 | API-003 | FR-004 | BR-PKG-006 | NOT RUN |
| KTC-API-010 | API-003 | FR-004 | BR-PKG-007 | NOT RUN |
| KTC-API-011 | API-003 | FR-004 | BR-PKG-008 | NOT RUN |
| KTC-API-012 | API-003 | FR-004 | BR-PKG-009 | NOT RUN |

## 10. Test Coverage Summary

### Coverage by Endpoint

| Endpoint | Test Cases |
|---|---:|
| Portfolios | 2 |
| Settings | 2 |
| Packages | 8 |
| Total | 12 |

### Coverage by Test Type

| Test Type | Total |
|---|---:|
| Positive | 7 |
| Data Integrity | 2 |
| Business Rule | 3 |
| Total | 12 |

### Test Design Readiness

| Status | Total |
|---|---:|
| Design Ready | 6 |
| Pending Schema Review | 1 |
| Pending Rule Approval | 4 |
| Blocked - Baseline Confirmation | 1 |
| Total | 12 |

### Execution Summary

| Metric | Total |
|---|---:|
| Designed | 12 |
| Executed by FY | 0 |
| Passed | 0 |
| Failed | 0 |
| Not Run | 12 |

Pass rate: N/A (no tests executed).

## 11. Review Findings

| Finding ID | Description | Status |
|---|---|---|
| D13-KF01 | Portfolio schema not confirmed | OPEN |
| D13-KF02 | Settings schema not confirmed | OPEN |
| D13-KF03 | Settings requirement mapping missing | OPEN |
| D13-KF04 | Proposed keywords require implementation mapping | OPEN |
| D13-KF05 | Historical package prices require reconfirmation | OPEN |
| D13-KF06 | Candidate business rules require approval | OPEN |
| D13-KF07 | API and UI consistency test not yet designed | OPEN |
| D13-KF08 | Live API execution not performed by FY | NOT RUN |

## 12. Safety and Execution Constraints

- Only authorized GET requests are permitted.
- No POST, PUT, PATCH, or DELETE requests.
- No live consultation messages.
- No checkout or payment transactions.
- No unauthorized authentication requests.
- Follow repository request throttling requirements.
- Do not include credentials or tokens in evidence.
- Obtain approval before live API execution.

## 13. Conclusion

Twelve API keyword test cases have been designed
for three documented read-only endpoints.

The test design covers HTTP status, JSON response,
schema validation, data integrity, and candidate
package business rules.

The proposed keywords require alignment with the
existing automation implementation.

All test cases remain NOT RUN. This document
represents test design, not live API test results.

## 14. Approval

| Role | Name | Status |
|---|---|---|
| Domain Expert | Fiyado Yudha Witama | Prepared |
| QA Lead | Doni Nasution | Pending Review |
| Test Designer | Fitrah | Pending Review |
| Automation Engineer | Ghatfani | Pending Review |
| System Owner | TBD | Pending Confirmation |

## 15. Revision History

| Version | Description | Author |
|---|---|---|
| 1.0 | Initial API keyword test case design | FY |