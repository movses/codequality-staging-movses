const log = require('./source/log');

if (!process.argv[3]) {
  log.error(`MISSING ARGUMENT. 
  Usage:
      node index.js RULE_PATH SOURCE_PATH
  Example:
      node index.js rules/ ../samples/
  `);

  process.exit(1);
}

const RULES_PATH = process.argv[2];
const PROJECT_ROOT = process.argv[3];

const { loadRules } = require('./source/loadRules');
const { loadFiles } = require('./source/files');
const { safirReport } = require('./source/Result');
const { runRule } = require('./source/rules');
const { SourceFiles } = require('./source/SourceFiles');

function runRules(rules, files) {
  const allFiles = new SourceFiles(undefined, files);

  const results = [];
  rules.forEach((rule) => {
    log.info(`Running rule ${rule.id}`);
    const filesForRule = allFiles.filesFromLocation(rule.location, rule.language);
    log.info(`  Checking ${filesForRule.files.length} files`);
    const ruleResults = runRule(filesForRule, rule);
    results.push(...ruleResults);
    log.info(`  Done. Found ${ruleResults.length} results.`);
  });

  return results;
}

const rules = loadRules(RULES_PATH);
log.info(`Loaded ${rules.length} rules from ${RULES_PATH}`);

const files = loadFiles(PROJECT_ROOT);
log.info(`Loaded ${files.length} files from ${PROJECT_ROOT}`);

const result = runRules(rules, files);
const report = safirReport(result);

// write results to stdout
process.stdout.write(JSON.stringify(report, null, 2));
