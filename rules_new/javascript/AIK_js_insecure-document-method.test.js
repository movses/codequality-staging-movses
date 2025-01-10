export function waitForElementsInnerHtmlToBe (elementSelector: string, value: string) {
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
        }
    }
}