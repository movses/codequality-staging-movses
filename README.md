# lambda-sast

## Deploy feature branch to staging 

1. Goto circle ci https://app.circleci.com/pipelines/github/AikidoSec/lambda-sast
2. Select branch and click Trigger Pipeline button. 
3. deploy_any_branch_to_staging will run only when triggered manually. 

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
         -d '{"scm_repo_download_url": "https://github.com/denys-potapov/ruby-rails-sample/archive/refs/heads/master.zip", "scm_type": "gitlab", "sys_group_id": 1}'
