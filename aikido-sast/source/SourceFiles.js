const { MapOfSets } = require('./MapOfSets');

class SourceFiles {
  files;

  // we cache list of files based on calls names
  queryCallsCache;

  constructor(files) {
    this.files = files;
    this.queryCallsCache = new MapOfSets();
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
