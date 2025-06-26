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
