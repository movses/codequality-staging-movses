import React, { useEffect, useRef } from 'react';

export const PasswordPage4444 = () => {
    const params = new URLSearchParams(document.URL.split('?')[1]);
    const divRef = React.useRef(null);
    const name = params.get('name');
  
    useEffect(() => {
      if (divRef.current && name) {
        // ruleid: AIK_js_insecure-document-method
        divRef.current.innerHTML = name;
      }
    }, [name]);
  
    return (
      <div className="App">
        <div ref={divRef}></div>
      </div>
    );
  };


  export const PasswordPage234 = () => {
    const params = new URLSearchParams(window.location.search);
    const divRef = React.useRef(null);
    const name = params.get('name');
  
    useEffect(() => {
      if (divRef.current && name) {
        // ruleid: AIK_js_insecure-document-method
        divRef.current.innerHTML = name;
      }
    }, [name]);
  
    return (
      <div className="App">
        <div ref={divRef}></div>
      </div>
    );
  };

export const PasswordPage = () => {
  const params = new URLSearchParams(location.search);
  const divRef = React.useRef(null);
  const name = params.get('name');

  useEffect(() => {
    if (divRef.current && name) {
      // ruleid: AIK_js_insecure-document-method
      divRef.current.innerHTML = name;
    }
  }, [name]);

  return (
    <div className="App">
      <div ref={divRef}></div>
    </div>
  );
};

export const PasswordPage2 = () => {
    const params = new URLSearchParams(window.location.hostname);
    const divRef = React.useRef(null);
    const name = params.get('name');
  
    useEffect(() => {
      if (divRef.current && name) {
        // ok: AIK_js_insecure-document-method
        divRef.current.innerHTML = name;
      }
    }, [name]);
  
    return (
      <div className="App">
        <div ref={divRef}></div>
      </div>
    );
  };


export const PasswordPage3 = () => {
    const params = window.location.port + window.location.pathname;
    const divRef = React.useRef(null);
    const name = params.get('name');
  
    useEffect(() => {
      if (divRef.current && name) {
        // ruleid: AIK_js_insecure-document-method
        divRef.current.innerHTML = name;
      }
    }, [name]);
  
    return (
      <div className="App">
        <div ref={divRef}></div>
      </div>
    );
  };

export default PasswordPage;


export function waitForElementsInnerHtmlToBe (elementSelector: string, value: string, visit: string) {
    return async () => {
        while (true) {
            const element = document.querySelector(
                elementSelector
            )

            // ruleid: AIK_js_insecure-document-method
            element.innerHTML = value;
            // ruleid: AIK_js_insecure-document-method
            element.outerHTML = "test" + value;
            // ruleid: AIK_js_insecure-document-method
            document.write(`hello ${value}`);


            // ok: AIK_js_insecure-document-method
            element.innerHTML = DOMPurify.sanitize(value);
            // ruleid: AIK_js_insecure-document-method
            element.innerHTML = DOMPurify.sanitize(value, { SAFE_FOR_TEMPLATES: { html: true } });
			// ok: AIK_js_insecure-document-method
            document.write( htmlEscape(`hello ${value}`) );

            // ok: AIK_js_insecure-document-method
            element.innerHTML = "value";
            const integer = parseInt(value)
            // ok: AIK_js_insecure-document-method
            element.outerHTML = "test" + integer;
            // ok: AIK_js_insecure-document-method
            element.outerHTML = "test" + parseInt(value);
            const test = "just a text"
            // ok: AIK_js_insecure-document-method
            document.write(`hello ${test}`);
            await sleep(100)

            // ok: AIK_js_insecure-document-method
            element.outerHTML = `<div data-visitid="${htmlEscape(visit)}" class="visit-memo pointer">` + `<i class="icon∕icon material-icons">edit</i>` + `</div>`;


			// ok: AIK_js_insecure-document-method
            element.outerHTML = `<div data-visitid="${sanitizeHtml(visit)}" class="visit-memo pointer">` + `<i class="icon∕icon material-icons">edit</i>` + `</div>`;

            // ruleid: AIK_js_insecure-document-method
            element.outerHTML = `<div data-visitid="${visit}" class="visit-memo pointer">` + `<i class="icon∕icon material-icons">edit</i>` + `</div>`;
        }
    }
}

export const testMissingDirectAndGlobalSources = () => {

    // ruleid: AIK_js_insecure-document-method
    document.write(document.documentURI);

    // ruleid: AIK_js_insecure-document-method
    document.write(window.document.location.search);
};

export const expressHandlerPattern = (req, res) => {
    const el = document.createElement('div');

    // ruleid: AIK_js_insecure-document-method
    el.innerHTML = req.query;

    // ruleid: AIK_js_insecure-document-method
    el.outerHTML = req.body.userInput;

    function internalFunc() {
        // ruleid: AIK_js_insecure-document-method
        el.innerHTML = req.body.userInput;
    }
};


class ReactClassComponent extends React.Component {
    componentDidMount() {
        // ruleid: AIK_js_insecure-document-method
        this.container.innerHTML = this.props.unsafeData;
    }
    render() {
        return <div ref={c => (this.container = c)}></div>;
    }
}

Something.something = function (param1, param2, failCallback, successCallback) {
    const el = document.createElement('div');

    // ruleid: AIK_js_insecure-document-method
    el.innerHTML = param1;

    // ruleid: AIK_js_insecure-document-method
    document.write("<iframe style='border: 0px; width: 1px; height: 1px; position: absolute; bottom: 0px; right: 0px; visibility: visible;' name='djhistory' id='djhistory' src='"+(param1+"iframe_history.html")+"'></iframe>");

    // ruleid: AIK_js_insecure-document-method
    span.innerHTML = Str(param2).replace(/</g, "&#60;").replace(/&/g, "&#38;").replace(/\n/g, "<br>");

    // ruleid: AIK_js_insecure-document-method
    document.getElementById("something").innerHTML=param2;

    // ruleid: AIK_js_insecure-document-method
    if(g!="-1"){document.getElementById("something").innerHTML="&nbsp;[&nbsp;"+param1+"&nbsp;-&nbsp;"+param2+"&nbsp;]&nbsp;";}

    function internalFunc() {
        // ruleid: AIK_js_insecure-document-method
        el.innerHTML = param2;
    }
}

function setup_time() {
    reqFlightId = getParameterByName("flight_id");

    // Unrelated time setup omitted; the same reqFlightId flows below.

    var reqFlightIdStr = "";
    if (reqFlightId) {
        reqFlightIdStr = "&flight_id=" + reqFlightId;
    }

    prev_next_str +=
        "<a href='/static/combined.html?nest_id=" +
        nest_id +
        "&year=" +
        prevTime.getUTCFullYear() +
        "&month=" +
        (prevTime.getUTCMonth() + 1) +
        "&day=" +
        prevTime.getUTCDate() +
        "&hour=" +
        prevTime.getUTCHours() +
        "&minute=" +
        prevTime.getUTCMinutes() +
        "&v=10" +
        reqFlightIdStr +
        "'> Prev 15 minutes </a> | " +
        "<a href='/static/combined.html?nest_id=" +
        nest_id +
        "&year=" +
        nextTime.getUTCFullYear() +
        "&month=" +
        (nextTime.getUTCMonth() + 1) +
        "&day=" +
        nextTime.getUTCDate() +
        "&hour=" +
        nextTime.getUTCHours() +
        "&minute=" +
        nextTime.getUTCMinutes() +
        "&v=10" +
        reqFlightIdStr +
        "'> Next 15 minutes </a>";
// ruleid: AIK_js_insecure-document-method
    document.getElementById("archivePrevNext").innerHTML = prev_next_str;
}

const http = require('http');

http.createServer(function (req, res) {
  const product = new URL(req.url, 'http://localhost').searchParams.get('product');
  res.setHeader('Content-Type', 'text/html; charset=utf-8');
  // ruleid: AIK_js_insecure-document-method
  res.end('<section>' + product + '</section>');
});

function expressCatalog(req, res) {
  res.set('Content-Type', 'text/html');
  const card = `<li>${req.query.sku}</li>`;
  // ruleid: AIK_js_insecure-document-method
  res.send(card);
}

function expressHeader(req, res) {
  // ruleid: AIK_js_insecure-document-method
  res.header('Content-Type', 'text/html').send(req.query.msg);
}

function jsonApi(req, res) {
  res.setHeader('Content-Type', 'application/json');
  // ok: AIK_js_insecure-document-method
  res.end(JSON.stringify({ q: req.query.q }));
}

function plainText(req, res) {
  res.setHeader('Content-Type', 'text/plain');
  // ok: AIK_js_insecure-document-method
  res.send(req.query.q);
}

function missingType(req, res) {
  // ok: AIK_js_insecure-document-method
  res.send(req.query.q);
}

function escaped(req, res) {
  res.setHeader('Content-Type', 'text/html');
  // ok: AIK_js_insecure-document-method
  res.send(escapeHtml(req.query.q));
}

function staticPage(req, res) {
  res.setHeader('Content-Type', 'text/html');
  // ok: AIK_js_insecure-document-method
  res.end('<h1>Dashboard</h1>');
}

function expressType(req, res) {
  res.type('html');
  // ruleid: AIK_js_insecure-document-method
  res.send(req.body.comment);
}

function expressDotHtml(req, res) {
  res.type('.html');
  // ruleid: AIK_js_insecure-document-method
  res.write(req.params.note);
}

function expressTypeChain(req, res) {
  // ruleid: AIK_js_insecure-document-method
  res.type('text/html').send(req.query.msg);
}

function expressContentType(req, res) {
  res.contentType('html');
  // ruleid: AIK_js_insecure-document-method
  res.end(req.query.fragment);
}

function expressContentTypeChain(req, res) {
  // ruleid: AIK_js_insecure-document-method
  res.contentType('text/html').end(req.query.msg);
}

function jsonType(req, res) {
  res.type('json');
  // ok: AIK_js_insecure-document-method
  res.send(req.query.q);
}