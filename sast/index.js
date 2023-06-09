/* eslint-disable no-console */
if (!process.argv[3]) {
  console.error(`MISSING ARGUMENT. 
  Usage:
      node index.js RULE_PATH SOURCE_PATH
  Example:
      node index.js rules/ ../samples/
  `);

  process.exit(1);
}

const RULES_PATH = process.argv[2];
const PROJECT_ROOT = process.argv[3];

const fs = require('fs');
const path = require('path');

const JSON5 = require('json5');
const { filterLocation, listFiles } = require('./source/files');
const { safirReport } = require('./source/Result');
const getSourceFile = require('./source/langs/getSourceFile');
const { runRule } = require('./source/rules');

function loadRules(rulePath) {
  const files = listFiles(rulePath);
  return files.map((fileName) => JSON5.parse(fs.readFileSync(fileName, 'utf8')));
}

function loadFiles(root) {
  const files = listFiles(PROJECT_ROOT);
  return files.map((fileName) => ({
    absolutePath: fileName,
    path: path.relative(root, fileName),
  }));
}

function runRules(rules, files) {
  const results = [];
  rules.forEach((rule) => {
    const filesForRule = files.filter(
      (file) => filterLocation(rule.location, file.path),
    ).map(
      (file) => getSourceFile(
        file.path,
        fs.readFileSync(file.absolutePath, 'utf8'),
        rule.language,
      ),
    );
    results.push(...runRule(filesForRule, rule));
  });

  return results;
}

const rules = loadRules(RULES_PATH);
const files = loadFiles(PROJECT_ROOT);

const result = runRules(rules, files);
const report = safirReport(result);

console.log(JSON.stringify(report, null, 2));
