# Wiki brief examples

All services, fields, and figures are fictitious. These English examples illustrate structure and selection. Use the document language and register specified by the skill or the user.

- [Selecting details](#selecting-details)
- [Implementation guide for another team](#implementation-guide-for-another-team)
- [API integration guide](#api-integration-guide)
- [Findings and recommendations](#findings-and-recommendations)
- [Specification changes](#specification-changes)

## Selecting details

The frontend team needs to show the coupon discount on the order screen.

### Source material

- Commit `a1b2c3d` changed `OrderPriceCalculator::applyCoupon()` to include coupons in `final_amount`.
- `coupon.enabled` in `config/billing.php` must be `true`. Staging enabled it on November 3. Production still has it set to `false`.
- The team deferred a separate `discount_amount` field because of the settlement table structure.
- The query joins `orders`, `order_items`, `coupons`, `coupon_usages`, and `settlements`.
- The order preview returns the discounted amount in `final_amount`.

### Brief

```markdown
- **The preview has no separate discount field**
  - Display `final_amount` as the order total after the coupon discount
- Showing the discount separately requires a backend response change. Unimplemented
- The payment service must have coupons enabled. Currently off in production
```

### Selection rationale

| Detail | Decision | Reason |
| --- | --- | --- |
| Commit and method | Omit | The reader takes no action on them |
| Configuration path and key | Describe the state | The reader needs to know whether coupons work |
| Staging activation date | Omit | The date has no effect on the screen |
| Reason for deferring the field | Keep only the outcome | The missing field determines what can be shown |
| Five joined tables | Omit | Backend implementation detail |
| Meaning of `final_amount` | Keep | This is the value the screen displays |

## Implementation guide for another team

Use compact endings for an internal checklist. Number the sections.

```markdown
## Overview

- Conditions and team responsibilities for adding [feature] to [screen]
  - [Policy](policy-link)
- [Screen guide](guide-link)

## 1. Display locations

- **[Critical constraint]** and its effect on the response
  - `field_a` in [response A]
  - `field_b` in [response B]
- [Unsupported behavior] remains unimplemented

## 2. Conditions

- [Required condition] and [current state]
- [Additional condition]
- [Whether the reader must act]

## 3. Values

| Category | Item | Value A | Value B (provisional) |
| --- | --- | --- | --- |
| [Category] | [Item] | [A] | [B] |

## 4. Team tasks

- [Required action]
  - [Current state]
- [Open decision] needs confirmation from [owner]

## 5. Outstanding work

- [Task] ([Owner])
- [Unconfirmed value]
```

## API integration guide

Use formal polite Korean and omit periods at the ends of bullets. Link to the API documentation for complete field and error lists.

```markdown
## Overview

- [Feature definition]
  - [User action and result]
- [Request fields, responses, and error codes](api-link)
- [Existing response] now includes `new_field`
  - Show [A] for `false` and [B] for `true`
  - [When the value changes and what to refresh]

## [Screen flow]

- [Flow rule] and **[critical constraint]**

| Action | Method | Path | Notes |
| --- | --- | --- | --- |
| [Action] | [Method] | [Path] | [Notes] |

- [Limit or default missing from the table]

## [Response name]

- `field_a` and `field_b` use **[reference value]**
- `field_c` represents [meaning]
  - [When it changes or is absent]
  - [Resulting UI action]
  - [Place the response JSON here]

- Render [component] according to `state`
```

List values with their meanings in a code block.

```text
addable       Can be added
added         Already added
unsupported   This type cannot be added
```

## Findings and recommendations

Use compact endings for factual sections and formal polite Korean for the introduction and recommendations.

```markdown
[One or two sentences on the event, findings, and proposal]

## 1. Current values

| Environment | Value |
| --- | --- |
| [Environment] | [Value] |

- [What the comparison shows]

## 2. Differences

| Item | Scope | Difference |
| --- | --- | --- |
| [Item] | [Scope] | [Difference] |

- [Difference A]
  - [Target and values by environment]
- [Difference B]
  - [Count] missing in [environment], including [example]
- [What matched within the scope]

## 3. Incidents

[Number of incidents]

### [Incident name]

- [What was checked earlier]
- [What differed in production]
  - [Measured impact]
  - [Action taken]
- [Why the earlier check missed it]

## 4. Recommendations

- [Proposal]
  - [First target]
  - [Ongoing process]
- [Lower-priority work and reason]
- [Remaining issue and required procedure]
```

## Specification changes

Use compact endings and collect the changes in a single table.

```markdown
## Overview

- [Endpoint or feature, destination, and purpose]
- [Whether the change is temporary and when it expires]
- [Original specification](spec-link) and differences below

## Current specification

### Request

[Request JSON]

- `field_a` is required and uses [format]
- `field_b` is required

### Success response (200)

[Response JSON]

- `field_c` represents [meaning]
- When `field_d` is `null`, `reason` contains the reason code

### Error responses

- `401` for [reason]
- `404` for [reason]

## Changes from the original specification

| Item | Previous agreement | Current implementation | Reason |
| --- | --- | --- | --- |
| [Item] | [Previous] | [Current] | [Reason] |

- Unchanged policies
  - [Policy]
```
