const fs = require('fs');

const { MapOfSets } = require('./MapOfSets');

const { filterLocation } = require('./files');
const getSourceFile = require('./langs/getSourceFile');

class SourceFiles {
  files;

  // we cache list of files based on calls names
  queryCallsCache;

  constructor(files, fileNames) {
    this.fileNames = fileNames;
    this.files = files;
    this.queryCallsCache = new MapOfSets();
  }

  /**
   * Get files for specific location and language
   */
  filesFromLocation(location, language) {
    const files = this.fileNames.filter(
      (fileName) => filterLocation(location, fileName.path),
    ).map(
      (fileName) => getSourceFile(
        fileName.path,
        fs.readFileSync(fileName.absolutePath, 'utf8'),
        language,
      ),
    );
    return new SourceFiles(files);
  }

  /**
   * Query for calls to target functions and execute callback on each call.
   *
   * @param {Set} targets - set of target function names to search for
   * @param {Function} cb - callback function to execute on each call found
   */
  queryCallsTo(targets, cb) {
    const targetFunctionNames = new Set(targets);
    const casheIsEmpty = (!this.queryCallsCache.size);
    const filesFromCache = this.queryCallsCache.getUnion(targetFunctionNames);
    this.files.forEach((sourceFile) => {
      // if cache is not empty and file is not in cache
      if ((!casheIsEmpty) && (!filesFromCache.has(sourceFile.path))) {
        return;
      }
      sourceFile.extract_calls().forEach((call) => {
        // fill cache
        if (casheIsEmpty) {
          this.queryCallsCache.add(call.function, sourceFile.path);
        }
        if (!targetFunctionNames.has(call.function)) {
          return;
        }
        cb({
          sourceFile,
          ...call,
        });
      });
    });
  }
}

module.exports = {
  SourceFiles,
};
