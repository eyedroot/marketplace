---
name: wiki-brief
description: Use only when explicitly invoked to turn work results, research, or API changes into a short Korean wiki or Confluence document for others. Select facts by the reader's task and present them in tables and bullets. Exclude personal notes, ordinary chat, code explanations, and progress reports.
---

# Reader-focused wiki briefs

Write the requested document in Korean unless the user specifies another language. Keep surrounding conversation and questions in the usual style. The reader should understand each line without opening a repository, log, or server configuration.

## Workflow

1. Identify one audience and the action they should take in one sentence. For example, frontend engineers need to use a new response field on the publishing screen. Ask only if the conversation and source material leave this unclear.
2. Collect facts from the conversation, code, tickets, and research. Preserve scope, units, and certainty. Mark unverified values as needing confirmation.
3. For each fact, decide whether the reader will act on it and whether its meaning is clear on the page. Drop irrelevant details. Explain unfamiliar details the reader needs.
4. Choose the matching outline in [Examples](references/examples.md). Keep the facts the reader must see, then link to the full specification where it is needed.

Only when asked, explain what was omitted in a numbered list grouped by category in the conversation. Keep that list out of the document.

## Selection by audience

| Source material | Treatment |
| --- | --- |
| Commit hashes, PRs, branches, file paths, classes, methods, and another team's implementation | Usually omit |
| Configuration keys and environment variables | Describe the condition and current state, such as coupon support being required and currently off in production |
| Raw queries, logs, and execution plans | State the result in one line, such as about 3 million active orders in scope |
| Investigation history, discarded approaches, attributions, and check times | Usually omit |
| Long lists of similar items | Give a count and a representative example |
| Names the reader enters or sees | Keep exact API paths, fields, status codes, error codes, buttons, and menus |
| Findings and decisions | Keep quantities, units, scope, provisional status, and a short reason for a non-obvious choice |

Judge each identifier in context. A database administrator may need `table.column` and an index name. A frontend engineer may only need the corresponding response field.

## Layout

- Open with two or three lines about the topic and where to find details. Link to a specification in context.
- Give sections short noun-phrase headings. Number them when the order matters. Aim for three to six lines per section. Split or trim longer sections.
- Compare values along a common axis in a table. Examples include versions by environment, unit costs by plan, actions and endpoints, or previous and current behavior. Beneath the table, explain only what the comparison implies.
- Limit bullets to three levels. Put one fact on each line. Two short sentences can describe one state, such as a required backend change that is still unimplemented.
- End with outstanding work or recommendations only if relevant. Name open items with noun phrases and put confirmed owners in parentheses. Omit the closing recap. Include a separate references section only on request.

## Technical details

- Explain what a field means, then what to do with it. For example, show the edit menu when `has_page` is `true`.
- Put request and response samples in fenced blocks under the relevant bullet. Use fictitious accounts, tokens, and hosts. Align enumerated values with their meanings in a code block.
- For an incident, spend three or four lines on the initial check, the difference observed, the result, and the action taken.
- Use the team's own status terms, such as unimplemented, currently off, provisional, or needs confirmation.
- Bold at most one or two indispensable details per section. Leave importance markers to the user.

## Korean register and style

- For internal records, use compact nominal endings and omit periods at the ends of bullets.
- For instructions or requests sent to another team, use formal polite Korean. A factual section can use compact endings while a recommendation uses polite prose. Keep the register consistent within a section. Ask if the intended register remains unclear.
- Avoid emoji, decorative symbols, slogans, questions as headings, metaphors, proverbs, intensifiers, and evaluative praise.
- Split asides into sentences or child bullets. Avoid repeated literal translations of “through,” “about,” or “can.” Leave out the drafting history and tools used to investigate.

## Final check

Remove lines the reader cannot act on, unexplained identifiers, repeated table values, paragraphs longer than four lines, recaps, unsolicited reference sections, and lists of omissions.
