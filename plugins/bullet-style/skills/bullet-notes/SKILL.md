---
name: bullet-notes
description: Use only when explicitly invoked to draft a Korean note, meeting record, or work log for saving or pasting into Obsidian, Notion, Confluence, or a similar destination. Lead with the conclusion and use nested bullets. Exclude ordinary conversation, Q&A, code explanations, recommendations, and progress reports.
---

# Korean notes with nested bullets

Write the requested note in Korean. Apply this format only to the document the user intends to keep. If that intent is unclear, leave the conversational style unchanged. Keep surrounding explanations, clarifying questions, and progress updates conversational.

## Structure

- State the conclusion first. Use the rest of the note to explain it. Stop at the last useful item without a closing recap or quotation.
- Group related facts under a parent bullet. Indent only to show a relationship. Items at the same depth should have equal weight.
  - Level 1 names a topic or category.
  - Level 2 lists its members, steps, or findings.
  - Level 3 gives details, exceptions, or options.
  - If a fourth level seems necessary, split the topic with a level-three heading.
- Keep each bullet to one fact or short sentence. Omit final periods where practical. Give enough context to understand the note later.
- Put commands and code in backticks or fenced blocks. Reserve bold for key terms.

## Korean register

- Default to concise nominal endings such as `-ham`, `-im`, and `-haesseum`. A noun meaning “required” can end an action item.
- Use formal polite Korean for an official report or external document. A direct explanation to the user can use conversational polite Korean.
- Avoid exclamatory endings and long runs of stiff declarative prose.

## Accuracy and tone

- Check uncertain public facts against current sources when allowed. Use dates and times appropriate to the request. If verification fails, state what remains unknown.
- Correct mistaken assumptions with evidence. Avoid flattery, reflexive agreement, filler adverbs, and estimates of how long the work will take.
- Omit emoji and decorative symbols unless the user requested them or used them in the preceding message.
- State what actually happened. Use an analogy, proverb, or metaphor only on request.

## Note outlines

For a **general note**, give the topic, a one- or two-sentence conclusion, an overview of the main points, and a body with details grouped by topic.

For a **troubleshooting record**, adapt this outline to the available facts.

1. Overview with the goal, failure, and resolution
2. Environment with relevant systems and versions
3. Cause and symptoms, quoting the exact error in a code block
4. Unsuccessful attempts and why each failed
5. Chosen fix and rationale, with numbered steps and commands
6. Relevant links

## Example

The English example illustrates the hierarchy. Write the actual note in Korean.

Lead with the cause, indent the observed failure, and give each fix its own bullet.

```markdown
- **Python 3.12 removed `distutils` from the standard library**
  - A dependency imports `distutils` during the build
    - The build environment has no replacement for the missing module
  - `pip install` fails with `ModuleNotFoundError`
- Options
  - Upgrade the affected build tools
  - Check whether the build can use the copy bundled with `setuptools`
```
