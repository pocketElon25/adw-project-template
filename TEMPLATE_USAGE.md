# ADW Project Template - Usage Guide

## Quick Start

```bash
# Clone template
git clone [template-url] my-new-project
cd my-new-project

# Run setup
./setup.sh

# Create spec
# Edit specs/mvp-spec.md

# Generate plan
claude -p "/expand_spec_to_plan $(cat specs/mvp-spec.md)"

# Decompose
cd adws
uv run adw_decompose.py ../specs/mvp-plan.md --label mvp

# Execute
uv run adw_orchestrator.py --label mvp --auto-merge
```

## Documentation

- `HYBRID_ENGINEERING_WORKFLOW.md` - System architecture
- `COMPLETE_WORKFLOW_CHAIN.md` - End-to-end workflow
- `POCKETELON_QUICK_START.md` - Quick reference
- `adws/README.md` - ADW system guide

## Customization

After setup.sh:
- Update `AGENTS.md` with project specifics
- Document architecture in `docs/ARCHITECTURE.md`
- Add application code in `app/`
