# Install & Prime

## Pre-check
- Verify that `.env` exists in the project root. If it doesn't exist, stop and instruct the user to create it based on `.env.sample` before running /install.

## Read and Execute
.claude/commands/prime.md

## Run
- Remove the existing git remote: `git remote remove origin`
- Initialize a new git repository: `git init`
- Install FE and BE dependencies
- Run `./scripts/copy_dot_env.sh` to copy the root .env file to app/server/.env
- Run `./scripts/reset_db.sh` to setup the database from the backup.db file
- On a background process, run `./scripts/start.sh` with 'nohup' or a 'subshell' to start the server so you don't get stuck

## Report
- Output the work you've just done in a concise bullet point list.
- Mention the url of the frontend application we can visit based on `scripts/start.sh`
- Mention: 'To setup your AFK Agent, be sure to update the remote repo url and push to a new repo so you have access to git issues and git prs:
  ```
  git remote add origin <your-new-repo-url>
  git push -u origin main
  ```'