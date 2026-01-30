#!/bin/bash
set -e

echo "🚀 ADW Project Setup"
echo ""

read -p "Project name: " PROJECT_NAME
read -p "Project type (CLI/Web/API/Desktop): " PROJECT_TYPE
read -p "Tech stack: " TECH_STACK
read -p "Description: " PROJECT_DESCRIPTION
read -p "GitHub username: " GITHUB_USERNAME

echo ""
echo "Customizing project..."

find . -type f \( -name "*.md" -o -name "*.json" -o -name ".env.example" \) -exec sed -i '' \
  -e "s/{{PROJECT_NAME}}/$PROJECT_NAME/g" \
  -e "s/{{PROJECT_TYPE}}/$PROJECT_TYPE/g" \
  -e "s/{{TECH_STACK}}/$TECH_STACK/g" \
  -e "s/{{PROJECT_DESCRIPTION}}/$PROJECT_DESCRIPTION/g" \
  -e "s/{{GITHUB_USERNAME}}/$GITHUB_USERNAME/g" \
  {} \;

echo "✓ Replaced placeholders"

if [ ! -d .git ]; then
    git init
    git add .
    git commit -m "chore: initial project setup from template"
    echo "✓ Initialized git"
fi

read -p "Create GitHub repo? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    read -p "Private? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        gh repo create "$PROJECT_NAME" --private --source=. --push
    else
        gh repo create "$PROJECT_NAME" --public --source=. --push
    fi
    echo "✓ Created GitHub repo"
fi

cp .env.example .env
echo "✓ Created .env"

echo ""
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Edit .env with API keys"
echo "2. Update AGENTS.md"
echo "3. Create specs/mvp-spec.md"
echo "4. Generate plan: claude -p \"/expand_spec_to_plan \$(cat specs/mvp-spec.md)\""
echo "5. Start: cd adws && uv run adw_orchestrator.py --label mvp"
