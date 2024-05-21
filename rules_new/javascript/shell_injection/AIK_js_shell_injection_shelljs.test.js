const shell = require('shelljs');

function test1(userInput) {
    // ruleid:AIK_js_shell_injection_shelljs
    return shell.exec(userInput, {silent: true})
}

function test2(userInput) {
    const input = `ls ${userInput}`
    // ruleid:AIK_js_shell_injection_shelljs
    return shell.exec(input, {silent: true})
}

function okTest3(userInput) {
    // ok:AIK_js_shell_injection_shelljs
    const input = 'ls ./'
    return shell.exec(input, {silent: true})
}

function okTest4(userInput) {
    // ok:AIK_js_shell_injection_shelljs
    return shell.exec('ls ./', {silent: true})
}
