import * as express from 'express';
import { exec } from 'child_process'
import * as cp from 'child_process';
import { execSync, fork } from 'node:child_process';
import { spawnSync as runSpawn } from 'node:child_process';
import * as nodeCp from 'node:child_process';
import nodeCpDefault from 'node:child_process';
const cp1 = require('child_process').exec;
const nodeExec = require('node:child_process').exec;
const nodeCpReq = require('node:child_process');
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

app.get('/node-prefix', (req, res) => {
  // ruleid:AIK_js_shell_injection_child_process
  execSync(req.query.cmd);
  // ruleid:AIK_js_shell_injection_child_process
  runSpawn(req.body.command);
  // ruleid:AIK_js_shell_injection_child_process
  nodeCp.exec(req.query.cmd);
  // ruleid:AIK_js_shell_injection_child_process
  nodeCpDefault.spawn(req.params.cmd);
  // ruleid:AIK_js_shell_injection_child_process
  nodeExec(`ls ${req.query.file}`);
  // ruleid:AIK_js_shell_injection_child_process
  nodeCpReq.execSync(req.query.cmd);
  // ok:AIK_js_shell_injection_child_process
  fork(req.query.cmd);
  // ok:AIK_js_shell_injection_child_process
  nodeCp.execFile(req.query.cmd);
  // ok:AIK_js_shell_injection_child_process
  execSync('ls');
  // ok:AIK_js_shell_injection_child_process
  nodeCpReq.exec('ls');
  return res.send('ok');
})

app.post('/thumb', (req, res) => {
// ruleid: AIK_js_shell_injection_child_process
  const proc = spawn('convert', [req.body.src, '-resize', req.body.size, '/tmp/thumb.png'], { shell: true });
  proc.on('close', () => res.send('ok'));
});

app.post('/thumb-sync', (req, res) => {
// ruleid: AIK_js_shell_injection_child_process
  const proc = spawnSync('convert', [req.body.src, '-resize', req.body.size, '/tmp/thumb.png'], { shell: true });
  return res.send(proc.stdout);
});

app.post('/thumb-cp', (req, res) => {
// ruleid: AIK_js_shell_injection_child_process
  cp.spawn('convert', [req.body.src, '-resize', req.body.size, '/tmp/thumb.png'], { shell: true });
  return res.send('ok');
});

app.post('/thumb-node', (req, res) => {
// ruleid: AIK_js_shell_injection_child_process
  nodeSpawn('convert', [req.body.src, '-resize', req.body.size, '/tmp/thumb.png'], { shell: true });
// ruleid: AIK_js_shell_injection_child_process
  nodeCp.spawn('convert', [req.query.src, '-resize', req.query.size, '/tmp/thumb.png'], { shell: true });
  return res.send('ok');
});

app.post('/thumb-args', (req, res) => {
  const args = [req.body.src, '-resize', req.body.size, '/tmp/thumb.png'];
// ruleid: AIK_js_shell_injection_child_process
  const proc = spawn('convert', args, { shell: true });
  proc.on('close', () => res.send('ok'));
});

app.post('/thumb-options', (req, res) => {
  const options = { shell: true };
// ruleid: AIK_js_shell_injection_child_process
  const proc = spawn('convert', [req.body.src, '-resize', req.body.size, '/tmp/thumb.png'], options);
  proc.on('close', () => res.send('ok'));
});

app.post('/thumb-bash', (req, res) => {
// ruleid: AIK_js_shell_injection_child_process
  const proc = spawn('convert', [req.body.src, '-resize', req.body.size, '/tmp/thumb.png'], { shell: '/bin/bash' });
  proc.on('close', () => res.send('ok'));
});

app.post('/thumb-command', (req, res) => {
// ruleid: AIK_js_shell_injection_child_process
  const proc = spawn(req.body.cmd, { shell: true });
  proc.on('close', () => res.send('ok'));
});

app.post('/thumb-no-shell', (req, res) => {
// ok: AIK_js_shell_injection_child_process
  const proc = spawn('convert', [req.body.src, '-resize', req.body.size, '/tmp/thumb.png']);
  proc.on('close', () => res.send('ok'));
});

app.post('/thumb-shell-false', (req, res) => {
// ok: AIK_js_shell_injection_child_process
  const proc = spawn('convert', [req.body.src, '-resize', req.body.size, '/tmp/thumb.png'], { shell: false });
  proc.on('close', () => res.send('ok'));
});

app.post('/thumb-literal', (req, res) => {
// ok: AIK_js_shell_injection_child_process
  const proc = spawn('convert', ['input.png', '-resize', '100x100', '/tmp/thumb.png'], { shell: true });
  proc.on('close', () => res.send('ok'));
});

app.post('/thumb-literal-sync', (req, res) => {
// ok: AIK_js_shell_injection_child_process
  const args = ['input.png', '-resize', '100x100', '/tmp/thumb.png'];
  const options = { shell: true };
  const proc = spawnSync('convert', args, options);
  return res.send(proc.stdout);
});

app.listen(8000);


