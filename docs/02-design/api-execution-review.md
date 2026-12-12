# API Execution Review and Business Rules Validation

## 1. Document Information

| Attribute | Description |
|---|---|
| Project | Testing QA Kelompok 4 |
| SUT | Wave Projects Center.ID |
| Document | API Execution Review |
| Author | Fiyado Yudha Witama |
| Contributor Code | FY |
| Role | Domain Expert |
| Day | D14 |
| Phase | P12 |
| Version | 1.0 |
| Status | Pending Review |

## 2. Background

The D13 API business rules specification
and keyword test case design established
a foundation for API testing.

During D14, the Test Designer executed
the Postman Collection using Newman.

The Test Automation Expert implemented
and executed data-driven API tests using
Robot Framework.

The Domain Expert reviews these existing
execution results to identify business rule
coverage, requirement traceability, and
remaining validation gaps.

## 3. Objectives

- Review Newman API execution results.
- Review Robot Framework execution results.
- Compare cross-tool API coverage.
- Review package JSON Schema constraints.
- Map execution evidence to D13 test cases.
- Identify unverified business rules.
- Provide improvement recommendations.

## 4. Reference Documents

| No. | Reference |
|---|---|
| 1 | docs/02-design/api-business-rules.md |
| 2 | api-tests/cases/api-keyword-test-cases.md |
| 3 | api-tests/postman/collection.json |
| 4 | evidence/fitrah/d14/newman-run.txt |
| 5 | evidence/ghatfani/d14/api-dd-run.txt |
| 6 | evidence/ghatfani/d14/api-json-dd-run.txt |
| 7 | test-data/api_json_endpoints.csv |
| 8 | test-data/api_routes.csv |
| 9 | automation/resources/domain/route_contract.resource |
| 10 | api-tests/robot/api_json_dd.robot |
| 11 | logs/daily/fitrah/d14.md |
| 12 | logs/daily/ghatfani/d14.md |

## 5. System Under Test

| Attribute | Description |
|---|---|
| Application | Wave Projects Center.ID |
| Platform | Web Application |
| Base URL | https://wave-projects-center-id.vercel.app |
| Environment | Existing remote SUT |
| Review Type | Evidence-based API review |
| Execution by FY | None |

## 6. Newman Execution Review

### 6.1 Execution Summary

| Metric | Result |
|---|---:|
| Iterations | 1 |
| Requests | 3 |
| Test Scripts | 3 |
| Assertions | 10 |
| Assertions Passed | 10 |
| Assertions Failed | 0 |
| Assertion Pass Rate | 100% |
| Total Duration | 11 seconds |
| Average Response Time | 3.6 seconds |
| Total Data Received | 9.93 kB |

Reported execution status: PASS.

### 6.2 Endpoint Execution Results

| API ID | Endpoint | HTTP Status | Assertions | Result |
|---|---|---:|---:|---|
| API-001 | /api/v1/portfolios | 200 | 3/3 | PASS |
| API-002 | /api/v1/settings | 200 | 3/3 | PASS |
| API-003 | /api/v1/packages | 200 | 4/4 | PASS |

### 6.3 Assertion Inventory

| Assertion ID | API ID | Assertion | Result |
|---|---|---|---|
| NM-001 | API-001 | HTTP status is 200 | PASS |
| NM-002 | API-001 | Content-Type is JSON | PASS |
| NM-003 | API-001 | Response is valid JSON | PASS |
| NM-004 | API-002 | HTTP status is 200 | PASS |
| NM-005 | API-002 | Content-Type is JSON | PASS |
| NM-006 | API-002 | Response is valid JSON | PASS |
| NM-007 | API-003 | HTTP status is 200 | PASS |
| NM-008 | API-003 | Content-Type is JSON | PASS |
| NM-009 | API-003 | Response matches JSON Schema | PASS |
| NM-010 | API-003 | Package data is not empty | PASS |

Assertion IDs in this document are local
review identifiers assigned by FY.

### 6.4 Response Time Review

| API ID | Response Time |
|---|---:|
| API-001 | 8.800 seconds |
| API-002 | 1.010 seconds |
| API-003 | 1.122 seconds |

The portfolios endpoint recorded the longest
response time during the Newman execution.

This observation does not establish a
performance defect because the approved
response time threshold is not confirmed.

Only one iteration was recorded.

Additional authorized measurements would
be required for a reliable performance
assessment.

## 7. Robot Framework Execution Review

### 7.1 Execution Summary

| Suite | Total | Passed | Failed |
|---|---:|---:|---:|
| API Route Data-Driven | 5 | 5 | 0 |
| API JSON Data-Driven | 3 | 3 | 0 |
| Total | 8 | 8 | 0 |

Reported test case pass rate: 100%.

### 7.2 JSON API Execution Results

| Test ID | Endpoint | Expected Status | Result |
|---|---|---:|---|
| API-JSON-01 | /api/v1/portfolios | 200 | PASS |
| API-JSON-02 | /api/v1/settings | 200 | PASS |
| API-JSON-03 | /api/v1/packages | 200 | PASS |

The JSON suite reports three passed tests.

The settings test result is supported by
the aggregate result, dataset, and daily
log; its individual output line is not
visible in the supplied terminal excerpt.

### 7.3 API Route Execution Results

| Test ID | Method | Route | Expected Status | Result |
|---|---|---|---:|---|
| API-DD-01 | GET | / | 200 | PASS |
| API-DD-02 | GET | /chat | 200 | PASS |
| API-DD-03 | GET | /checkout | 200 | PASS |
| API-DD-04 | HEAD | / | 200 | PASS |
| API-DD-05 | GET | Unknown route | 404 | PASS |

The unknown route is:

/halaman-tidak-ada-qa-kelompok4

Route tests use a configured response time
limit of 10 seconds.

The exact measured response times are not
available in the reviewed terminal excerpt.

The checkout route test must be reviewed
against the project testing restrictions.

No checkout submission or payment execution
is demonstrated by these results.

### 7.4 Domain Keyword Review

Resource:

automation/resources/domain/route_contract.resource

| Keyword | Responsibility |
|---|---|
| Verify Route Contract | Request, status, optional content type, response time |
| Verify JSON Endpoint Contract | GET request, status, JSON content type, optional required key |

Both keywords use a composite design
for data-driven execution.

The required_key parameter is empty
for all three JSON endpoint records.

Consequently, the optional required
JSON key assertion is not activated.

## 8. Cross-Tool Coverage Comparison

| Validation | Newman | Robot Framework |
|---|---|---|
| HTTP status | Covered | Covered |
| JSON Content-Type | Covered | Covered |
| Explicit JSON parsing | Covered | Not demonstrated |
| Package JSON Schema | Covered | Not covered |
| Non-empty package data | Covered | Not covered |
| Required top-level keys | Packages only | Disabled |
| Route availability | Not covered | Covered |
| Unknown route handling | Not covered | Covered |
| Response time measurement | Recorded | Route assertion |
| Unique package IDs | Not covered | Not covered |
| Current price baseline | Not covered | Not covered |
| API and UI consistency | Not covered | Not covered |

The tools provide complementary coverage.

Passing results do not establish complete
business rule validation.

## 9. Packages JSON Schema Review

### 9.1 Root Structure

| Field | Type | Required |
|---|---|---|
| success | Boolean | Yes |
| data | Array | Yes |

The schema requires both root fields.

However, the success field is not
explicitly restricted to true.

### 9.2 Package Item Structure

| Field | Type | Required |
|---|---|---|
| id | Integer | No |
| name | String | No |
| price | Integer | No |
| is_active | Integer | No |
| code | Array | No |
| created_at | String | No |
| updated_at | String | No |
| tag | String | No |
| desc | String | No |
| popular | Integer | No |
| estimated_days | Integer | No |
| features | Array | No |

The item schema defines property types
but does not include a required list.

Additional properties are permitted.

The separate Newman assertion verifies
that the data array is not empty.

### 9.3 Schema Validation Gaps

| Constraint | Current Coverage |
|---|---|
| Root success and data required | Covered |
| Non-empty data array | Covered by separate assertion |
| Required package ID | Not enforced |
| Required package name | Not enforced |
| Required package price | Not enforced |
| Unique package IDs | Not enforced |
| Non-empty package name | Not enforced |
| Non-negative price | Not enforced |
| Allowed is_active values | Not enforced |
| Current approved price | Not enforced |
| API and UI consistency | Not enforced |

Candidate constraints require confirmation
before implementation.

## 10. D13 Business Rules Traceability

| Test Case | Requirement | Newman | Robot | Review Status |
|---|---|---|---|---|
| KTC-API-001 | FR-002 | Covered | Covered | EVIDENCE_SUPPORTED |
| KTC-API-002 | FR-002 | Covered | Partial | EVIDENCE_SUPPORTED |
| KTC-API-003 | TBD | Covered | Covered | EVIDENCE_SUPPORTED |
| KTC-API-004 | TBD | Covered | Partial | EVIDENCE_SUPPORTED |
| KTC-API-005 | FR-004 | Covered | Covered | EVIDENCE_SUPPORTED |
| KTC-API-006 | FR-004 | Covered | Partial | EVIDENCE_SUPPORTED |
| KTC-API-007 | FR-004 | Covered | Not covered | EVIDENCE_SUPPORTED |
| KTC-API-008 | FR-004 | Not covered | Not covered | NOT_COVERED |
| KTC-API-009 | FR-004 | Partial | Not covered | PARTIAL_COVERAGE |
| KTC-API-010 | FR-004 | Partial | Not covered | PARTIAL_COVERAGE |
| KTC-API-011 | FR-004 | Partial | Not covered | PARTIAL_COVERAGE |
| KTC-API-012 | FR-004 | Not covered | Not covered | BLOCKED_BASELINE |

EVIDENCE_SUPPORTED means existing team
execution evidence supports the intended
technical checks.

It does not mean that FY executed the
original D13 keyword test case.

PARTIAL_COVERAGE means some relevant
constraints are checked but the complete
business rule is not demonstrated.

### 10.1 Coverage Summary

| Review Status | Total |
|---|---:|
| Evidence Supported | 7 |
| Partial Coverage | 3 |
| Not Covered | 1 |
| Blocked Baseline | 1 |
| Total | 12 |

Evidence-supported coverage: 7/12 = 58.33%.

Partial coverage: 3/12 = 25%.

Not covered or blocked: 2/12 = 16.67%.

These percentages describe mapped evidence
coverage, not a test execution pass rate.

## 11. Business Rules Findings

| Finding ID | Finding | Proposed Priority | Status |
|---|---|---|---|
| D14-F01 | Robot required_key checks disabled | Medium | OPEN |
| D14-F02 | Package item required fields missing | High | OPEN |
| D14-F03 | Unique package IDs not verified | Medium | OPEN |
| D14-F04 | Empty names and negative prices not explicitly rejected | High | OPEN |
| D14-F05 | Allowed is_active values not restricted | Medium | OPEN |
| D14-F06 | Current package price baseline not confirmed | High | OPEN |
| D14-F07 | Portfolios response time observed at 8.8 seconds | Medium | OBSERVATION |
| D14-F08 | Portfolio and settings schemas not confirmed | Medium | OPEN |
| D14-F09 | Checkout route testing policy requires clarification | High | OPEN |

Findings represent coverage gaps, policy
questions, and performance observations.

They are not confirmed SUT defects.

## 12. Improvement Recommendations

### 12.1 Newman Improvements

- Confirm mandatory package item fields.
- Define approved package ID constraints.
- Verify unique package IDs.
- Verify non-empty package names.
- Verify non-negative package prices.
- Confirm allowed is_active values.
- Validate approved package price baseline.

### 12.2 Robot Framework Improvements

- Populate required_key after schema review.
- Add explicit JSON parsing verification.
- Add package collection validation.
- Consider reusable schema validation.
- Align keyword coverage with Newman.

### 12.3 Business Domain Improvements

- Confirm portfolio response schema.
- Confirm settings response schema.
- Confirm settings requirement mapping.
- Obtain an approved current price baseline.
- Review API and UI consistency.
- Confirm performance acceptance criteria.
- Clarify permitted checkout route checks.

All proposed improvements require review
before implementation or live execution.

## 13. Safety and Execution Constraints

- No live API requests executed by FY.
- No production data modified by FY.
- No consultation messages submitted.
- No checkout or payment transactions.
- No authentication attempts.
- No load or stress testing performed.
- Existing evidence is reviewed offline.
- Sensitive response data must be excluded.
- Future live execution requires authorization.

## 14. Review Summary

| Metric | Result |
|---|---|
| Newman Requests | 3 |
| Newman Assertions Passed | 10/10 |
| Robot JSON Tests Passed | 3/3 |
| Robot Route Tests Passed | 5/5 |
| D13 Test Cases Reviewed | 12 |
| Evidence Supported | 7 |
| Partial Coverage | 3 |
| Not Covered | 1 |
| Blocked Baseline | 1 |
| Findings | 9 |
| New Tests Executed by FY | 0 |

Newman assertions and Robot Framework
test cases use different measurement units
and must not be combined into a single
execution pass rate.

## 15. Conclusion

The reviewed Newman and Robot Framework
execution results demonstrate successful
technical checks within their tested scope.

Newman provides additional JSON Schema
and non-empty package data validation.

Robot Framework provides reusable
data-driven endpoint and route validation.

Several business rules remain partially
covered or unverified, particularly package
ID uniqueness, required item properties,
valid package names, price constraints,
active status, and current price consistency.

Further review and owner confirmation
are required before these rules can be
considered fully validated.

## 16. Approval

| Role | Status |
|---|---|
| Domain Expert | Prepared |
| Test Designer | Pending Review |
| Test Automation Expert | Pending Review |
| QA Lead | Pending Approval |
| System Owner | Pending Confirmation |

Prepared by:

Fiyado Yudha Witama

Domain Expert - Testing QA Kelompok 4