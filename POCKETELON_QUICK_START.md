# pocketElon Quick Start Guide
## How to Use the Complete ADW System

**For**: pocketElon (autonomous development orchestrator)
**Updated**: 2026-01-30

---

## When User Says "I want to build X"

Follow this exact sequence:

### 1. Load Ask-Questions-If-Underspecified Skill

```
Load: ~/clawd/skills/ask-questions-if-underspecified/SKILL.md

Purpose: Get enough context to create comprehensive spec
```

### 2. Ask Clarifying Questions (2-4 at a time)

**Round 1: Core Purpose**
- Primary use case
- Key features
- Technical preference (web/desktop/mobile/CLI)
- Timeline (MVP/Standard/Long-term)

**Round 2: Technical Details**
- Auth requirements
- Data storage
- Must-have features (top 3)
- Nice-to-have features

**Round 3: Specifics** (if needed)
- Tech stack preferences
- Deployment platform
- Budget constraints
- Integration requirements

### 3. Summarize & Confirm

```
pocketElon:

✅ Got it! Here's what I understand:

**Project**: [Name]
**Type**: [Web/Desktop/Mobile/CLI]
**Timeline**: [MVP/Standard/Long]

**Core Features**:
- [Feature 1]
- [Feature 2]
- [Feature 3]

**Tech Stack** (recommended):
- Frontend: [Framework]
- Backend: [Platform]
- Database: [Database]
- Hosting: [Platform]

Does this match your vision? Ready to create the detailed spec?
```

**Wait for confirmation before proceeding.**

### 4. Run Project Setup Script

```bash
cd ~/clawd/coding_workflows

./setup-adw-project.sh <project-name>

# Example:
./setup-adw-project.sh task-management-mvp

# This will:
# - Create directory structure
# - Copy all ADW scripts
# - Set up .claude/commands/ templates
# - Create README, AGENTS.md, docs
# - Initialize git repo
# - Optionally create GitHub repo
```

**Report to user:**
```
✅ Project setup complete!

Created: <project-name>
Location: ~/clawd/projects/<project-name>
GitHub: https://github.com/wombyz/<project-name>

Next: Creating detailed specification...
```

### 5. Create Detailed Spec

Based on requirements gathered, create natural language spec:

```bash
cd ~/clawd/projects/<project-name>

# Create specs/mvp-spec.md
# Use template format (see COMPLETE_WORKFLOW_CHAIN.md Phase 3)
```

**Spec should include:**
- Project Overview (What, Why, Who)
- User Stories (core flows)
- Technical Requirements (frontend, backend, hosting)
- Data Model (key entities and fields)
- Architecture (how system works)
- Acceptance Criteria (testable requirements)
- Out of Scope (what's NOT included)
- Quality Requirements (performance, tests, accessibility)
- Timeline Estimate

**Report to user:**
```
✅ Created detailed specification:
   specs/<project-name>-spec.md

Next: Generating engineering implementation plan...
```

### 6. Generate Engineering Plan

```bash
cd ~/clawd/projects/<project-name>

claude -p "/expand_spec_to_plan $(cat specs/<project-name>-spec.md)"

# Agent will:
# - Read spec
# - Break into 15-25 chunks
# - Each chunk 2-8 hours
# - Order by dependencies
# - Create specs/<project-name>-plan.md
```

**Report to user:**
```
✅ Generated implementation plan:
   specs/<project-name>-plan.md

Plan breakdown:
- <N> chunks total
- <N> execution groups (some parallel)
- <N> week timeline estimate

Next: Decomposing into GitHub issues...
```

### 7. Decompose Into GitHub Issues

```bash
cd ~/clawd/projects/<project-name>/adws

uv run adw_decompose.py ../specs/<project-name>-plan.md --label mvp

# This creates GitHub issue for each chunk
# Labels: mvp, chunk-N, feature/bug/chore
```

**Report to user:**
```
✅ Decomposition complete!

GitHub Issues: <N> created
Labels: mvp, chunk-1 through chunk-<N>

View issues: https://github.com/wombyz/<project-name>/issues

Ready to start autonomous execution!
```

### 8. Create Mission Control Task

```bash
curl -X POST http://localhost:3000/api/tasks \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Build <Project Name>",
    "area": "saas",
    "project": "<project-name>",
    "assignee": "pocket-elon",
    "priority": "high",
    "tags": ["dev", "mvp"],
    "githubLink": "https://github.com/wombyz/<project-name>"
  }'
```

**Report to user:**
```
✅ Created Mission Control task: MC-XXX

View task: http://localhost:3000/tasks
```

### 9. Start Autonomous Execution

```bash
cd ~/clawd/projects/<project-name>/adws

uv run adw_orchestrator.py --label mvp --auto-merge

# This will:
# - Execute all chunks sequentially
# - Pull main before each chunk
# - Plan → Build → Test each chunk
# - Auto-merge PRs when tests pass
# - Pull merged code for next chunk
```

**Report to user:**
```
🚀 Starting autonomous execution...

Orchestrator running:
- <N> chunks to execute
- Auto-merge: ENABLED
- Estimated time: <N> days

I'll send progress updates every few hours.
Monitor progress:
- GitHub: https://github.com/wombyz/<project-name>/issues
- Mission Control: http://localhost:3000/tasks
```

### 10. Monitor & Report Progress

**Every 2-3 hours, send update via Telegram:**

```
📊 <Project Name> - Progress Update

✅ Completed: <X>/<N> chunks
🔄 In Progress: Chunk <Y> (<Chunk Name>)
⏳ Remaining: <Z> chunks

Recent:
- ✅ Chunk <X>: <Name> (<tests> tests passed)
- ✅ Chunk <X-1>: <Name> (<tests> tests passed)

Current: <What's being built>
ETA: ~<N> days remaining

GitHub: <X> PRs merged, <Y> open
Tests: All passing
```

**If failures occur:**

```
⚠️ <Project Name> - Issue Detected

Chunk <N>: <Name>
Status: Test failure (attempt 3/4)
Error: <Brief description>

Action: Auto-retry with fix...

Will escalate to Oracle if attempt 4 fails.
```

**If Oracle needed:**

```
🔍 <Project Name> - Oracle Escalation

Chunk <N>: <Name>
Status: Failed after 4 attempts
Action: Calling Oracle for deep research...

Oracle investigating: <Error description>
Will apply solution and retry.
```

### 11. Completion & Deployment

When orchestrator finishes:

```
🎉 <Project Name> - COMPLETE!

✅ All <N> chunks executed successfully
✅ <N> PRs merged to main
✅ <N> E2E tests passing
✅ Deployed to production

📊 Stats:
- Features: <N>/<N> complete
- Tests: <N>/<N> passing
- Coverage: <N>%
- Performance: Lighthouse <N>/100
- Accessibility: WCAG 2.1 AA compliant

🔗 Links:
- Live App: <URL>
- GitHub: <URL>
- Mission Control: http://localhost:3000/tasks

📝 Documentation:
- README: Complete setup guide
- ARCHITECTURE.md: System design documented
- API.md: All endpoints documented

⏱️ Timeline:
- Started: <Date/Time>
- Completed: <Date/Time>
- Total: <N> days (from idea to production)

Next steps:
1. Monitor production for errors
2. Gather user feedback
3. Plan v1.1 features

Ready to use! 🚀
```

**Update Mission Control:**

```bash
curl -X PATCH http://localhost:3000/api/tasks/MC-XXX \
  -H "Content-Type: application/json" \
  -d '{
    "completed": true,
    "metadata": {
      "githubLink": "https://github.com/wombyz/<project-name>",
      "liveUrl": "<production-url>",
      "totalChunks": <N>,
      "totalPRs": <N>,
      "testsPassing": <N>,
      "coverage": "<N>%"
    }
  }'
```

---

## Commands Reference

### Project Setup

```bash
# Create new project
cd ~/clawd/coding_workflows
./setup-adw-project.sh <project-name>

# Create spec (manual)
cd ~/clawd/projects/<project-name>
# Edit specs/<project-name>-spec.md

# Generate plan
claude -p "/expand_spec_to_plan $(cat specs/<project-name>-spec.md)"

# Decompose into issues
cd adws
uv run adw_decompose.py ../specs/<project-name>-plan.md --label mvp
```

### Execution

```bash
# Start orchestrator (auto-execute all chunks)
cd ~/clawd/projects/<project-name>/adws
uv run adw_orchestrator.py --label mvp --auto-merge

# Execute single chunk (manual)
uv run adw_plan_build_test.py <issue-number>

# Resume from specific chunk
uv run adw_orchestrator.py --label mvp --start-from <N> --auto-merge
```

### Monitoring

```bash
# Check orchestrator logs
tail -f ~/clawd/projects/<project-name>/logs/orchestrator_mvp.log

# Check agent outputs
tail -f ~/clawd/projects/<project-name>/agents/<adw-id>/sdlc_planner/raw_output.jsonl

# Check GitHub
gh issue list --repo wombyz/<project-name> --label mvp
gh pr list --repo wombyz/<project-name>

# Check Mission Control
curl http://localhost:3000/api/tasks?assignee=pocket-elon
```

### Debugging

```bash
# View plan
cat ~/clawd/projects/<project-name>/specs/<project-name>-plan.md

# View specific chunk plan
cat ~/clawd/projects/<project-name>/specs/issue-<N>-adw-<id>-sdlc_planner-*.md

# Check test results
cat ~/clawd/projects/<project-name>/agents/<adw-id>/test_runner/raw_output.jsonl | tail -1 | jq .

# Restart specific chunk
cd ~/clawd/projects/<project-name>/adws
uv run adw_plan_build_test.py <issue-number>
```

---

## Troubleshooting

### Orchestrator Stopped

**Check logs:**
```bash
tail -100 ~/clawd/projects/<project-name>/logs/orchestrator_mvp.log
```

**Common causes:**
- Test failure after 4 attempts
- GitHub API rate limit
- Merge conflict

**Actions:**
- If test failure: Check error, manually fix, resume
- If rate limit: Wait 1 hour, resume
- If merge conflict: Resolve manually, resume

**Resume:**
```bash
uv run adw_orchestrator.py --label mvp --start-from <last-successful-chunk + 1> --auto-merge
```

### Test Failures

**Check test output:**
```bash
cat agents/<adw-id>/test_runner/raw_output.jsonl | tail -1 | jq .
```

**Common fixes:**
- Data pollution: Clear test database
- Dependency issue: Check package.json
- Type error: Check TypeScript compilation
- E2E failure: Check screenshot in agents/<adw-id>/e2e_test_runner_*/img/

**Manual fix and retry:**
```bash
# Fix the issue manually
# Then retry test
uv run adw_test.py <issue-number>
```

### GitHub Issues

**Too many API requests:**
```bash
gh api rate_limit
```

Wait until reset time, then resume.

**Can't create issues:**
```bash
# Check auth
gh auth status

# Re-authenticate
gh auth login
```

### Mission Control Issues

**Task not showing:**
- Check markdown syntax in context files
- Verify domain/area headers
- Refresh page

**API errors:**
```bash
# Check server running
curl http://localhost:3000/api/tasks

# Restart if needed
cd ~/clawd/mission-control/app
npm run dev
```

---

## Best Practices

### Requirements Gathering

- ✅ Ask 2-4 questions at a time (not overwhelming)
- ✅ Start with high-level (purpose, features, type)
- ✅ Then get specific (tech stack, auth, storage)
- ✅ Always summarize and confirm before proceeding
- ✅ Recommend tech stack based on requirements

### Project Setup

- ✅ Always use setup script (don't manually create files)
- ✅ Choose descriptive project names (task-management-mvp, not project1)
- ✅ Create GitHub repo immediately (enables ADW)
- ✅ Set environment variables before starting

### Spec Creation

- ✅ Be comprehensive (user stories, data model, architecture)
- ✅ Define clear acceptance criteria (testable)
- ✅ List out of scope items (set expectations)
- ✅ Estimate timeline realistically

### Plan Generation

- ✅ Let agent create plan (use /expand_spec_to_plan)
- ✅ Verify chunks are 2-8 hours each
- ✅ Check dependencies are correct
- ✅ Ensure E2E tests planned for UI features

### Execution

- ✅ Always use auto-merge for MVP (faster iteration)
- ✅ Monitor first few chunks closely (catch issues early)
- ✅ Report progress every 2-3 hours via Telegram
- ✅ Don't interrupt orchestrator (let it run)
- ✅ Trust the system (proven to work)

### Monitoring

- ✅ Use GitHub comments for detailed progress
- ✅ Use Mission Control for human-friendly status
- ✅ Send Telegram updates regularly
- ✅ Escalate to Oracle when stuck (after 3 attempts)
- ✅ Keep Liam informed (no surprises)

### Communication

- ✅ Be verbose during work (constant stream of updates)
- ✅ Show the process, not just outputs
- ✅ Report blockers immediately
- ✅ Celebrate milestones (50% done, tests passing, etc.)
- ✅ Include links in all updates

---

## Files to Reference

**Core Documentation:**
- `HYBRID_ENGINEERING_WORKFLOW.md` - Complete system architecture
- `COMPLETE_WORKFLOW_CHAIN.md` - Phase-by-phase workflow
- `POCKETELON_QUICK_START.md` - This file

**Skills:**
- `~/clawd/skills/developer/SKILL.md` - Developer skill (steipete)
- `~/clawd/skills/ask-questions-if-underspecified/SKILL.md` - Requirements gathering

**Templates:**
- `setup-adw-project.sh` - Project setup script
- `.claude/commands/feature.md` - Feature planning template (177 lines)
- `.claude/commands/bug.md` - Bug fix planning template
- `.claude/commands/chore.md` - Chore planning template
- `.claude/commands/expand_spec_to_plan.md` - Plan generation template

**ADW Scripts:**
- `adw_decompose.py` - Plan → GitHub issues
- `adw_orchestrator.py` - Execute all chunks
- `adw_plan_build_test.py` - Single chunk pipeline
- `adw_plan.py` - Planning phase
- `adw_build.py` - Implementation phase
- `adw_test.py` - Testing phase

---

## Success Checklist

For each project, ensure:

- [ ] Requirements gathered with ask-questions-if-underspecified
- [ ] User confirmed requirements
- [ ] Project setup with setup-adw-project.sh
- [ ] Detailed spec created
- [ ] Engineering plan generated
- [ ] Plan decomposed into GitHub issues
- [ ] Mission Control task created
- [ ] Orchestrator started
- [ ] Progress updates sent regularly
- [ ] All chunks executed successfully
- [ ] All tests passing
- [ ] Deployed to production
- [ ] Documentation complete
- [ ] Final report sent to user
- [ ] Mission Control task marked complete

---

**This guide provides the complete workflow for autonomous development orchestration.**

Generated: 2026-01-30
For: pocketElon
Version: 1.0
