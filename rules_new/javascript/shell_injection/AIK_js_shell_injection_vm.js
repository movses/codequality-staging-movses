const vm = require('vm')

exports.handler = async (event) => {
    var input = event['something']
    var sandbox = {
        foo: input
    }
    // ruleid: AIK_js_shell_injection_vm
    vm.runInNewContext('safeEval(orderLinesData)', sandbox, { timeout: 2000 })


    const code = `
        var x = ${event['something']};
    `
    // ruleid: AIK_js_shell_injection_vm
    vm.runInThisContext(code)


    const parsingContext = vm.createContext({name: 'world'})
    const code1 = `return 'hello ' + '${event['something']}'`
    // ruleid: AIK_js_shell_injection_vm
    const fn1 = vm.compileFunction(code1, [], { parsingContext })


    const context = vm.createContext({name: event['something']})
    const code2 = `return 'hello ' name`
    // ruleid: AIK_js_shell_injection_vm
    const fn2 = vm.compileFunction(code2, [], { parsingContext: context })


    // ruleid: AIK_js_shell_injection_vm
    const script = new vm.Script(`
        function add(a, b) {
          return a + ${event['something']};
        }

        const x = add(1, 2);
    `);
    script.runInThisContext();


    // ok: AIK_js_shell_injection_vm
    var sandbox2 = {
        foo: 1
    }
    vm.createContext(sandbox2)
    vm.runInContext('safeEval(orderLinesData)', sandbox2, { timeout: 2000 })


    // ok: AIK_js_shell_injection_vm
    var sandbox3 = {
        foo: 1
    }
    vm.runInNewContext('safeEval(orderLinesData)', sandbox3, { timeout: 2000 })


    const code2 = `
        var x = 1;
    `
    // ok: AIK_js_shell_injection_vm
    vm.runInThisContext(code2)


    const parsingContext = vm.createContext({name: 'world'})
    const code3 = `return 'hello ' + name`
    // ok: AIK_js_shell_injection_vm
    const fn3 = vm.compileFunction(code3, [], { parsingContext })


    // ok: AIK_js_shell_injection_vm
    const script1 = new vm.Script(`
        function add(a, b) {
          return a + b;
        }

        const x = add(1, 2);
    `);

    script1.runInThisContext();
}

function test3(input) {
    const code = `
        var x = ${input};
        `
    // ruleid: AIK_js_shell_injection_vm
    return new $VM.Script(code)
}

async function okTest1(code) {
    code = `
        console.log("Hello world")
    `;

    // ok: AIK_js_shell_injection_vm
    return new SourceTextModule(code)
}
