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

const path = require('path');
const { getProgrammingLanguageNameByExtension } = require('./program-languages/language-extensions')

const fileUsageMap = {}

for (const fileName of files) {
    const { ext } = path.parse(fileName);

    if (!extension) {
        continue
    }

    const programLanguageName = getProgrammingLanguageNameByExtension(ext)
    
    if (!programLanguageName) {
        continue
    }

    fileUsageMap[programLanguageName] = fileUsageMap[extension] || 0
    ++fileUsageMap[programLanguageName]
}

process.stdout.write(JSON.stringify(fileUsageMap, null, 2));