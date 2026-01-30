# {{PROJECT_NAME}}

{{PROJECT_DESCRIPTION}}

## Quick Start

### Prerequisites
- Node.js 18+
- Python 3.10+
- GitHub CLI, Claude Code CLI, uv

### Setup
```bash
cd app && npm install
cp .env.example .env
npm run dev
```

### ADW Workflow
```bash
# Process issue
cd adws && uv run adw_plan_build_test.py 123

# Run orchestrator
uv run adw_orchestrator.py --label mvp --auto-merge
```

## Documentation
- [AGENTS.md](AGENTS.md) - AI instructions
- [HYBRID_ENGINEERING_WORKFLOW.md](HYBRID_ENGINEERING_WORKFLOW.md) - System architecture
- [COMPLETE_WORKFLOW_CHAIN.md](COMPLETE_WORKFLOW_CHAIN.md) - Full workflow
- [POCKETELON_QUICK_START.md](POCKETELON_QUICK_START.md) - Quick reference
