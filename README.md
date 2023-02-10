# lambda-sast

##

    docker build -t lambda-sast .
    docker run -p 9000:8080 lambda-sast:latest 
    curl -XPOST "http://localhost:9000/2015-03-31/functions/function/invocations" \
         -d '{"git": "https://github.com/returntocorp/semgrep-flask-demo"}'

## requirments

    $ python3 -m pip install semgrep

    # In alpine linux (as it does not come with curl by default)
    wget -O - -q https://raw.githubusercontent.com/securego/gosec/master/install.sh | sh -s vX.Y.Z
    
    pip install bandit
