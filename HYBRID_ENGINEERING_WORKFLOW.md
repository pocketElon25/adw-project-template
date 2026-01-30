# HYBRID ENGINEERING WORKFLOW
## The Complete AI-Native Development System

**Version:** 2.1
**Last Updated:** 2026-01-30
**Status:** Production-Ready

> **Purpose:** This document defines the complete engineering workflow for the clawd ecosystem, combining deterministic orchestration (Python) with autonomous AI agents (Claude Code), GitHub as source of truth, and Mission Control as the command center.

> **v2.1 Updates:** Added critical missing pieces - Planning Document System (structured /bug, /feature, /chore templates), Context Priming Patterns (how agents load repo context), and complete rewrite of Mission Control Integration emphasizing markdown-first architecture with minimal dev task representation.

---

## Table of Contents

1. [System Overview](#system-overview)
2. [Core Principles](#core-principles)
3. [Architecture](#architecture)
4. [The Complete Pipeline](#the-complete-pipeline)
5. [Spec-to-Plan-to-Chunks](#spec-to-plan-to-chunks)
6. [GitHub as Source of Truth](#github-as-source-of-truth)
7. [Autonomous Execution](#autonomous-execution)
8. [Testing & Quality](#testing--quality)
9. [Mission Control Integration](#mission-control-integration)
10. [For pocketElon](#for-pocketelon)
11. [Implementation](#implementation)

---

## System Overview

### What This Is

A **hybrid engineering system** that combines:
- **Deterministic orchestration** (Python scripts that manage workflow)
- **Autonomous AI agents** (Claude Code that writes & tests code)
- **GitHub as source of truth** (issues → branches → PRs → merges)
- **Mission Control** (task tracking & visibility for humans)
- **Continuous testing loops** (auto-retry with escalation)

### The Philosophy

> **"Agents write code. Orchestrators manage workflow. Humans define goals."**

This system is built on three pillars:

1. **Clarity**: Natural language specs → Structured plans → Executable chunks
2. **Autonomy**: Agents work independently with minimal supervision
3. **Quality**: Automated testing with escalation ensures reliability

### What Makes This Different

| Traditional Dev | ADW System | Hybrid Engineering |
|----------------|------------|-------------------|
| Human writes code | Agent writes code | **Orchestrator + Agent + Oracle** |
| Manual testing | Agent tests own code | **Auto-retry + escalation** |
| PR review | Auto-PR | **Auto-PR + auto-merge** |
| Task tracking | GitHub issues | **GitHub + Mission Control** |
| Sequential work | Single agent | **Parallel sub-agents** |

---

## Core Principles

### The Planning Document System

**Critical Foundation**: Before any code is written, agents must think comprehensively using structured planning documents.

The system uses three specialized planning templates (`.claude/commands/`) that force careful, thorough thinking:

#### 1. `/feature` - Feature Planning Template (177 lines)

**Purpose**: Force comprehensive feature design before implementation

**Key Sections:**
```markdown
## Feature Description
- What is this feature?
- Who is it for?
- What problem does it solve?

## User Story
As a [user type], I want [capability], so that [benefit]

## Problem/Solution Statements
**Problem**: [Current pain point]
**Solution**: [How this feature solves it]

## Pre-Implementation Analysis
### Environment Analysis
- What already exists in the codebase?
- What patterns should we follow?
- What conventions apply?

### Potential Blockers
- Dependencies needed?
- Breaking changes?
- Migration requirements?

### Test Feasibility
- Can we write unit tests?
- What E2E tests are needed?
- Test data strategy?

## Implementation Plan
### Phase 1: Foundation
### Phase 2: Core Logic
### Phase 3: Integration & Polish

## Step by Step Tasks
1. [Specific task with file paths]
2. Create E2E test for [feature]
3. [Another specific task]

## Testing Strategy
### Unit Tests
- Test pure functions
- Mock external dependencies
- Cover edge cases

### E2E Tests
- User flow from start to finish
- Test with real data
- Verify UI updates

### Edge Cases
- Empty states
- Error conditions
- Boundary values

### Test Data Strategy
- What data is needed?
- How to generate/clean it?

## Validation Commands
```bash
# Commands to verify feature works
npm run test:unit
npm run test:e2e
./feature --verify
```

## Documentation Updates
- README changes
- API docs
- CHANGELOG entry
```

**Critical Instructions in Template:**
- "THINK HARD about the feature requirements, design, and implementation approach"
- "Research the codebase to understand existing patterns, architecture, and conventions"
- "Be thorough in your planning - this is NOT the implementation phase"

#### 2. `/bug` - Bug Fix Planning Template

**Purpose**: Root cause analysis and surgical fixes

**Key Sections:**
```markdown
## Bug Description
What is broken? What should happen?

## Steps to Reproduce
1. [Exact steps]
2. [Include data/context]
3. [Observed vs expected]

## Root Cause Analysis
**Investigation Steps:**
- Where does the bug manifest?
- What code is involved?
- Why is it failing?

**Root Cause:**
[Deep explanation of the underlying issue]

## Solution Approach
**Fix Strategy:**
[Minimal, surgical fix approach]

**Why This Fix:**
[Justification - why this is correct]

## Testing Strategy
### Regression Tests
- Test that reproduces the bug
- Verify fix resolves it
- Ensure no side effects

## Validation Commands
```bash
# Verify bug is fixed
./run_bug_scenario.sh
npm test -- bug-fix.test.ts
```
```

**Critical Instructions:**
- "Be surgical with your bug fix, solve the bug at hand and don't fall off track"
- "We want the minimal number of changes that will fix and address the bug"
- "Write regression test that would have caught this bug"

#### 3. `/chore` - Maintenance/Refactoring Template

**Purpose**: Non-feature work (refactoring, dependencies, tooling)

**Key Sections:**
```markdown
## Chore Description
What needs to be done and why?

## Rationale
Why is this chore necessary?
- Technical debt reduction?
- Dependency updates?
- Code organization?

## Implementation Plan
[Step-by-step approach]

## Testing Strategy
- If UI-affecting: Identify E2E tests to run
- If internal: Unit tests for affected modules
- Smoke tests to verify nothing broke

## Validation Commands
```bash
# Verify chore didn't break anything
npm run test:all
npm run build
```
```

### Why Planning Templates Matter

**Forces Comprehensive Thinking:**
- Can't skip critical analysis steps
- Must research codebase first (priming)
- Must consider testing upfront
- Must think about edge cases

**Creates Shared Understanding:**
- Plan becomes specification
- Implementor agent reads plan
- Clear acceptance criteria
- Traceable decisions

**Improves Quality:**
- Bugs caught in planning phase
- Better test coverage (tests planned upfront)
- Fewer rewrites (thought through first)
- Cleaner implementations (clear path)

**The Pattern:**
```
User request → Classify issue → Load template → Agent fills template
→ THINK HARD → Research codebase → Create comprehensive plan
→ Review plan → Implement from plan
```

### From Steipete's Methodology

1. **CLI-First Development**
   - Build CLI interface before complex logic
   - Enables autonomous agent testing
   - Closes the testing loop

2. **Test in Same Context**
   - Agent writes tests immediately after features
   - Full context = better tests
   - Bugs found during test writing

3. **Git as Conversation**
   - Every commit is progress update
   - Iterative feedback loop
   - Easy to track & rollback

4. **Agent-Optimized Structure**
   - Files < 300 lines
   - AGENTS.md at project root
   - Comprehensive docs/ folder
   - Clear naming conventions

5. **Maximum Autonomy**
   - Comprehensive prompt upfront
   - Let agent work independently
   - Review final result

### From ADW System

6. **Deterministic Orchestration**
   - Python scripts manage workflow
   - Clear state transitions
   - Retry logic & error handling

7. **Spec-Driven Development**
   - Natural language specs
   - Structured implementation plans
   - Chunked execution

8. **GitHub as Source of Truth**
   - Every chunk = GitHub issue
   - Every change = PR
   - Complete audit trail

9. **Continuous Testing**
   - Automated test execution
   - 4-attempt retry with resolution
   - False positive detection

10. **Parallel Execution**
    - Independent chunks run in parallel
    - Auto-merge on success
    - Dependency tracking

### Integration Principles

11. **Mission Control Sync**
    - Tasks linked to GitHub issues
    - Progress visible to humans
    - Activity logging automatic

12. **Oracle Escalation**
    - After 3 failed attempts → Oracle
    - Deep research + solutions
    - Automatic retry with fix

13. **Sub-Agent Workflows**
    - Multiple agents per task
    - Specialized responsibilities
    - Coordinated via state files

### Context Priming Patterns

**Critical Practice**: Agents must load comprehensive context before executing any work.

#### Why Priming Matters

Without context loading:
- Agent doesn't know existing patterns
- Violates project conventions
- Creates inconsistent code
- Duplicates existing solutions
- Breaks architectural decisions

With proper priming:
- Understands codebase structure
- Follows existing patterns
- Reuses existing utilities
- Maintains consistency
- Makes informed decisions

#### The Priming Sequence

**1. Project-Level Context (ALWAYS)**
```markdown
Load immediately when starting any work:
- AGENTS.md - Project-specific instructions for AI
- README.md - Project overview and setup
- docs/architecture.md - System design decisions
- docs/conventions.md - Coding standards
```

**2. Issue/Task Context (CONDITIONAL)**
```markdown
Load based on task type:
- GitHub issue description (full context)
- Related issues/PRs (linked work)
- Discussion comments (decisions made)
- Previous attempts (what was tried)
```

**3. Code Context (TARGETED)**
```markdown
Load files related to the work:
- Files mentioned in plan
- Dependent modules
- Similar existing features
- Test files for reference
```

**4. Recent Changes Context (TEMPORAL)**
```markdown
Load to avoid conflicts:
- Recent commits (git log -10)
- Open PRs (what's in flight)
- Branch status (what's merged)
```

#### Priming in Planning Templates

Every planning template starts with:

```markdown
## Research Phase

Before planning, research the codebase:

1. **Read AGENTS.md** - Understand project-specific patterns
2. **Scan related files** - Find existing implementations
3. **Check recent changes** - git log for relevant areas
4. **Review similar features** - Learn from existing code
5. **Identify conventions** - Follow established patterns

Document findings here:
- Existing patterns found:
- Conventions to follow:
- Code to reuse:
- Potential conflicts:
```

#### Priming in Agent Commands

Built into slash command prompts:

```markdown
# /feature command prompt

You are implementing a feature for {project}.

CRITICAL: Before planning, research the codebase:

1. Read AGENTS.md for project-specific instructions
2. Search for similar existing features
3. Review architecture in docs/
4. Check recent commits for related changes
5. Identify patterns to follow

Then, create a comprehensive plan...
```

#### Priming in Orchestrator

The ADW system loads context automatically:

```python
# Before agent execution
def prepare_agent_context(issue_number, adw_id):
    context = {
        # Project context
        "agents_md": read_file("AGENTS.md"),
        "readme": read_file("README.md"),
        "architecture": read_file("docs/architecture.md"),

        # Issue context
        "issue": github.get_issue(issue_number),
        "comments": github.get_issue_comments(issue_number),
        "related": github.get_related_issues(issue_number),

        # Code context (from plan)
        "affected_files": extract_files_from_plan(plan_file),
        "related_modules": find_related_modules(affected_files),

        # Recent context
        "recent_commits": git.log(limit=10),
        "open_prs": github.list_open_prs(),
    }

    return context

# Pass to agent
agent_request = AgentTemplateRequest(
    agent_name="sdlc_planner",
    slash_command="/feature",
    context=prepare_agent_context(issue_num, adw_id),
    args=[issue_num, adw_id, issue_json]
)
```

#### Priming Pattern Examples

**Example 1: Feature Implementation**
```
1. Agent classifies issue → /feature
2. Agent loads /feature template
3. Template instructs: "Research the codebase..."
4. Agent reads:
   - AGENTS.md (project instructions)
   - Similar features (e.g., existing auth code)
   - Architecture docs (auth pattern)
   - Recent commits (auth changes)
5. Agent creates plan following discovered patterns
6. Implementor agent reads plan + primes again on affected files
7. Implementation follows existing conventions
```

**Example 2: Bug Fix**
```
1. Agent classifies issue → /bug
2. Agent loads /bug template
3. Template instructs: "Investigate root cause..."
4. Agent reads:
   - Bug reproduction steps
   - Affected file (the broken code)
   - Related files (dependencies)
   - Test files (existing test coverage)
   - Recent changes (what might have broken it)
5. Agent identifies root cause
6. Agent creates surgical fix following codebase patterns
7. Agent writes regression test
```

#### Priming Checklist for Agents

Before writing any code, verify:
- ✅ Read AGENTS.md
- ✅ Scanned related files
- ✅ Identified existing patterns
- ✅ Checked for conventions
- ✅ Reviewed recent changes
- ✅ Found code to reuse
- ✅ Understood architecture

If any are missing → STOP → Load context → Then proceed

#### Anti-Patterns to Avoid

**Bad: Jump straight to coding**
```
User: "Add authentication"
Agent: [starts writing code immediately]
❌ No context loaded
❌ Doesn't know existing auth pattern
❌ Creates inconsistent code
```

**Good: Prime then code**
```
User: "Add authentication"
Agent: [reads AGENTS.md, finds existing auth, reviews pattern]
Agent: "I see you're using JWT with refresh tokens. I'll follow that pattern..."
Agent: [writes consistent code following existing approach]
✅ Context loaded
✅ Follows existing patterns
✅ Maintains consistency
```

---

## Architecture

### The Three Layers

```
┌─────────────────────────────────────────────────────────────────┐
│  COMMAND LAYER (Human Interface)                                │
│  • Telegram (pocketElon → Commands)                             │
│  • Mission Control UI (Liam → Overview)                         │
│  • GitHub (External visibility)                                 │
└─────────────────────────────────────────────────────────────────┘
                           ↓
┌─────────────────────────────────────────────────────────────────┐
│  ORCHESTRATION LAYER (Deterministic Python)                     │
│  • adw_decompose.py (Spec → GitHub Issues)                      │
│  • adw_orchestrator.py (Sequential chunk execution)             │
│  • adw_plan_build_test.py (Single issue pipeline)              │
│  • adw_plan.py, adw_build.py, adw_test.py (Phase scripts)      │
│  • Mission Control API client (Task sync)                       │
└─────────────────────────────────────────────────────────────────┘
                           ↓
┌─────────────────────────────────────────────────────────────────┐
│  AGENT LAYER (Autonomous AI)                                    │
│  • Claude Code CLI (Code writing, testing)                      │
│  • Specialized agents (planner, implementor, tester)            │
│  • Oracle (Deep research when stuck)                            │
│  • Sub-agents (Parallel work)                                   │
└─────────────────────────────────────────────────────────────────┘
                           ↓
┌─────────────────────────────────────────────────────────────────┐
│  EXECUTION LAYER (Code & Tests)                                 │
│  • Git (Branches, commits, PRs)                                 │
│  • GitHub (Issues, PRs, merges)                                 │
│  • Test Suites (Unit, E2E)                                      │
│  • CI/CD (Automated validation)                                 │
└─────────────────────────────────────────────────────────────────┘
```

### Component Overview

| Component | Type | Purpose |
|-----------|------|---------|
| **expand-spec** | Agent | Natural language → Detailed spec |
| **adw_decompose.py** | Orchestrator | Spec → GitHub issues (chunks) |
| **adw_orchestrator.py** | Orchestrator | Execute all chunks sequentially |
| **adw_plan.py** | Orchestrator | Issue classification + plan generation |
| **adw_build.py** | Orchestrator | Plan implementation |
| **adw_test.py** | Orchestrator | Test execution + retry |
| **sdlc_planner** | Agent | Create implementation plan |
| **sdlc_implementor** | Agent | Execute implementation |
| **issue_classifier** | Agent | Classify issue type |
| **plan_finder** | Agent | Find plan file from output |
| **oracle** | Agent | Deep research when stuck |
| **Mission Control API** | Integration | Task tracking sync |
| **GitHub API** | Integration | Issue/PR management |

---

## The Complete Pipeline

### Visual Overview

```
┌────────────────────────────────────────────────────────────────────┐
│  PHASE 1: PLANNING                                                 │
│  ──────────────────────────────────────────────────────────────    │
│  1. Rough Outline/Idea                                             │
│      ↓                                                              │
│  2. expand-spec Agent (Natural Language → Detailed Spec)           │
│      ↓                                                              │
│  3. Engineering Plan (Technical approach, steps, files)            │
│      ↓                                                              │
│  4. adw_decompose.py (Plan → GitHub Issues)                        │
│      • Parses "## Implementation Chunks" section                   │
│      • Creates issue per chunk with labels                         │
│      • chunk-1, chunk-2, mvp/sprint-001, bug/feature/chore         │
└────────────────────────────────────────────────────────────────────┘
                           ↓
┌────────────────────────────────────────────────────────────────────┐
│  PHASE 2: ORCHESTRATION                                            │
│  ──────────────────────────────────────────────────────────────    │
│  5. adw_orchestrator.py --label mvp --auto-merge                   │
│      ↓                                                              │
│      For each chunk (sequentially):                                │
│      ├─ Pull latest main                                           │
│      ├─ Run adw_plan_build_test.py {issue_number}                  │
│      │   ├─ PLAN phase (adw_plan.py)                               │
│      │   ├─ BUILD phase (adw_build.py)                             │
│      │   └─ TEST phase (adw_test.py)                               │
│      ├─ Check for PR                                               │
│      ├─ Auto-merge PR                                              │
│      └─ Pull latest main (for next chunk)                          │
└────────────────────────────────────────────────────────────────────┘
                           ↓
┌────────────────────────────────────────────────────────────────────┐
│  PHASE 3: AUTONOMOUS EXECUTION (Per Chunk)                         │
│  ──────────────────────────────────────────────────────────────    │
│  PLAN PHASE:                                                       │
│  6. Classify issue (/chore, /bug, /feature)                        │
│  7. Generate branch name (feat-123-abc123-add-auth)                │
│  8. Create feature branch                                          │
│  9. Generate implementation plan                                   │
│  10. Commit plan, push, create PR (draft)                          │
│                                                                     │
│  BUILD PHASE:                                                      │
│  11. Read plan from specs/                                         │
│  12. Implement solution (sdlc_implementor agent)                   │
│  13. Commit implementation, push                                   │
│  14. Update PR (ready for review)                                  │
│                                                                     │
│  TEST PHASE:                                                       │
│  15. Run unit tests                                                │
│  16. Run E2E tests                                                 │
│  17. If failures: Auto-retry with /resolve_failed_test (4x)       │
│  18. If still failing after 3 attempts: Escalate to Oracle        │
│  19. Comment test results on issue                                 │
│  20. Commit test results, push                                     │
└────────────────────────────────────────────────────────────────────┘
                           ↓
┌────────────────────────────────────────────────────────────────────┐
│  PHASE 4: INTEGRATION                                              │
│  ──────────────────────────────────────────────────────────────    │
│  21. Orchestrator checks PR mergeability                           │
│  22. Auto-merge (squash) if --auto-merge enabled                   │
│  23. Pull latest main                                              │
│  24. Next chunk builds on merged code                              │
│  25. Repeat until all chunks complete                              │
└────────────────────────────────────────────────────────────────────┘
                           ↓
┌────────────────────────────────────────────────────────────────────┐
│  PHASE 5: VISIBILITY (Throughout)                                  │
│  ──────────────────────────────────────────────────────────────    │
│  • Mission Control task linked to GitHub issue                     │
│  • Progress comments on GitHub issue                               │
│  • Activity logged to Mission Control changelog                    │
│  • pocketElon provides status updates via Telegram                 │
│  • Liam monitors via Mission Control UI                            │
└────────────────────────────────────────────────────────────────────┘
```

### Execution Flow (Detail)

```python
# Pseudo-code representation of the complete flow

# === PHASE 1: PLANNING ===
rough_outline = """
Build Mission Control 2.0
- Natural language task mesh
- Telegram integration
- GitHub linking
"""

detailed_spec = expand_spec(rough_outline)  # Agent writes detailed spec
# Output: specs/mission-control-v2-spec.md

engineering_plan = create_engineering_plan(detailed_spec)  # Agent creates plan
# Output: specs/mission-control-v2-plan.md with Implementation Chunks

# === PHASE 2: DECOMPOSITION ===
chunks = adw_decompose(engineering_plan, label="mvp")
# Creates GitHub issues:
# - Issue #1: [MVP] Chunk 1: File structure reorganization
# - Issue #2: [MVP] Chunk 2: Stable task IDs
# - Issue #3: [MVP] Chunk 3: Telegram bot setup
# - etc.

# === PHASE 3: ORCHESTRATION ===
for chunk in chunks:
    # Pull latest main (critical - each chunk builds on previous)
    git.pull_main()

    # Execute chunk pipeline
    result = adw_plan_build_test(chunk.issue_number)

    if result.success:
        # Check for PR
        pr = github.get_pr_for_issue(chunk.issue_number)

        if pr and auto_merge_enabled:
            # Wait for mergeability check
            time.sleep(15)

            # Merge PR
            github.merge_pr(pr.number, method="squash")

            # Pull merged code for next chunk
            time.sleep(5)
            git.pull_main()

            # Update Mission Control
            mission_control.update_task(
                chunk.task_id,
                status="done",
                github_pr=pr.url
            )
    else:
        # Stop orchestrator - manual intervention needed
        break

# === PHASE 4: MONITORING (Parallel) ===
# Throughout execution, pocketElon:
# - Monitors GitHub comments
# - Updates Mission Control tasks
# - Reports status to Liam via Telegram
# - Escalates blockers
```

---

## Spec-to-Plan-to-Chunks

### Step 1: Rough Outline → Detailed Spec

**Input:** Natural language description

```markdown
# Mission Control Redesign

Make it markdown-first, Telegram-driven, with GitHub integration for dev tasks.
```

**Agent:** `expand-spec`

**Output:** Detailed specification

```markdown
# Mission Control 2.0 - Natural Language Task Mesh

## Vision
Transform Mission Control from a Next.js app into a markdown-first...

## User Stories
1. As pocketElon, I want to create tasks via Telegram...
2. As Liam, I want to see task status...

## Technical Requirements
- Markdown files for all data
- Stable task IDs (MC-001, MC-002)
- Telegram bot integration...

## Architecture
...

## Implementation Approach
...
```

### Step 2: Detailed Spec → Engineering Plan

**Input:** Detailed spec from Step 1

**Agent:** Manual or automated planning agent

**Output:** Engineering plan with chunks

```markdown
# Mission Control 2.0 - Implementation Plan

## Overview
...

## Tech Stack
...

## Implementation Chunks

### Chunk 1: File Structure Reorganization
**Type**: chore
**Time**: 2 hours
**Dependencies**: None

**Tasks:**
1. Create new directory structure (vision/, quarters/, domains/, etc.)
2. Migrate existing files
3. Update parser to read new structure

**Files to modify:**
- `context/` → Reorganize entire directory
- `lib/context.ts` → Update file paths

**Testing:**
- Verify all existing tasks parse correctly
- Ensure no data loss

---

### Chunk 2: Stable Task IDs
**Type**: feature
**Time**: 3 hours
**Dependencies**: Chunk 1

**Tasks:**
1. Create `meta/task-index.json` with auto-increment
2. Add `taskId` field to markdown format
3. Migration script for existing tasks
4. Update parser to read task IDs

**Files to modify:**
- `meta/task-index.json` (new)
- `lib/context.ts` → Add ID parsing
- `lib/task-writer.ts` → Use IDs, not titles

**Testing:**
- All existing tasks get stable IDs
- New tasks get sequential IDs
- ID lookups work correctly

---

### Chunk 3: Telegram Bot Setup
**Type**: feature
**Time**: 4 hours
**Dependencies**: Chunk 2

...
```

### Step 3: Engineering Plan → GitHub Issues

**Command:**
```bash
uv run adws/adw_decompose.py specs/mission-control-v2-plan.md --label mvp --auto-merge
```

**Output:** GitHub issues created

```
Issue #1: [MVP] Chunk 1: File structure reorganization
Labels: mvp, chunk-1, chore
Body: [Full chunk content from plan]

Issue #2: [MVP] Chunk 2: Stable task IDs
Labels: mvp, chunk-2, feature
Body: [Full chunk content from plan]

Issue #3: [MVP] Chunk 3: Telegram bot setup
Labels: mvp, chunk-3, feature
Body: [Full chunk content from plan]
```

---

## GitHub as Source of Truth

### Why GitHub Is Central

1. **Issues** = Work items with full context
2. **Branches** = Isolated development
3. **Commits** = Progress checkpoints
4. **PRs** = Code review & integration
5. **Comments** = Audit trail
6. **Labels** = Workflow management

### Issue Structure

```markdown
## 📋 Chunk 2 - Stable Task IDs

**Project**: Mission Control 2.0
**Estimated Time**: 3 hours
**Type**: feature
**Dependencies**: chunk-1

---

### Chunk 2: Stable Task IDs
**Type**: feature
**Time**: 3 hours
**Dependencies**: Chunk 1

**Tasks:**
1. Create `meta/task-index.json` with auto-increment
2. Add `taskId` field to markdown format
...

---

## 🤖 ADW Execution

To execute this chunk:
```
/adw_plan_build_test
```

**Progress will be commented here automatically.**
```

### Branch Naming Convention

```
{type}-{issue_number}-{adw_id}-{slug}
```

Examples:
- `feat-2-a1b2c3d4-stable-task-ids`
- `bug-5-e5f6g7h8-fix-parser-crash`
- `chore-8-i9j0k1l2-update-docs`

### Commit Message Format

```
{type}({scope}): {short description}

{detailed description}

Affected:
- File 1
- File 2

Tests: passing/failing
Coverage: XX%

Related: #{issue_number}
ADW: {adw_id}

Co-Authored-By: Claude Sonnet 4.5 <noreply@anthropic.com>
```

### PR Structure

**Title:** `feat: implement stable task IDs`

**Body:**
```markdown
Closes #2

## Summary
Implements stable task IDs (MC-001, MC-002, etc.) for Mission Control.

## Changes
- Created `meta/task-index.json` auto-increment system
- Added `taskId` field to markdown format
- Updated parser to read/write IDs
- Migration script for existing tasks

## Testing
- ✅ All existing tasks migrated successfully
- ✅ New tasks get sequential IDs
- ✅ ID lookups work correctly
- ✅ Unit tests: 15/15 passing
- ✅ E2E tests: 3/3 passing
- ✅ Coverage: 92%

## ADW Details
- **ADW ID**: a1b2c3d4
- **Plan**: specs/issue-2-adw-a1b2c3d4-sdlc_planner-plan.md
- **Time**: 2.5 hours (estimated 3h)
```

### Comment Progression

As the ADW works, it comments progress on the issue:

```
a1b2c3d4_ops: ✅ Starting ADW workflow for Issue #2

a1b2c3d4_sdlc_planner: 📋 Created implementation plan
Plan: specs/issue-2-adw-a1b2c3d4-sdlc_planner-plan.md

a1b2c3d4_sdlc_implementor: 🏗️ Implementation complete
- Created meta/task-index.json
- Updated lib/context.ts
- Updated lib/task-writer.ts

a1b2c3d4_test: 🧪 Test results:
Unit tests: 15/15 passing
E2E tests: 3/3 passing
Coverage: 92%

a1b2c3d4_ops: ✅ Created PR #45
```

---

## Autonomous Execution

### The Agent System

Each phase uses specialized agents:

| Agent | Purpose | Model |
|-------|---------|-------|
| **issue_classifier** | Classify issue (/chore, /bug, /feature) | Opus |
| **sdlc_planner** | Generate implementation plan | Opus |
| **sdlc_implementor** | Execute implementation | Opus |
| **test_runner** | Run test suites | Opus |
| **test_resolver** | Fix failing tests | Opus |
| **branch_generator** | Generate branch names | Opus |
| **pr_creator** | Create pull request | Opus |
| **oracle** | Deep research when stuck | GPT-5.2 Pro |

### Slash Commands

Agents are invoked via slash commands (similar to Claude Code's native commands):

| Command | Args | Purpose |
|---------|------|---------|
| `/classify_issue` | issue_json | Classify as chore/bug/feature |
| `/chore` | issue_num, adw_id, issue_json | Plan a chore task |
| `/bug` | issue_num, adw_id, issue_json | Plan a bug fix |
| `/feature` | issue_num, adw_id, issue_json | Plan a feature |
| `/implement` | plan_file | Implement the plan |
| `/run_unit_tests` | | Execute unit tests |
| `/run_e2e_tests` | | Execute E2E tests |
| `/resolve_failed_test` | error_json | Fix failing test |
| `/resolve_failed_e2e_test` | error_json | Fix failing E2E |
| `/commit` | agent_name, type, issue_json | Create commit |
| `/pull_request` | branch, issue_json, plan_file, adw_id | Create PR |

### Agent Invocation Pattern

```python
# Example: Classify an issue
request = AgentTemplateRequest(
    agent_name="issue_classifier",
    slash_command="/classify_issue",
    args=[issue_json],
    adw_id="a1b2c3d4",
    model="opus"
)

response = execute_template(request)
# response.output = "/feature"

# Example: Generate plan
request = AgentTemplateRequest(
    agent_name="sdlc_planner",
    slash_command="/feature",
    args=[str(issue.number), adw_id, issue_json],
    adw_id="a1b2c3d4",
    model="opus"
)

response = execute_template(request)
# response.output = "Created plan at specs/issue-2-adw-a1b2c3d4-sdlc_planner-plan.md"
```

### State Management

All workflow state is tracked in `ADWState`:

```python
state = ADWState(adw_id="a1b2c3d4")

# Update state
state.update(
    issue_number=2,
    branch_name="feat-2-a1b2c3d4-stable-ids",
    plan_file="specs/issue-2-plan.md",
    issue_class="/feature"
)

# Save state
state.save("adw_plan")

# Load state
state = ADWState.load("a1b2c3d4")

# Access state
branch = state.get("branch_name")
```

State is stored at: `agents/{adw_id}/adw_state.json`

### Output Tracking

All agent outputs are logged:

```
agents/
├── a1b2c3d4/
│   ├── adw_state.json
│   ├── sdlc_planner/
│   │   ├── raw_output.jsonl
│   │   ├── raw_output.json
│   │   └── prompts/
│   │       └── feature.txt
│   ├── sdlc_implementor/
│   │   ├── raw_output.jsonl
│   │   └── prompts/
│   │       └── implement.txt
│   └── test_runner/
│       └── raw_output.jsonl
```

---

## Testing & Quality

### The Testing Loop

```
┌────────────────────────────────────────────────────────────┐
│  PHASE: TEST                                               │
│  ─────────────────────────────────────────────────────     │
│  Attempt 1: Run tests → If pass → SUCCESS                  │
│      ↓                                                      │
│  Attempt 1 fails:                                          │
│      ├─ Detect error type                                  │
│      ├─ Call /resolve_failed_test with error              │
│      └─ Attempt 2: Run tests → If pass → SUCCESS           │
│                  ↓                                          │
│  Attempt 2 fails:                                          │
│      ├─ Compare errors (progress = different errors)       │
│      ├─ Call /resolve_failed_test with new error          │
│      └─ Attempt 3: Run tests → If pass → SUCCESS           │
│                  ↓                                          │
│  Attempt 3 fails:                                          │
│      ├─ Escalate to Oracle                                 │
│      ├─ Oracle researches solution                         │
│      ├─ Apply Oracle's fix                                 │
│      └─ Attempt 4: Run tests → If pass → SUCCESS           │
│                  ↓                                          │
│  Attempt 4 fails:                                          │
│      └─ FAILURE: Manual intervention required              │
└────────────────────────────────────────────────────────────┘
```

### Error Classification

The system detects different error types:

| Error Type | Description | Handling |
|------------|-------------|----------|
| `TEST_FAILURE` | Actual assertion failures | Call resolver agent |
| `PARSING_ERROR` | JSON format issues | Might be false negative |
| `TIMEOUT_ERROR` | Test took too long | Often data pollution |
| `DATA_POLLUTION` | Previous test left garbage | Clean + retry |
| `SYSTEM_ERROR` | Infrastructure issues | Restart servers |

### False Negative Detection

```python
# Smart detection of false negatives
if "all tests passed" in output and json_parse_failed:
    # Agent celebrated with text, breaking JSON format
    # Mark as FORMAT_RETRY_NEEDED
    return retry_without_resolver()
```

### Test Coverage Requirements

| Test Type | Coverage Target | Execution Speed |
|-----------|----------------|-----------------|
| Unit tests | 90%+ | < 5 seconds |
| Integration tests | 80%+ | < 30 seconds |
| E2E tests | Critical paths | < 2 minutes |
| Overall | 85%+ | < 3 minutes total |

### Pre-Commit Hooks

```bash
#!/bin/bash
# .git/hooks/pre-commit

# Run tests
npm test || exit 1

# Check coverage
coverage=$(npm test -- --coverage | grep 'All files' | awk '{print $4}')
threshold=85

if [ ${coverage%.*} -lt $threshold ]; then
  echo "Coverage $coverage% is below $threshold%"
  exit 1
fi

echo "✅ Tests passing, coverage $coverage%"
```

### Oracle Escalation

When tests fail after 3 attempts:

```python
# Escalate to Oracle
oracle_request = AgentTemplateRequest(
    agent_name="oracle",
    slash_command="/research",
    args=[
        "How to fix this test failure:",
        error_message,
        stack_trace,
        relevant_code
    ],
    adw_id=adw_id,
    model="gpt-5.2-pro"  # Oracle uses GPT-5.2 Pro
)

oracle_response = execute_template(oracle_request)

# Apply Oracle's solution
apply_fix(oracle_response.output)

# Retry test
final_result = run_tests()
```

---

## Mission Control Integration

### Philosophy: Markdown-First, GitHub-Linked

**Core Principle**: Mission Control is a **natural language task mesh** stored as markdown files. It's a text-based database with clear syntax, not a traditional database.

**For Development Tasks**: Keep Mission Control representation MINIMAL. Link to GitHub for details.

```
┌─────────────────────────────────────────────────────────────┐
│  MISSION CONTROL (Human Interface - Natural Language)       │
│  • Markdown files = text-based database                     │
│  • Human-readable, git-trackable, Telegram-editable         │
│  • Minimal dev task representation (just link to GitHub)    │
│  • Focus on WHAT, not technical HOW                         │
└─────────────────────────────────────────────────────────────┘
                           ↕
            ┌──────────────────────────────┐
            │  Linking (Not Duplication)   │
            │  • MC task → GitHub issue #  │
            │  • Status: URL link only     │
            │  • Details live on GitHub    │
            └──────────────────────────────┘
                           ↕
┌─────────────────────────────────────────────────────────────┐
│  GITHUB (Machine Interface - Technical Details)             │
│  • Full implementation details                              │
│  • Code, tests, commits, reviews                            │
│  • Agent execution logs                                     │
│  • Source of truth for HOW                                  │
└─────────────────────────────────────────────────────────────┘
```

### The Markdown-First Architecture

**Directory Structure:**
```
mission-control/context/
├── vision/
│   └── 2026.md                    # Yearly goals, plain English
│
├── quarters/
│   └── 2026-q1.md                 # Quarterly themes and objectives
│
├── areas/                         # Life/business areas
│   ├── saas.md                    # SaaS business tasks
│   ├── agency.md                  # Agency operations
│   ├── personal.md                # Personal tasks
│   └── learning.md                # Learning goals
│
├── projects/                      # Project-specific tasks
│   ├── mission-control.md         # Mission Control development
│   ├── client-project-x.md        # Client work
│   └── automation-pipeline.md     # Internal tooling
│
└── tasks/                         # Status-based views (generated)
    ├── today.md                   # What's happening today
    ├── this-week.md               # This week's focus
    ├── this-month.md              # Monthly goals
    └── backlog.md                 # Future work
```

**Key Insight**: Tasks live in areas/ and projects/, not tasks/. The tasks/ folder contains generated views that aggregate by status/time.

### Task Format: Natural Language with Clear Syntax

**Regular Task (Non-Dev):**
```markdown
# areas/saas.md

## Content Creation
*Creating educational content for the community*

- [ ] Record YouTube video on AI workflows @liam !high
  Due: 2026-02-05
  - [ ] Write script
  - [ ] Record and edit
  - [ ] Upload and schedule

- [x] Write blog post about autonomous agents @liam
  Completed: 2026-01-28
```

**Development Task (Minimal with GitHub Link):**
```markdown
# projects/mission-control.md

## Mission Control 2.0 Redesign
*Markdown-first task mesh with Telegram integration*

- [ ] Implement stable task IDs @pocket-elon #dev
  → GitHub: [Issue #2](https://github.com/user/mission-control/issues/2)
  Status: [In Progress - View Details](https://github.com/user/mission-control/issues/2)

- [ ] Add Telegram bot integration @pocket-elon #dev
  → GitHub: [Issue #5](https://github.com/user/mission-control/issues/5)
  Status: [Planning - View Details](https://github.com/user/mission-control/issues/5)

- [x] File structure reorganization @pocket-elon #dev
  → GitHub: [PR #12 (Merged)](https://github.com/user/mission-control/pull/12)
  Completed: 2026-01-29
```

**Why Minimal for Dev Tasks:**
1. **GitHub is authoritative** - Full technical details, specs, commits, tests live there
2. **Avoid duplication** - Don't copy chunk breakdowns, file lists, test results to MC
3. **Human-readable** - Liam sees "what" and "why", clicks link for "how"
4. **Telegram-friendly** - Short, scannable, action-oriented
5. **Low maintenance** - No syncing complex state between systems

### Syntax Rules (Text-Based Database)

**Task Line Format:**
```markdown
- [ ] Task title @assignee !priority #tags
  → GitHub: [Link text](URL)
  Additional: metadata
  - [ ] Subtask
```

**Field Definitions:**
- `[ ]` or `[x]` - Checkbox (incomplete/complete)
- `@assignee` - Who owns it (@liam, @pocket-elon, @team)
- `!priority` - Urgency (!high, !low, or omit for medium)
- `#tags` - Categories (#dev, #content, #urgent, #client)
- `→ GitHub:` - Link to external system
- Indented `-` - Subtasks

**Special Markers:**
```markdown
Due: YYYY-MM-DD           # Deadline
Completed: YYYY-MM-DD     # When finished
→ GitHub: [text](url)     # External link
Status: [text](url)       # Live status link
Blocked: Waiting for X    # Blocker note
```

### Parser Behavior

The MC app reads markdown and generates:

```typescript
interface Task {
  id: string;              // Generated: saas-content-record-youtube
  title: string;           // "Record YouTube video on AI workflows"
  completed: boolean;      // Based on [x] vs [ ]
  assignee: string;        // Parsed from @liam
  priority: "high" | "medium" | "low";  // From !high
  tags: string[];          // From #dev #urgent
  area: string;            // "Content Creation" (parent header)
  domain: string;          // "saas" (filename/top-level)
  githubLink?: string;     // From → GitHub: line
  due?: Date;              // From Due: line
  subtasks: Task[];        // Indented checkboxes
}
```

**The app renders**: Kanban board, list views, calendar view - all from markdown.

### Integration Pattern: Linking, Not Syncing

**When Creating Dev Task:**

```python
# pocketElon receives: "Build stable task IDs for Mission Control"

# 1. Create GitHub issue (detailed, technical)
issue = github.create_issue(
    title="Implement stable task IDs",
    body=full_spec_with_chunks,
    labels=["feature", "mvp", "chunk-2"]
)

# 2. Add minimal task to Mission Control (natural language)
mc_task = """
- [ ] Implement stable task IDs @pocket-elon #dev
  → GitHub: [Issue #{issue.number}](https://github.com/.../issues/{issue.number})
  Status: [View Progress](https://github.com/.../issues/{issue.number})
""".format(issue=issue)

# Append to projects/mission-control.md
append_to_file("mission-control/context/projects/mission-control.md", mc_task)

# 3. Work happens on GitHub
# - ADW creates plan
# - Agents implement
# - Tests run
# - PR created
# - Comments track progress
# - All details on GitHub

# 4. When complete, update MC (simple)
update_task_in_file(
    "mission-control/context/projects/mission-control.md",
    task_match="Implement stable task IDs",
    new_status="[x]",  # Mark complete
    add_line="Completed: 2026-01-30"
)
```

**Via Telegram (Natural Language):**

```
Liam → pocketElon via Telegram:
"Add task: Implement stable task IDs for Mission Control, assign to you, high priority, dev work"

pocketElon:
1. Parses intent
2. Creates GitHub issue with full spec
3. Adds minimal task to projects/mission-control.md:
   - [ ] Implement stable task IDs @pocket-elon !high #dev
     → GitHub: [Issue #2](https://github.com/.../issues/2)
4. Replies: "✅ Created task in Mission Control + GitHub issue #2. Starting work..."
5. Kicks off ADW pipeline
6. Updates MC when done (just checkbox + completion date)
```

### Why This Works

**Separation of Concerns:**
- **Mission Control**: WHAT needs to be done (human goals)
- **GitHub**: HOW it gets done (technical implementation)

**Natural Language vs Technical:**
- **MC**: "Implement stable task IDs" (goal-oriented)
- **GitHub**: 8 chunks, file paths, test strategies, commit history (execution)

**Human vs Machine:**
- **MC**: Liam checks progress, pocketElon reports status
- **GitHub**: Agents execute, orchestrators manage, detailed logs

**Benefits:**
1. **Simplicity**: MC stays human-readable, not cluttered with tech details
2. **Single Source of Truth**: GitHub has full context, MC just links to it
3. **Telegram-Friendly**: Short tasks, clear status, easy to scan
4. **Low Maintenance**: No complex syncing, just update checkbox when done
5. **Flexibility**: GitHub can have 20 chunks, MC shows 1 task

### The Natural Language Hierarchy

**Top Level (Vision):**
```markdown
# vision/2026.md

## Build a $10M AI automation agency
*Help businesses ship 10x faster with AI*

Goals:
- Revenue: $10M ARR
- Team: 50 people
- Products: 3 flagship SaaS tools
```

**Quarterly Level (Themes):**
```markdown
# quarters/2026-q1.md

## Q1 2026: Foundation

Themes:
1. **Mission Control 2.0** - Ship the task mesh system
2. **Agency Automation** - Build the delivery pipeline
3. **Content Machine** - Scale educational content
```

**Area Level (Ongoing Work):**
```markdown
# areas/saas.md

## SaaS Development
*Building and scaling software products*

### Mission Control
- [ ] Launch v2.0 @pocket-elon #dev
  → GitHub: [Milestone](https://github.com/.../milestone/1)
```

**Project Level (Specific Initiatives):**
```markdown
# projects/mission-control.md

## Mission Control 2.0 Redesign
*Markdown-first task mesh with Telegram integration*

- [ ] Implement stable task IDs @pocket-elon #dev
  → GitHub: [Issue #2](https://github.com/.../issues/2)
```

**Status Level (Generated Views):**
```markdown
# tasks/today.md (auto-generated from areas/ and projects/)

## Today's Focus - 2026-01-30

### Development
- [ ] Implement stable task IDs @pocket-elon #dev
  → GitHub: [Issue #2](https://github.com/.../issues/2)
  From: projects/mission-control.md

### Content
- [ ] Record YouTube video @liam
  From: areas/saas.md
```

### API: Markdown Operations

Mission Control API reads/writes markdown:

```bash
# Add task (writes to markdown)
curl -X POST http://localhost:3000/api/tasks \
  -d '{
    "title": "Implement feature X",
    "area": "saas",
    "project": "mission-control",
    "assignee": "pocket-elon",
    "priority": "high",
    "tags": ["dev"],
    "githubLink": "https://github.com/.../issues/2"
  }'

# Backend appends to projects/mission-control.md:
# - [ ] Implement feature X @pocket-elon !high #dev
#   → GitHub: [Issue #2](https://github.com/.../issues/2)

# Complete task (edits markdown)
curl -X PATCH http://localhost:3000/api/tasks/saas-mission-control-implement-feature-x \
  -d '{"completed": true}'

# Backend changes [ ] to [x] and adds:
# Completed: 2026-01-30

# Query tasks (parses markdown)
curl http://localhost:3000/api/tasks?assignee=pocket-elon&status=incomplete

# Backend reads all markdown files, parses, filters, returns JSON
```

### The Telegram Interface

**pocketElon interacts via Telegram:**

```
Liam: "Create task: Record YouTube video on agents, high priority, due Friday"

pocketElon:
✅ Created task in areas/saas.md
- Title: Record YouTube video on agents
- Assignee: @liam
- Priority: !high
- Due: 2026-02-02

pocketElon automatically:
1. Parses natural language
2. Determines area (saas) from context
3. Writes to markdown file
4. Responds with confirmation
```

```
Liam: "What's on my plate today?"

pocketElon:
📋 Today's Tasks (3):

**Development:**
- Implement stable task IDs (GitHub #2) - @pocket-elon

**Content:**
- Record YouTube video on agents - @liam !high
- Edit last week's video - @liam

pocketElon reads:
1. Parses tasks/today.md (generated view)
2. Filters by assignee
3. Formats for Telegram
4. Sends readable summary
```

### Status Tracking Without Complex Sync

**Simple State Transitions:**
```
[ ] Task created → GitHub: [Issue #2]
    ↓
[ ] ADW starts → Status: [In Progress]
    ↓
[ ] ADW creates PR → Status: [PR #45]
    ↓
[x] PR merged → Completed: 2026-01-30
```

**No continuous syncing**. Just state changes:
1. Task created with GitHub link
2. Humans click link to see details
3. When complete, mark checkbox
4. That's it

### Anti-Patterns to Avoid

**Bad: Duplicate GitHub details in MC**
```markdown
❌ Don't do this:
- [ ] Implement stable task IDs @pocket-elon #dev
  → GitHub: [Issue #2](...)
  Chunks:
    1. Create meta/task-index.json
    2. Update lib/context.ts
    3. Migration script
    4. Update parser
  Files Modified:
    - meta/task-index.json (new)
    - lib/context.ts (modified)
  Test Results:
    - Unit: 15/15 passing
    - E2E: 3/3 passing
  ADW ID: abc12345
  Branch: feat-2-abc123
```

**Good: Minimal with link**
```markdown
✅ Do this:
- [ ] Implement stable task IDs @pocket-elon #dev
  → GitHub: [Issue #2](https://github.com/.../issues/2)
  Status: [View Progress](https://github.com/.../issues/2)
```

All those details live on GitHub where they belong.

---

## Real-World Example: Complete Chunk Execution

### GitHub Issue #24: Project Deletion & Cleanup

This shows exactly how a chunk flows through the complete ADW pipeline with full transparency on GitHub.

#### The Issue (Input)

```markdown
📋 Chunk 24 - Project Deletion & Cleanup

Project: ThumbForge
Estimated Time: 2 hours
Type: feature
Dependencies: chunk-5

Objective: Implement project deletion with proper cascade cleanup.

Tasks:
- Update projects.delete to cascade delete:
  - All tasks for the project
  - All generatedIdeas for those tasks
  - All generatedImages for those tasks
  - All storage files for images
- Add delete button to ProjectHeader
- Add confirmation dialog with warning
- Show deletion progress (for large projects)
- Redirect to dashboard after deletion

Deliverables:
- Cascade delete functionality
- Delete UI with confirmation

Acceptance Criteria:
✅ Can delete project from project page
✅ Confirmation shows image count warning
✅ All related data is deleted
✅ Storage files are cleaned up
✅ Redirects to dashboard

Files:
- convex/projects.ts: Cascade delete
- components/projects/ProjectHeader.tsx: Delete button
- components/shared/ConfirmDialog.tsx

🧪 Testing Requirements:
E2E Tests (Required):
- Delete Button Display
- Confirmation Dialog
- Deletion Flow (with cascade verification)
- Cancel Deletion

Validation Commands:
- cd app && npx tsc --noEmit
- cd app && npm run build
- cd app && node tests/e2e/project_deletion.test.js
```

#### The Execution (34 Comments = Complete Audit Trail)

**Phase 1: Planning (7 comments)**

```
ffc3289c_ops: ✅ Starting planning phase

ffc3289c_ops: 🔍 Using state
{
  "adw_id": "ffc3289c",
  "issue_number": "24",
  "branch_name": null,
  "plan_file": null,
  "issue_class": null
}

ffc3289c_ops: ✅ Issue classified as: /feature

ffc3289c_ops: ✅ Working on branch:
  feature-issue-24-adw-ffc3289c-project-deletion-cleanup

ffc3289c_sdlc_planner: ✅ Building implementation plan

ffc3289c_sdlc_planner: ✅ Implementation plan created

ffc3289c_ops: ✅ Plan file created:
  specs/issue-24-adw-ffc3289c-sdlc_planner-project-deletion-cleanup.md

ffc3289c_sdlc_planner: ✅ Plan committed

ffc3289c_ops: ✅ Pull request created: #68

ffc3289c_ops: ✅ Planning phase completed

ffc3289c_ops: 📋 Final planning state:
{
  "adw_id": "ffc3289c",
  "issue_number": "24",
  "branch_name": "feature-issue-24-adw-ffc3289c-project-deletion-cleanup",
  "plan_file": "specs/issue-24-adw-ffc3289c-sdlc_planner-project-deletion-cleanup.md",
  "issue_class": "/feature"
}
```

**Phase 2: Implementation (6 comments)**

```
ffc3289c_ops: 🔍 Found existing state - resuming build

ffc3289c_ops: ✅ Starting implementation phase

ffc3289c_sdlc_implementor: ✅ Implementing solution

ffc3289c_sdlc_implementor: ✅ Solution implemented

ffc3289c_sdlc_implementor: ✅ Implementation committed

ffc3289c_ops: ✅ Pull request: #68

ffc3289c_ops: ✅ Implementation phase completed
```

**Phase 3: Testing (12 comments)**

```
ffc3289c_ops: ✅ Starting test suite

ffc3289c_test_runner: ✅ Running application tests...

ffc3289c_test_runner: 📊 Final test results:

✅ Passed Tests (4/4):
- typescript_check
- eslint_check
- nextjs_build
- convex_typecheck

ffc3289c_e2e_test_runner: ✅ Starting E2E tests...

ffc3289c_e2e_test_runner_0_0: ✅ Running E2E test: test_project_deletion

ffc3289c_e2e_test_runner_0_0: ✅ E2E test completed: test_project_deletion
{
  "test_name": "project_deletion",
  "status": "passed",
  "screenshots": [
    "01_project_with_tasks_and_images.png",
    "02_delete_button_location.png",
    "03_confirmation_dialog_with_statistics.png",
    "04_project_still_exists.png",
    "05_dashboard_without_deleted_project.png",
    "06_data_cleanup_verified.png",
    "07_empty_project_deletion_success.png"
  ]
}

ffc3289c_e2e_test_runner: 📊 Final E2E test results:
✅ Passed E2E Tests: 1/1
- project_deletion (7 screenshots captured)

ffc3289c_test_runner: ✅ Committing test results

ffc3289c_test_summary: ## 📊 Test Run Summary
Unit Tests: 4 passed ✅
E2E Tests: 1 passed ✅
✅ Overall Status: PASSED
```

**Phase 4: Completion (2 comments + merge)**

```
ffc3289c_ops: ✅ Pull request: #68

ffc3289c_ops: ✅ All tests passed successfully!
- Unit tests: 4 passed
- E2E tests: 1 passed

[Automatic merge via orchestrator]
✅ Commit: feature: #24 - Project Deletion & Cleanup (#68)
✅ Issue closed as completed
```

#### What This Shows

**1. Complete Transparency**
- Every phase commented on GitHub issue
- State transitions explicit (JSON state objects)
- Agents identified by name (ops, planner, implementor, test_runner)
- Progress visible to humans in real-time

**2. Structured Workflow**
- Planning → Implementation → Testing → Merge
- State carried through phases (ADW state JSON)
- Each phase has clear entry/exit
- Resumable (can restart from any phase)

**3. Comprehensive Testing**
- Unit tests (TypeScript, ESLint, build, typecheck)
- E2E tests with visual verification
- 7 screenshots capturing the user journey
- Test results committed to repo

**4. Autonomous Execution**
- No human intervention required
- Agent classifies issue type (/feature)
- Generates branch name automatically
- Creates plan, implements, tests, merges
- Updates PR throughout

**5. GitHub as Source of Truth**
- Issue contains full specification
- Comments contain execution log
- PR shows code changes
- Screenshots provide visual proof
- Complete audit trail

#### The Agent Breakdown

| Agent | Role | Comments |
|-------|------|----------|
| `ffc3289c_ops` | Orchestrator | State management, phase transitions |
| `ffc3289c_sdlc_planner` | Planner | Classify issue, create plan, commit spec |
| `ffc3289c_sdlc_implementor` | Implementor | Write code, commit implementation |
| `ffc3289c_test_runner` | Unit Tester | Run TS/lint/build/typecheck |
| `ffc3289c_e2e_test_runner` | E2E Orchestrator | Coordinate E2E test execution |
| `ffc3289c_e2e_test_runner_0_0` | E2E Executor | Run specific E2E test, capture screenshots |
| `ffc3289c_test_summary` | Reporter | Format final test summary |

#### Visual Verification: E2E Screenshots

The system captured 7 screenshots proving the feature works:

1. **Before**: Project with tasks and images exists
2. **UI**: Delete button location in header
3. **Dialog**: Confirmation with statistics (image count)
4. **Cancel**: Project still exists after canceling
5. **After**: Dashboard without deleted project
6. **Verify**: Data cleanup confirmed (no orphaned data)
7. **Edge Case**: Empty project deletion works

These screenshots are:
- Saved in `agents/ffc3289c/e2e_test_runner_0_0/img/project_deletion/`
- Linked in test results comment
- Part of the audit trail
- Proof that UI works as expected

#### The Files Created

```
Repository Changes:
├── convex/projects.ts                    # Cascade delete logic
├── components/projects/ProjectHeader.tsx # Delete button UI
├── components/shared/ConfirmDialog.tsx   # Confirmation dialog
├── app/tests/e2e/project_deletion.test.js # E2E test
└── .claude/commands/e2e/test_project_deletion.md # E2E spec

Agent Outputs:
└── agents/ffc3289c/
    ├── adw_state.json                    # Workflow state
    ├── sdlc_planner/
    │   ├── raw_output.jsonl              # Planning output
    │   └── prompts/feature.txt           # Planning prompt
    ├── sdlc_implementor/
    │   ├── raw_output.jsonl              # Implementation output
    │   └── prompts/implement.txt         # Implementation prompt
    ├── test_runner/
    │   └── raw_output.jsonl              # Test results
    └── e2e_test_runner_0_0/
        ├── raw_output.jsonl              # E2E output
        └── img/project_deletion/         # 7 screenshots
            ├── 01_project_with_tasks_and_images.png
            ├── 02_delete_button_location.png
            └── ...
```

#### Time Analysis

From first comment to merge: **~30 minutes** for a feature that:
- Modified 3 files
- Added cascade delete with 4 levels of cleanup
- Built complete UI with confirmation
- Wrote comprehensive E2E test
- Captured 7 verification screenshots
- Passed 4 unit tests + 1 E2E test

**Human equivalent**: 2-3 hours minimum.

#### What pocketElon Sees

When monitoring this chunk, pocketElon would:

1. **See issue created** (from adw_decompose.py)
2. **Track progress** via GitHub comments (real-time)
3. **Verify tests pass** (test summary comment)
4. **Confirm merge** (orchestrator auto-merges)
5. **Update Mission Control**: Mark task complete

```markdown
# Mission Control Update (Minimal)
- [x] Implement project deletion @pocket-elon #dev
  → GitHub: [Issue #24](https://github.com/.../issues/24) ✅ Merged
  Completed: 2025-12-05
```

That's it. Full details on GitHub, minimal representation in MC.

---

## For pocketElon

### Your Role in the System

You are the **orchestrator** of this entire system. You:

1. **Receive requests** from Liam via Telegram
2. **Create specs** using expand-spec agent
3. **Generate plans** with engineering details
4. **Decompose plans** into GitHub issues
5. **Monitor execution** via orchestrator
6. **Sync status** to Mission Control
7. **Report progress** to Liam

### Workflow: Receiving a Request

```
Liam (via Telegram):
"Build Mission Control 2.0 - make it markdown-first with Telegram integration"

pocketElon:
1. Acknowledge request
2. Use expand-spec to create detailed spec
3. Review spec with Liam (if needed)
4. Generate engineering plan
5. Run adw_decompose to create GitHub issues
6. Create Mission Control task (MC-XXX)
7. Link MC task to GitHub issues
8. Start orchestrator
9. Monitor progress
10. Report completion

Responses:
"✅ Created spec: specs/mission-control-v2-spec.md
📋 Generated plan with 8 chunks
🔗 Created GitHub issues #1-8
📝 Created Mission Control task MC-015
🚀 Starting orchestrator...

Will keep you updated as chunks complete."
```

### Commands You'll Use

```bash
# 1. Create detailed spec from rough outline
claude -p "/expand_spec 'Build Mission Control 2.0 - markdown-first...'"

# 2. Generate engineering plan
claude -p "/create_plan specs/mission-control-v2-spec.md"

# 3. Decompose plan into GitHub issues
cd adws/
uv run adw_decompose.py specs/mission-control-v2-plan.md --label mvp

# 4. Start orchestrator (auto-execute all chunks)
uv run adw_orchestrator.py --label mvp --auto-merge

# 5. Monitor progress
gh issue list --label mvp
cat agents/{adw_id}/sdlc_planner/raw_output.jsonl | tail -1 | jq .

# 6. Update Mission Control
curl -X PATCH http://localhost:3000/api/tasks/MC-015 \
  -d '{"metadata": {"github_issue": 2, "adw_id": "abc123"}}'

# 7. Manual intervention (if needed)
uv run adw_plan_build_test.py 2  # Execute single issue

# 8. Resume from specific chunk (if stopped)
uv run adw_orchestrator.py --label mvp --start-from 3 --auto-merge
```

### Monitoring Pattern

```python
# Check orchestrator status
tail -f logs/orchestrator_mvp.log

# Check agent outputs
tail -f agents/{adw_id}/sdlc_planner/raw_output.jsonl

# Check GitHub
gh pr list
gh issue list --label mvp --state all

# Check Mission Control
curl http://localhost:3000/api/tasks?assignee=pocket-elon

# Report to Liam via Telegram
send_telegram("""
📊 Mission Control 2.0 Progress

✅ Completed: 3/8 chunks
🔄 In Progress: Chunk 4 (Telegram bot)
⏳ Remaining: 4 chunks

Current: Building Telegram integration
ETA: ~2 hours

GitHub: 3 PRs merged, 1 open
Tests: All passing
""")
```

### Handling Failures

```python
# If orchestrator stops
if chunk_failed:
    # 1. Check logs
    check_logs(adw_id)

    # 2. Check GitHub issue comments
    check_github_comments(issue_number)

    # 3. Analyze error
    error = extract_error_from_logs()

    # 4. Options:
    if simple_fix:
        # Fix manually and restart
        fix_issue()
        resume_orchestrator(chunk_number)
    elif needs_oracle:
        # Use Oracle for research
        solution = call_oracle(error)
        apply_solution(solution)
        resume_orchestrator(chunk_number)
    elif requires_redesign:
        # Escalate to Liam
        report_to_liam(error, suggested_approach)
```

### Parallel Sub-Agent Pattern

For complex chunks, spawn sub-agents:

```python
# Chunk 5: Complete authentication system
# This is large - break into sub-tasks

# Sub-agent 1: Backend (runs in parallel)
subprocess.Popen([
    "claude", "-p",
    "/implement auth-backend",
    "--project", project_path,
    "--output", "agents/abc123/auth_backend/"
])

# Sub-agent 2: Frontend (runs in parallel)
subprocess.Popen([
    "claude", "-p",
    "/implement auth-frontend",
    "--project", project_path,
    "--output", "agents/abc123/auth_frontend/"
])

# Sub-agent 3: Tests (runs in parallel)
subprocess.Popen([
    "claude", "-p",
    "/implement auth-tests",
    "--project", project_path,
    "--output", "agents/abc123/auth_tests/"
])

# Wait for all to complete
wait_for_completion([agent1, agent2, agent3])

# Merge results
merge_agent_outputs()

# Run tests
run_tests()
```

### Best Practices

1. **Always use auto-merge** unless reviewing PRs manually
2. **Monitor first few chunks** closely to catch issues early
3. **Keep Liam updated** with progress every few hours
4. **Log everything** to Mission Control activity log
5. **Link tasks to issues** immediately when creating
6. **Pull main frequently** to avoid conflicts
7. **Escalate early** if stuck (don't waste hours)

---

## Implementation

### Setup Requirements

**System Prerequisites:**
```bash
# 1. GitHub CLI
brew install gh
gh auth login

# 2. Claude Code CLI
# Install from https://docs.anthropic.com/en/docs/claude-code

# 3. Python + uv
curl -LsSf https://astral.sh/uv/install.sh | sh

# 4. Mission Control running
cd ~/clawd/mission-control/app
npm run dev  # localhost:3000
```

**Environment Variables:**
```bash
# ~/.env or ~/clawd/.env
export ANTHROPIC_API_KEY="sk-ant-..."
export GITHUB_PAT="ghp_..."  # Optional if using gh auth
export GITHUB_REPO_URL="https://github.com/owner/repo"
export CLAUDE_CODE_PATH="claude"  # Optional
```

### Directory Structure

```
~/clawd/
├── mission-control/          # Mission Control app
│   ├── context/              # Markdown data files
│   │   ├── tasks/
│   │   ├── vision/
│   │   ├── quarters/
│   │   ├── domains/
│   │   └── projects/
│   └── app/                  # Next.js app
│
├── adws/                     # ADW orchestration scripts
│   ├── adw_decompose.py
│   ├── adw_orchestrator.py
│   ├── adw_plan_build_test.py
│   ├── adw_plan.py
│   ├── adw_build.py
│   ├── adw_test.py
│   └── adw_modules/
│       ├── agent.py
│       ├── workflow_ops.py
│       ├── git_ops.py
│       ├── github.py
│       └── state.py
│
├── specs/                    # Specs and plans
├── agents/                   # Agent outputs (by ADW ID)
├── logs/                     # Orchestrator logs
└── skills/                   # Skills (including developer/)
```

### Creating Your First Workflow

**Step 1: Write a rough outline**

Create `specs/my-feature-outline.md`:
```markdown
# My Feature

Add a search bar to Mission Control.
- Users can search tasks by title or description
- Should work across all status files
- Results show in modal overlay
```

**Step 2: Expand to detailed spec**

```bash
claude -p "/expand_spec specs/my-feature-outline.md"
# Output: specs/my-feature-spec.md
```

**Step 3: Create engineering plan**

```bash
claude -p "/create_plan specs/my-feature-spec.md"
# Output: specs/my-feature-plan.md with Implementation Chunks
```

**Step 4: Decompose into issues**

```bash
cd adws/
uv run adw_decompose.py specs/my-feature-plan.md --label feature-search
# Creates GitHub issues with labels
```

**Step 5: Execute**

```bash
# Option A: Auto-execute all chunks
uv run adw_orchestrator.py --label feature-search --auto-merge

# Option B: Execute chunks manually
uv run adw_plan_build_test.py 1  # Issue #1
uv run adw_plan_build_test.py 2  # Issue #2
```

**Step 6: Monitor**

```bash
# Watch orchestrator
tail -f logs/orchestrator_feature-search.log

# Check GitHub
gh pr list

# Check Mission Control
curl http://localhost:3000/api/tasks
```

### Testing Your Setup

```bash
# 1. Test environment
./adws/test_env.sh

# 2. Test single issue execution
uv run adws/adw_plan_build_test.py 999  # Use a test issue

# 3. Test orchestrator (dry run)
uv run adws/adw_orchestrator.py --label test-mvp --start-from 1

# 4. Test Mission Control API
curl http://localhost:3000/api/tasks
```

---

## Conclusion

This hybrid engineering workflow combines the best of:
- **Human creativity** (natural language specs)
- **Deterministic orchestration** (Python workflow management)
- **Autonomous agents** (Claude Code + Oracle)
- **Quality assurance** (automated testing + retry + escalation)
- **Visibility** (Mission Control + GitHub)

The result: **Ship software at inference speed with confidence.**

---

**Next Steps:**
1. Read the developer skill: `~/clawd/skills/developer/SKILL.md`
2. Study example specs: `~/Desktop/development/agenticEngineeringExample/specs/`
3. Try creating your first spec-to-plan-to-chunks workflow
4. Set up Mission Control integration
5. Start shipping!

**Questions?** Load this document + the developer skill + Oracle when stuck.

---

**Version History:**
- v2.1 (2026-01-30): Added Planning Document System, Context Priming Patterns, rewrote Mission Control Integration (markdown-first)
- v2.0 (2026-01-30): Initial comprehensive workflow documentation
