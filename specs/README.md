# Specifications

Create your project spec here:

1. Create `mvp-spec.md` with project description
2. Generate plan: `claude -p "/expand_spec_to_plan $(cat mvp-spec.md)"`
3. Decompose: `cd adws && uv run adw_decompose.py ../specs/mvp-plan.md --label mvp`

See COMPLETE_WORKFLOW_CHAIN.md for spec template.
