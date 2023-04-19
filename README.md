# lambda-sast

## PyTest

    python3 -m pytest src/

## Local run

### Batch like

    docker run --env-file .env.sample $(docker build -q .) \
        --git_url "https://github.com/denys-potapov/ruby-rails-sample" \
        --repo_id 0 \
        --sys_group_id 1 \
        --scan_id local_run \
        --langs js

## batch instructions

Params:

    ["--sys_group_id","Ref::sys_group_id","--scan_id","Ref::scan_id","--repo_id","Ref::repo_id","--git_url","Ref::git_url","--langs","Ref::langs","--end_commit_id","Ref::end_commit_id"]
