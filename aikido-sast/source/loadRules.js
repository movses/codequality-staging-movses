const JSON5 = require('json5');
const fs = require('node:fs');
const path = require('node:path');
const { filterLocation, listFiles } = require('./files');

function loadRule(rulePath) {
  const rule = JSON5.parse(fs.readFileSync(rulePath, 'utf8'));

  /* eslint-disable no-underscore-dangle */
  if (rule.__extends__) {
    const extendsPath = path.join(rulePath, '..', rule.__extends__);
    const baseRule = loadRule(extendsPath);

    return { ...baseRule, ...rule };
  }

  return rule;
}

function loadRules(rulePath) {
  const files = listFiles(rulePath).filter(
    (fileName) => filterLocation({ extensions: ['json5'] }, fileName),
  );
  return files.map((fileName) => loadRule(fileName));
}

module.exports = {
  loadRule,
  loadRules,
};
