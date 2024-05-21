import * as express from 'express';
import { exec } from 'child_process'
import * as cp from 'child_process';
const cp1 = require('child_process').exec;
const app = express()

app.get('/greeting', (req, res) => {
  const { fileName } = req.query;
  // ruleid:AIK_js_shell_injection_child_process
  cp1(`cat *.js ${fileName}| wc -l`)
  // ruleid:AIK_js_shell_injection_child_process
  exec(`cat *.js ${fileName}| wc -l`, (error, stdout, stderr) => {
    foobar()
    return res.send('ok')
  });
})

app.get('/greet-template', (req, res) => {
  // ruleid:AIK_js_shell_injection_child_process
  cp.spawnSync(req.body.command);
  return res.send('ok');
})

app.get('/ok-test-1', (req, res) => {
  // ok:AIK_js_shell_injection_child_process
  cp.spawnSync('ls');
  return res.send('ok');
})

app.get('/ok-test-2', (req, res) => {
  const foobar = smth();
  // ok:AIK_js_shell_injection_child_process
  exec(foobar);
  return res.send('ok');
})

app.listen(8000);

const {spawn, spawnSync} = require('child_process');
const cp = require('child_process');

function test1(userInput) {
    let name = "bash";
    // ruleid: AIK_js_shell_injection_child_process
    spawnSync(name, ["-c", userInput]);
}

function test2(userInput) {
    // ruleid: AIK_js_shell_injection_child_process
    cp.spawn('sh', [userInput]);
}

function testOk(userInput) {
    foobar(userInput);
    // ok: AIK_js_shell_injection_child_process
    spawn('ls', ['-la', '/tmp']);
}

