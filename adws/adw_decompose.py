#!/usr/bin/env -S uv run
# /// script
# dependencies = ["python-dotenv", "pydantic"]
# ///

"""
ADW Decompose - Break down any implementation plan into GitHub issues

This is a generalized version that works with both MVP plans and Sprint plans.

Usage:
  uv run adws/adw_decompose.py <plan-file> [--label <name>] [--milestone <name>] [--dry-run]

Arguments:
  plan-file     Path to the implementation plan markdown file
  --label       Grouping label for issues (default: auto-detect from plan title)
                Examples: mvp, sprint-001, feature-auth
  --milestone   GitHub milestone to assign issues to
  --dry-run     Preview issues without creating them

Examples:
  uv run adws/adw_decompose.py specs/thumbforge-implementation-plan.md
  uv run adws/adw_decompose.py specs/sprint-001-idea-pipeline-optimization.md --label sprint-001
  uv run adws/adw_decompose.py specs/sprint-001-idea-pipeline-optimization.md --label sprint-001 --dry-run
"""

import sys
import os
import re
import subprocess
from pathlib import Path
from typing import List, Dict, Optional
from dotenv import load_dotenv

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from adws.adw_modules.utils import setup_logger


# Standard type mappings - normalize various type names to standard labels
TYPE_MAPPINGS = {
    # Standard types (pass through)
    "bug": "bug",
    "feature": "feature",
    "chore": "chore",

    # MVP-specific types
    "foundation": "foundation",
    "integration": "integration",
    "polish": "polish",

    # Common variations -> standard
    "bug-fix": "bug",
    "bugfix": "bug",
    "fix": "bug",
    "ux-improvement": "chore",
    "ux-tweak": "chore",
    "styling": "chore",
    "refactor": "chore",
    "enhancement": "feature",
}


def normalize_type(chunk_type: str) -> str:
    """Normalize chunk type to standard label."""
    normalized = chunk_type.lower().strip()
    return TYPE_MAPPINGS.get(normalized, "chore")  # Default to chore


def parse_chunk_from_plan(chunk_text: str, chunk_number: int) -> Dict:
    """Parse a single chunk from the plan."""

    # Extract title
    title_match = re.search(r'^###\s+Chunk\s+\d+:\s+(.+?)$', chunk_text, re.MULTILINE)
    title = title_match.group(1).strip() if title_match else f"Chunk {chunk_number}"

    # Extract time
    time_match = re.search(r'\*\*Time\*\*:\s+(\d+)\s+hours?', chunk_text, re.IGNORECASE)
    estimated_hours = int(time_match.group(1)) if time_match else 4

    # Extract dependencies
    deps_match = re.search(r'\*\*Dependencies\*\*:\s+(.+?)$', chunk_text, re.MULTILINE)
    dependencies = []
    if deps_match:
        dep_text = deps_match.group(1).strip()
        if dep_text.lower() not in ["none", "none (foundation)"]:
            # Extract chunk numbers
            for num_match in re.finditer(r'chunk[- ](\d+)', dep_text, re.IGNORECASE):
                dependencies.append(int(num_match.group(1)))

    # Extract type and normalize it
    type_match = re.search(r'\*\*Type\*\*:\s+([^\n\*]+)', chunk_text, re.IGNORECASE)
    raw_type = type_match.group(1).strip() if type_match else "feature"
    chunk_type = normalize_type(raw_type)

    return {
        "number": chunk_number,
        "title": title,
        "estimated_hours": estimated_hours,
        "dependencies": dependencies,
        "type": chunk_type,
        "content": chunk_text
    }


def parse_plan_file(plan_path: str) -> Dict:
    """Parse implementation plan file (works with MVP and Sprint plans)."""

    with open(plan_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Try multiple header patterns
    # Pattern 1: "# MVP Implementation Plan: ProjectName"
    # Pattern 2: "# Implementation Plan: ProjectName (Sprint-XXX)"
    # Pattern 3: "# Sprint Plan: ProjectName"
    project_match = re.search(
        r'^#\s+(?:MVP\s+)?(?:Sprint\s+)?Implementation Plan:\s+(.+?)$|^#\s+Sprint Plan:\s+(.+?)$',
        content,
        re.MULTILINE
    )

    if project_match:
        project_name = (project_match.group(1) or project_match.group(2)).strip()
    else:
        # Fallback: use first H1
        h1_match = re.search(r'^#\s+(.+?)$', content, re.MULTILINE)
        project_name = h1_match.group(1).strip() if h1_match else "Unknown Project"

    # Detect plan type for default label
    plan_type = "mvp"  # default
    if "sprint" in project_name.lower() or "sprint plan" in content.lower()[:500]:
        # Try to extract sprint number
        sprint_match = re.search(r'sprint[- ]?(\d+)', project_name, re.IGNORECASE)
        if sprint_match:
            plan_type = f"sprint-{sprint_match.group(1).zfill(3)}"
        else:
            plan_type = "sprint"

    # Find Implementation Chunks section
    # Look for the section start
    chunks_start_match = re.search(r'^##\s+Implementation Chunks\s*$', content, re.MULTILINE)
    if not chunks_start_match:
        raise ValueError("Could not find '## Implementation Chunks' section in plan file")

    chunks_start = chunks_start_match.end()

    # Find the next ## section (or end of file)
    next_section_match = re.search(r'^##\s+(?!#)', content[chunks_start:], re.MULTILINE)
    if next_section_match:
        chunks_section = content[chunks_start:chunks_start + next_section_match.start()]
    else:
        chunks_section = content[chunks_start:]

    # Split by chunk headers
    chunk_pattern = r'^###\s+Chunk\s+(\d+):'
    chunk_matches = list(re.finditer(chunk_pattern, chunks_section, re.MULTILINE))

    if not chunk_matches:
        raise ValueError("No chunks found in Implementation Chunks section")

    chunks = []
    for i, match in enumerate(chunk_matches):
        chunk_number = int(match.group(1))
        start = match.start()
        end = chunk_matches[i + 1].start() if i + 1 < len(chunk_matches) else len(chunks_section)
        chunk_text = chunks_section[start:end]

        chunk = parse_chunk_from_plan(chunk_text, chunk_number)
        chunks.append(chunk)

    return {
        "project_name": project_name,
        "plan_type": plan_type,
        "chunks": chunks
    }


def ensure_label_exists(label: str, color: str = "C5DEF5", description: str = "") -> bool:
    """Ensure a GitHub label exists, create if not."""
    env = os.environ.copy()
    if os.getenv("GITHUB_PAT"):
        env["GH_TOKEN"] = os.getenv("GITHUB_PAT")

    # Check if label exists
    cmd = ["gh", "label", "list", "--search", label]
    result = subprocess.run(cmd, capture_output=True, text=True, env=env)

    if label in result.stdout:
        return True

    # Create label
    cmd = ["gh", "label", "create", label, "--color", color]
    if description:
        cmd.extend(["--description", description])

    result = subprocess.run(cmd, capture_output=True, text=True, env=env)
    return result.returncode == 0


def create_github_issue(
    chunk: Dict,
    project_name: str,
    grouping_label: str,
    milestone: Optional[str] = None,
    dry_run: bool = False
) -> Optional[str]:
    """Create a GitHub issue for a chunk."""

    # Build issue title with appropriate prefix
    prefix = grouping_label.upper() if len(grouping_label) <= 10 else grouping_label.title()
    title = f"[{prefix}] Chunk {chunk['number']}: {chunk['title']}"

    # Build issue body
    body_lines = [
        f"## 📋 Chunk {chunk['number']} - {chunk['title']}",
        "",
        f"**Project**: {project_name}",
        f"**Estimated Time**: {chunk['estimated_hours']} hours",
        f"**Type**: {chunk['type']}",
        ""
    ]

    if chunk['dependencies']:
        deps_str = ", ".join([f"chunk-{d}" for d in chunk['dependencies']])
        body_lines.append(f"**Dependencies**: {deps_str}")
    else:
        body_lines.append("**Dependencies**: None (foundation)")

    body_lines.extend([
        "",
        "---",
        "",
        chunk['content'],
        "",
        "---",
        "",
        "## 🤖 ADW Execution",
        "",
        "To execute this chunk:",
        "```",
        "/adw_plan_build_test",
        "```"
    ])

    body = "\n".join(body_lines)

    # Build labels: grouping label + chunk number + type
    labels = [grouping_label, f"chunk-{chunk['number']}", chunk['type']]

    if dry_run:
        print(f"\n{'='*80}")
        print(f"Would create: {title}")
        print(f"Labels: {', '.join(labels)}")
        if milestone:
            print(f"Milestone: {milestone}")
        print(f"{'='*80}\n")
        return None

    # Create issue with gh CLI
    cmd = ["gh", "issue", "create", "--title", title, "--body", body]

    for label in labels:
        cmd.extend(["--label", label])

    if milestone:
        cmd.extend(["--milestone", milestone])

    # Set up environment
    env = os.environ.copy()
    if os.getenv("GITHUB_PAT"):
        env["GH_TOKEN"] = os.getenv("GITHUB_PAT")

    try:
        result = subprocess.run(cmd, capture_output=True, text=True, env=env, check=True)
        issue_url = result.stdout.strip()
        return issue_url
    except subprocess.CalledProcessError as e:
        print(f"Error creating issue: {e.stderr}")
        return None


def main():
    """Main entry point."""
    load_dotenv()

    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    plan_file = sys.argv[1]
    grouping_label = None  # Will auto-detect
    milestone = None
    dry_run = False

    # Parse flags
    i = 2
    while i < len(sys.argv):
        if sys.argv[i] == "--label" and i + 1 < len(sys.argv):
            grouping_label = sys.argv[i + 1]
            i += 2
        elif sys.argv[i] == "--milestone" and i + 1 < len(sys.argv):
            milestone = sys.argv[i + 1]
            i += 2
        elif sys.argv[i] == "--dry-run":
            dry_run = True
            i += 1
        else:
            i += 1

    if not os.path.exists(plan_file):
        print(f"Error: Plan file not found: {plan_file}")
        sys.exit(1)

    logger = setup_logger("decompose", "decompose")
    logger.info(f"Parsing plan: {plan_file}")

    # Parse plan
    try:
        plan = parse_plan_file(plan_file)
        logger.info(f"Found {len(plan['chunks'])} chunks for {plan['project_name']}")
    except Exception as e:
        logger.error(f"Failed to parse plan: {e}")
        print(f"Error: {e}")
        sys.exit(1)

    # Use auto-detected plan type if no label specified
    if not grouping_label:
        grouping_label = plan['plan_type']
        print(f"Auto-detected plan type: {grouping_label}")

    # Summary
    print(f"\n{'='*80}")
    print(f"📋 PLAN DECOMPOSITION")
    print(f"{'='*80}")
    print(f"   Project: {plan['project_name']}")
    print(f"   Chunks: {len(plan['chunks'])}")
    print(f"   Grouping Label: {grouping_label}")
    if milestone:
        print(f"   Milestone: {milestone}")
    print()

    # Ensure labels exist (unless dry run)
    if not dry_run:
        print("🏷️  Ensuring labels exist...")

        # Create grouping label
        ensure_label_exists(grouping_label, "0E8A16", f"{plan['project_name']} chunks")

        # Create chunk labels
        for chunk in plan['chunks']:
            ensure_label_exists(f"chunk-{chunk['number']}", "C5DEF5", f"Chunk {chunk['number']}")

        print("   ✅ Labels ready")
        print()

    # Create issues
    if dry_run:
        print(f"🔍 DRY RUN - No issues will be created\n")
    else:
        print(f"📝 Creating {len(plan['chunks'])} GitHub issues...\n")

    created_issues = []
    for chunk in plan['chunks']:
        logger.info(f"Processing Chunk {chunk['number']}: {chunk['title']}")

        issue_url = create_github_issue(chunk, plan['project_name'], grouping_label, milestone, dry_run)

        if issue_url:
            created_issues.append(issue_url)
            print(f"  ✅ Created: {issue_url}")
        elif not dry_run:
            print(f"  ❌ Failed to create issue for Chunk {chunk['number']}")

    # Summary
    print(f"\n{'='*80}")
    print("SUMMARY")
    print(f"{'='*80}")
    print(f"Project: {plan['project_name']}")
    print(f"Total Chunks: {len(plan['chunks'])}")
    print(f"Grouping Label: {grouping_label}")
    if not dry_run:
        print(f"Issues Created: {len(created_issues)}")
    print()
    print("Next steps:")
    print(f"  1. Review issues: gh issue list --label {grouping_label}")
    print(f"  2. Run orchestrator: uv run adws/adw_orchestrator.py --label {grouping_label} --auto-merge")


if __name__ == "__main__":
    main()
