<!-- Space: DOCS -->
<!-- Parent: Integrations -->
<!-- Title: Address validation integration -->

# Address validation integration

> **Fictional example.** All names, endpoints and data are invented. This page shows how one document is written in Markdown and published to Confluence automatically.

| | |
|---|---|
| **Status** | Released |
| **Owner** | BA / Technical writer |
| **Task** | DOC-000 |
| **Released in** | 2.3.0 |

## 1. Overview

When a client creates or updates a customer record, the platform sends the customer's address to an external **address validation provider**. The provider returns a standardized address or an error. The platform saves the standardized address and shows a warning to the user if the address cannot be confirmed.

**Business goal:** fewer returned letters and failed deliveries caused by wrong addresses.

## 2. Scope

| In scope | Out of scope |
|---|---|
| US addresses | Addresses outside the US |
| Validation when a record is created or the address is changed | Bulk validation of existing records |
| Standardized address saved to the record | Geocoding (latitude and longitude) |

## 3. Actors

| Actor | Role |
|---|---|
| Client user | Creates or edits a customer record |
| Platform | Sends the request, saves the result, shows warnings |
| Validation provider | External service that checks and standardizes the address |

## 4. Workflow

```mermaid
sequenceDiagram
    participant User as Client user
    participant Platform
    participant Provider as Validation provider
    User->>Platform: Save customer record
    Platform->>Provider: Validate address
    Provider-->>Platform: Standardized address or error
    Platform-->>User: Record saved (with warning if not confirmed)
```

## 5. Business rules

| ID | Rule |
|---|---|
| BR-1 | Validation runs only when `line1`, `city` or `postalCode` changes. |
| BR-2 | If the provider confirms the address, the standardized version replaces the entered one. |
| BR-3 | If the provider cannot confirm the address, the entered address is kept and the record gets the flag `addressUnconfirmed = true`. |
| BR-4 | If the provider is unavailable, the record is saved and validation is retried later (up to 3 times). |

## 6. Request

`POST {{API_BASE_URL}}/address-validations`

| Parameter | Required | Type | Description |
|---|---|---|---|
| `requestId` | Yes | string | Unique ID of the request. |
| `line1` | Yes | string | Street and house number. |
| `line2` | No | string | Apartment, suite or unit. |
| `city` | Yes | string | City. |
| `state` | Yes | string | Two-letter state code. |
| `postalCode` | Yes | string | 5-digit ZIP code. |

Example (synthetic data):

```json
{
  "requestId": "REQ-000001",
  "line1": "1 sample street",
  "city": "springfield",
  "state": "IL",
  "postalCode": "00000"
}
```

## 7. Response

| Field | Type | Description |
|---|---|---|
| `requestId` | string | ID from the request. |
| `status` | string | `CONFIRMED`, `CORRECTED` or `NOT_CONFIRMED`. |
| `address` | object | Standardized address (same fields as the request). |
| `errorCode` | integer | See section 8. `0` if there is no error. |

Example (synthetic data):

```json
{
  "requestId": "REQ-000001",
  "status": "CORRECTED",
  "address": {
    "line1": "1 Sample St",
    "city": "Springfield",
    "state": "IL",
    "postalCode": "00000"
  },
  "errorCode": 0
}
```

## 8. Error handling

Generated from `error-codes.yml` (layer `public_api`). Do not edit this table by hand.

| Code | Name | Message | What the platform does |
|---|---|---|---|
| 0 | NoError | Request processed. | Saves the result |
| 1 | InvalidApiKey | API key is missing or invalid. | Logs an alert for support |
| 2 | ValidationFailed | One or more fields are invalid. | Shows the field error to the user |
| 3 | ProviderUnavailable | External provider cannot be reached. | Retries later (BR-4) |
| 4 | RecordNotFound | No matching record was found. | Sets `addressUnconfirmed = true` |

## 9. Non-functional requirements

| ID | Requirement |
|---|---|
| NFR-1 | The provider response must arrive within 3 seconds; otherwise the request is treated as code 3. |
| NFR-2 | Logs contain the request ID and error code only, never the address itself. |

## 10. Acceptance criteria

- **Given** a user saves a record with a valid address, **when** the provider returns `CORRECTED`, **then** the standardized address is saved.
- **Given** the provider returns `NOT_CONFIRMED`, **when** the record is saved, **then** the entered address is kept and `addressUnconfirmed = true`.
- **Given** the provider is unavailable, **when** the record is saved, **then** the record is saved and validation is retried up to 3 times.

## Change history

Built automatically from Git history and linked tasks.
