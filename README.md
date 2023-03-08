# lambda-sast

## PyTest

    python3 -m pytest src/

## Local run

### Batch like

    docker run --env-file .env.sample $(docker build -q .) \
        --git_url "https://github.com/heroku/ruby-rails-sample" \
        --repo_id 0 \
        --sys_group_id 1 \
        --scan_id local_run \
        --langs js

### Lambda wraper

    docker run -p 9000:8080 $(docker build -q .)
    curl -XPOST "http://localhost:9000/2015-03-31/functions/function/invocations" \
         -d '{"git": "https://github.com/returntocorp/semgrep-flask-demo"}'
    curl -XPOST "http://localhost:9000/2015-03-31/functions/function/invocations" \
         -d '{"git": "https://github.com/heroku/ruby-rails-sample"}'

## requirments

    $ python3 -m pip install semgrep

    # In alpine linux (as it does not come with curl by default)
    wget -O - -q https://raw.githubusercontent.com/securego/gosec/master/install.sh | sh -s vX.Y.Z
    
    pip install bandit


batch instructions

["--sys_group_id","Ref::sys_group_id","--scan_id","Ref::scan_id","--repo_id","Ref::repo_id","--git_url","Ref::git_url","--langs","Ref::langs"]
