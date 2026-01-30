# Application Validation Test Suite

Execute comprehensive validation tests for the ThumbForge application, returning results in a standardized JSON format for automated processing.

## Purpose

Proactively identify and fix issues in the application before they impact users or developers. By running this comprehensive test suite, you can:
- Detect syntax errors, type mismatches, and import failures
- Identify broken tests or issues
- Verify build processes and dependencies
- Ensure the application is in a healthy state

## Variables

TEST_COMMAND_TIMEOUT: 5 minutes

## Important: Project Structure

This is a monorepo with the following structure:
- **Root**: Contains `adws/` (ADW automation), `specs/`, `scripts/`, `.claude/`
- **App**: The Next.js + Convex application is in the `app/` subdirectory

**Environment Variables Available**:
- `$PROJECT_ROOT` - The project root directory (e.g., `/Users/.../tac-5`)
- `$APP_DIR` - The app directory (e.g., `/Users/.../tac-5/app`)

**CRITICAL**: Before running any test:
1. Check if `$APP_DIR` environment variable is set
2. If set, use `cd $APP_DIR` to navigate to the app directory
3. If not set, fall back to `cd app` from the project root

## Instructions

- **FIRST**: Use the `$APP_DIR` environment variable if available, otherwise navigate to the `app/` subdirectory
- Execute each test in the sequence provided below
- Capture the result (passed/failed) and any error messages
- IMPORTANT: Return ONLY the JSON array with test results
  - IMPORTANT: Do not include any additional text, explanations, or markdown formatting
  - We'll immediately run JSON.parse() on the output, so make sure it's valid JSON
- If a test passes, omit the error field
- If a test fails, include the error message in the error field
- Execute all tests even if some fail
- Error Handling:
  - If a command returns non-zero exit code, mark as failed and immediately stop processing tests
  - Capture stderr output for error field
  - Timeout commands after `TEST_COMMAND_TIMEOUT`
  - IMPORTANT: If a test fails, stop processing tests and return the results thus far
- All commands should use the `app/` subdirectory path

## Test Execution Sequence

### Frontend Tests (Next.js + Convex)

1. **TypeScript Type Check**
   - Preparation Command: Verify app directory exists: `ls -la ${APP_DIR:-app}/`
   - Command: `cd ${APP_DIR:-app} && pnpm tsc --noEmit`
   - test_name: "typescript_check"
   - test_purpose: "Validates TypeScript type correctness without generating output files, catching type errors, missing imports, and incorrect function signatures"

2. **ESLint Check**
   - Preparation Command: None
   - Command: `cd ${APP_DIR:-app} && pnpm lint`
   - test_name: "eslint_check"
   - test_purpose: "Validates code quality, identifies unused imports, style violations, and potential bugs"

3. **Next.js Build**
   - Preparation Command: None
   - Command: `cd ${APP_DIR:-app} && pnpm build`
   - test_name: "nextjs_build"
   - test_purpose: "Validates the complete Next.js build process including bundling, asset optimization, and production compilation"

### Convex Tests

4. **Convex Type Check**
   - Preparation Command: None
   - Command: `cd ${APP_DIR:-app} && npx convex typecheck`
   - test_name: "convex_typecheck"
   - test_purpose: "Validates Convex schema and function types"

## Report

- IMPORTANT: Return results exclusively as a JSON array based on the `Output Structure` section below.
- Sort the JSON array with failed tests (passed: false) at the top
- Include all tests in the output, both passed and failed
- The execution_command field should contain the exact command that can be run to reproduce the test
- This allows subsequent agents to quickly identify and resolve errors

### Output Structure

```json
[
  {
    "test_name": "string",
    "passed": boolean,
    "execution_command": "string",
    "test_purpose": "string",
    "error": "optional string"
  },
  ...
]
```

### Example Output

```json
[
  {
    "test_name": "nextjs_build",
    "passed": false,
    "execution_command": "cd app && pnpm build",
    "test_purpose": "Validates the complete Next.js build process including bundling, asset optimization, and production compilation",
    "error": "TS2345: Argument of type 'string' is not assignable to parameter of type 'number'"
  },
  {
    "test_name": "typescript_check",
    "passed": true,
    "execution_command": "cd app && pnpm tsc --noEmit",
    "test_purpose": "Validates TypeScript type correctness without generating output files"
  }
]
```
