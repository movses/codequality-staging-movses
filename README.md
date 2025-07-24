# lambda-sast

## Deploy feature branch to staging

1. Goto circle ci https://app.circleci.com/pipelines/github/AikidoSec/lambda-sast
2. Select branch and click Trigger Pipeline button.
3. deploy_any_branch_to_staging will run only when triggered manually.

## Spotbugs expected run duration and memory

    REPORT RequestId: faa0c698-1c58-4bdb-a499-997ece31bb59  Init Duration: 0.22 ms  Duration: 89554.50 ms   Billed Duration: 89555 ms   Memory Size: 3008 MB    Max Memory Used: 3008 MB

## PyTest

    python3 -m pytest src/

## Auto lint code

    black src/
    flake8 src/

## Local run

### Run both functions

    docker compose up

on linux, run as follows:

    docker compose -f docker-compose.yml -f docker-compose.linux.yml up

### Lambda like run

    docker run --env-file .env.sample -p 9000:8080 $(docker build -q .)

### Call

    curl -XPOST "http://localhost:9000/2015-03-31/functions/function/invocations" \
         -d '{"scm_repo_download_url": "https://github.com/denys-potapov/ruby-rails-sample/archive/refs/heads/master.zip", "scm_type": "gitlab", "sys_group_id": 1, "scanners": ["default"]}'

## Local run (spotbugs)

    docker build . -f spotbugs.Dockerfile
    docker run --env-file .env.sample -p 9000:8080 \
        $(docker build -q . -f spotbugs.Dockerfile)

### Call spotbugs

After you can run:

    curl -XPOST "http://localhost:9000/2015-03-31/functions/function/invocations" \
         -d '{"scm_repo_download_url": "https://github.com/find-sec-bugs/find-sec-bugs/archive/refs/heads/master.zip", "scm_type": "gitlab", "sys_group_id": 1, "scanners": ["semgrep-custom-v1"]}'

## Debug sast in VS Code

#### Prerequisites

1. Install the Python Debugger for VS Code.

#### VS Code Launch Configuration

Create `.vscode/launch.json` in your workspace root with the following configuration:

```json
{
    "version": "0.2.0",
    "configurations": [
      {
        "name": "Python: Remote Attach",
        "type": "debugpy",
        "request": "attach",
        "connect": {
          "host": "localhost",
          "port": 5678
        },
        "pathMappings": [
          {
            "localRoot": "${workspaceFolder}/src",
            "remoteRoot": "/var/task"
          }
        ],
        "justMyCode": false,
        "redirectOutput": true
      }
    ]
}
```

#### Debug Workflow

1. **Start the debug container:**
   ```bash
   docker-compose -f docker-compose.debug.yaml up --build
   ```

2. **Invoke the Lambda function (this will pause waiting for debugger):**
   ```bash
    curl -XPOST "http://localhost:9000/2015-03-31/functions/function/invocations" \
            -d '{"scm_repo_download_url": "https://github.com/denys-potapov/ruby-rails-sample/archive/refs/heads/master.zip", "scm_type": "gitlab", "sys_group_id": 1, "scanners": ["code-quality-ai"]}
   ```

3. **Attach VS Code debugger:**
   - Set breakpoints in `src/handler.py` or other source files
   - Press `F5` or go to Run → Start Debugging
   - Select "Python: Remote Attach"
   - The debugger will connect and Lambda execution will continue
   - Your breakpoints will be hit during execution

## Code Quality Scanner Setup

The codequality module uses AI-powered analysis via AWS Bedrock (default) or Anthropic API.

### Configuration

The module automatically tries AWS Bedrock first and falls back to Anthropic API if Bedrock fails.

#### Option 1: AWS Bedrock (default)
- **Via environment variables**: Set AWS credentials in `.env.sample`:
  ```bash
  AWS_ACCESS_KEY_ID=your_access_key
  AWS_SECRET_ACCESS_KEY=your_secret_key
  AWS_REGION=us-east-1
  ```
- **Via AWS credentials file**: The docker-compose.yml mounts `~/.aws` directory automatically

#### Option 2: Anthropic API (fallback)
- Set `ANTHROPIC_API_KEY` in `.env.sample`
- The system will automatically use this if Bedrock is unavailable

### Testing Code Quality Scanner

    curl -XPOST "http://localhost:9000/2015-03-31/functions/function/invocations" \
         -d '{"scm_repo_download_url": "https://github.com/denys-potapov/ruby-rails-sample/archive/refs/heads/master.zip", "scm_type": "gitlab", "sys_group_id": 1, "scanners": ["code-quality-ai"]}'
