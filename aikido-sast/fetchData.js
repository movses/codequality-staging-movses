const log = require('./source/log');

if (!process.argv[2]) {
  log.error(`MISSING ARGUMENT. 
  Usage:
      node fetchData.js SOURCE_PATH
  Example:
      node fetchData.js ../samples/
  `);

  process.exit(1);
}

const PROJECT_ROOT = process.argv[2];

const { listFiles } = require('./source/files');

const files = listFiles(PROJECT_ROOT);
log.info(`Loaded ${files.length} files from ${PROJECT_ROOT}`);

const { getProgrammingLanguageUsageMap } = require('./program-languages/program-languages')

const result = {
    programming_language_usage_map: getProgrammingLanguageUsageMap(files)
}

process.stdout.write(JSON.stringify(result, null, 2));