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