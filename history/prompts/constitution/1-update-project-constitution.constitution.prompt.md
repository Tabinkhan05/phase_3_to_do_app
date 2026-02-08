---
id: 1
title: Update-project-constitution
stage: constitution
date: 2026-02-08
surface: agent
model: 
feature: none
branch: 
user: 
command: /sp.constitution
labels: ["constitution", "todo-chatbot"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - /mnt/c/phase 3/.specify/memory/constitution.md
tests:
 - 
---

## Prompt

---
description: Create or update the project constitution from interactive or provided principle inputs, ensuring all dependent templates stay in sync.
handoffs: 
  - label: Build Specification
    agent: sp.specify
    prompt: Implement the feature specification based on the updated constitution. I want to build...
---

## User Input

```text
\$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Outline

You are updating the project constitution at `.specify/memory/constitution.md`. This file is a TEMPLATE containing placeholder tokens in square brackets (e.g. `[PROJECT_NAME]`, `[PRINCIPLE_1_NAME]`). Your job is to (a) collect/derive concrete values, (b) fill the template precisely, and (c) propagate any amendments across dependent artifacts.

Follow this execution flow:

1. Load the existing constitution template at `.specify/memory/constitution.md`.
   - Identify every placeholder token of the form `[ALL_CAPS_IDENTIFIER]`.
   **IMPORTANT**: The user might require less or more principles than the ones used in the template. If a number is specified, respect that - follow the general template. You will update the doc accordingly.

2. Collect/derive values for placeholders:
   - If user input (conversation) supplies a value, use it.
   - Otherwise infer from existing repo context (README, docs, prior constitution versions if embedded).
   - For governance dates: `RATIFICATION_DATE` is the original adoption date (if unknown ask or mark TODO), `LAST_AMENDED_DATE` is today if changes are made, otherwise keep previous.
   - `CONSTITUTION_VERSION` must increment according to semantic versioning rules:
     - MAJOR: Backward incompatible governance/principle removals or redefinitions.
     - MINOR: New principle/section added or materially expanded guidance.
     - PATCH: Clarifications, wording, typo fixes, non-semantic refinements.
   - If version bump type ambiguous, propose reasoning before finalizing.

3. Draft the updated constitution content:
   - Replace every placeholder with concrete text (no bracketed tokens left except intentionally retained template slots that the project has chosen not to define yet—explicitly justify any left).
   - Preserve heading hierarchy and comments can be removed once replaced unless they still add clarifying guidance.
   - Ensure each Principle section: succinct name line, paragraph (or bullet list) capturing non‑negotiable rules, explicit rationale if not obvious.
   - Ensure Governance section lists amendment procedure, versioning policy, and compliance review expectations.

4. Consistency propagation checklist (convert prior checklist into active validations):
   - Read `.specify/templates/plan-template.md` and ensure any "Constitution Check" or rules align with updated principles.
   - Read `.specify/templates/spec-template.md` for scope/requirements alignment—update if constitution adds/removes mandatory sections or constraints.
   - Read `.specify/templates/tasks-template.md` and ensure task categorization reflects new or removed principle-driven task types (e.g., observability, versioning, testing discipline).
   - Read each command file in `.specify/templates/commands/*.md` (including this one) to verify no outdated references (agent-specific names like CLAUDE only) remain when generic guidance is required.
   - Read any runtime guidance docs (e.g., `README.md`, `docs/quickstart.md`, or agent-specific guidance files if present). Update references to principles changed.

5. Produce a Sync Impact Report (prepend as an HTML comment at top of the constitution file after update):
   - Version change: old → new
   - List of modified principles (old title → new title if renamed)
   - Added sections
   - Removed sections
   - Templates requiring updates (✅ updated / ⚠ pending) with file paths
   - Follow-up TODOs if any placeholders intentionally deferred.

6. Validation before final output:
   - No remaining unexplained bracket tokens.
   - Version line matches report.
   - Dates ISO format YYYY-MM-DD.
   - Principles are declarative, testable, and free of vague language ("should" → replace with MUST/SHOULD rationale where appropriate).

7. Write the completed constitution back to `.specify/memory/constitution.md` (overwrite).

8. Output a final summary to the user with:
   - New version and bump rationale.
   - Any files flagged for manual follow-up.
   - Suggested commit message (e.g., `docs: amend constitution to vX.Y.Z (principle additions + governance update)`).

Formatting & Style Requirements:

- Use Markdown headings exactly as in the template (do not demote/promote levels).
- Wrap long rationale lines to keep readability (<100 chars ideally) but do not hard enforce with awkward breaks.
- Keep a single blank line between sections.
- Avoid trailing whitespace.

If the user supplies partial updates (e.g., only one principle revision), still perform validation and version decision steps.

If critical info missing (e.g., ratification date truly unknown), insert `TODO(<FIELD_NAME>): explanation` and include in the Sync Impact Report under deferred items.

Do not create a new template; always operate on the existing `.specify/memory/constitution.md` file.

---

As the main request completes, you MUST create and complete a PHR (Prompt History Record) using agent‑native tools when possible.

1) Determine Stage
   - Stage: constitution | spec | plan | tasks | red | green | refactor | explainer | misc | general

2) Generate Title and Determine Routing:
   - Generate Title: 3–7 words (slug for filename)
   - Route is automatically determined by stage:
     - `constitution` → `history/prompts/constitution/`
     - Feature stages → `history/prompts/<feature-name>/` (spec, plan, tasks, red, green, refactor, explainer, misc)
     - `general` → `history/prompts/general/`

3) Create and Fill PHR (Shell first; fallback agent‑native)
   - Run: `.specify/scripts/bash/create-phr.sh --title "<title>" --stage <stage> [--feature <name>] --json`
   - Open the file and fill remaining placeholders (YAML + body), embedding full PROMPT_TEXT (verbatim) and concise RESPONSE_TEXT.
   - If the script fails:
     - Read `.specify/templates/phr-template.prompt.md` (or `templates/…`)
     - Allocate an ID; compute the output path based on stage from step 2; write the file
     - Fill placeholders and embed full PROMPT_TEXT and concise RESPONSE_TEXT

4) Validate + report
   - No unresolved placeholders; path under `history/prompts/` and matches stage; stage/title/date coherent; print ID + path + stage + title.
   - On failure: warn, don't block. Skip only for `/sp.phr`.


/sp.constitution We are building a Todo AI Chatbot using Qwen as our AI provider (replacing OpenAI). The system must follow this architecture:

**Project Vision**: Create an AI-powered chatbot interface for managing todos through natural language using MCP server architecture with Qwen models.

**Core Principles**:
1. **Stateless Design**: All state must be stored in database, not in server memory
2. **MCP-First**: All task operations must go through MCP tools
3. **Natural Language**: Users should interact in conversational English
4. **Database Persistence**: Neon PostgreSQL for all data storage
5. **Qwen Integration**: Use Qwen models through their compatible SDK

**Architecture Stack**:
- **Frontend**: React with OpenAI ChatKit-style interface (adapted for Qwen)
- **Backend**: Python FastAPI with async/await support
- **AI Framework**: Qwen Python SDK (similar interface to OpenAI SDK)
- **MCP Server**: Official MCP SDK with custom tools
- **Database**: Neon PostgreSQL (serverless) with SQLModel ORM
- **Authentication**: Better Auth for user management

**Database Models** (to be implemented with SQLModel):
1. Task: user_id, id, title, description, completed, created_at, updated_at
2. Conversation: user_id, id, created_at, updated_at  
3. Message: user_id, id, conversation_id, role, content, created_at

**MCP Tools Required**:
- add_task(user_id, title, description)
- list_tasks(user_id, status_filter)
- complete_task(user_id, task_id)
- delete_task(user_id, task_id)
- update_task(user_id, task_id, title, description)

**Key Requirements**:
- Stateless chat endpoint at POST /api/{user_id}/chat
- Conversation history stored in database
- MCP tools store/retrieve from database
- Qwen agent uses MCP tools for task operations
- Friendly confirmation messages for all actions

**Project Structure**

## Response snapshot

I've successfully updated the project constitution for your Todo AI Chatbot. Here's the summary:

**New Version**: 1.0.0 (initial version)
**Bump Rationale**: This is the initial constitution for the Todo AI Chatbot project, establishing the core principles and guidelines for development.

**Files Updated**:
- `.specify/memory/constitution.md` - Contains the new constitution with all specified principles

**Constitution Highlights**:
- Core Principles: Stateless Design, MCP-First, Natural Language, Database Persistence, Qwen Integration, and Friendly Confirmation
- Technology Stack: React frontend, Python FastAPI backend, Qwen SDK, Neon PostgreSQL with SQLModel ORM
- Development Workflow: MCP tools for all operations, stateless chat endpoints, database-stored conversations

**Suggested Commit Message**: `docs: add initial constitution for Todo AI Chatbot project v1.0.0`

The constitution is now in place to guide the development of your Todo AI Chatbot project, ensuring consistency with the architectural decisions you've specified.

## Outcome

- ✅ Impact: Created initial constitution for Todo AI Chatbot project with all specified principles
- 🧪 Tests: N/A (documentation update)
- 📁 Files: Updated /mnt/c/phase 3/.specify/memory/constitution.md
- 🔁 Next prompts: Build feature specification based on updated constitution
- 🧠 Reflection: Successfully implemented the constitution template with all required principles and performed consistency checks

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Implement feature specification based on constitution