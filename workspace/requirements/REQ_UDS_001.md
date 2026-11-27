
# REQ_UDS_001 - Diagnostic Session Control

## 1. Requirement Description

The ECU shall support Diagnostic Session Control
service according to UDS ISO 14229.

## 2. Functional Requirements

- The tester sends Diagnostic Session Control request.
- Service ID: 0x10
- Sub-function: 0x03 (Extended Diagnostic Session)
- The ECU shall respond with a positive response when
  the request is accepted.

## 3. Expected Response

Positive Response:
- Response SID: 0x50
- Sub-function: 0x03

Negative Response:
- Response SID: 0x7F
- Original SID: 0x10
- NRC: Depends on ECU conditions.

## 4. Test Conditions

- CAN communication is available.
- ECU is powered ON.
- Diagnostic communication is initialized.

## 5. Acceptance Criteria

- Verify positive response.
- Verify negative response.
- Verify response timeout.
- Verify invalid sub-function handling.
