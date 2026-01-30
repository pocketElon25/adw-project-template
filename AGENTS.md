# AGENTS.md - Project Instructions for AI

## Project Overview

**Name**: {{PROJECT_NAME}}
**Type**: {{PROJECT_TYPE}}
**Tech Stack**: {{TECH_STACK}}
**Purpose**: {{PROJECT_PURPOSE}}

## Development Workflow

This project uses the ADW (Autonomous Development Workflow) system.

### Planning Templates
- `/feature` - New features
- `/bug` - Bug fixes
- `/chore` - Maintenance

### Requirements
1. Research codebase before planning
2. Use structured templates
3. Plan E2E tests for UI features
4. Keep files < 300 lines
5. Write tests in same context

## Architecture

{{ARCHITECTURE_DESCRIPTION}}

## Validation Commands

```bash
cd app && npx tsc --noEmit
cd app && npm run lint
cd app && npm run build
cd app && npm test
```

See `.claude/commands/` for detailed planning templates.
