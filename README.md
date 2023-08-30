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

### Lambda like run

    docker run --env-file .env.sample -p 9000:8080 $(docker build -q .)

### Call

    curl -XPOST "http://localhost:9000/2015-03-31/functions/function/invocations" \
         -d '{"scm_repo_download_url": "https://github.com/denys-potapov/ruby-rails-sample/archive/refs/heads/master.zip", "scm_type": "gitlab", "sys_group_id": 1, "scanners": ["default"]}'

Javascript sample repo:

    curl -XPOST "http://localhost:9000/2015-03-31/functions/function/invocations" \
         -d '{"scm_repo_download_url": "https://github.com/denys-potapov/node-express-realworld-example-app/archive/refs/heads/master.zip", "scm_type": "gitlab", "sys_group_id": 1, "scanners": ["default"]}'

## Local run (spotbugs)

    docker build . -f spotbugs.Dockerfile
    docker run --env-file .env.sample -p 9000:8080 \
         --entrypoint /usr/local/bin/aws-lambda-rie \
         $(docker build -q . -f spotbugs.Dockerfile) \
         /usr/bin/python -m awslambdaric handler.handler

### Call spotbugs

Next is required to run lambda localy (add it to sepatare docker)

    # https://stackoverflow.com/questions/71127088/facing-issue-keyerror-aws-lambda-runtime-api
    # Building the runtime interface emulator into an image
    RUN curl -Lo /usr/local/bin/aws-lambda-rie \
    https://github.com/aws/aws-lambda-runtime-interface-emulator/releases/latest/download/aws-lambda-rie \
    && chmod +x /usr/local/bin/aws-lambda-rie

After you can run:

    curl -XPOST "http://localhost:9000/2015-03-31/functions/function/invocations" \
         -d '{"scm_repo_download_url": "https://github.com/find-sec-bugs/find-sec-bugs/archive/refs/heads/master.zip", "scm_type": "gitlab", "sys_group_id": 1, "scanners": ["spotbugs"]}'
