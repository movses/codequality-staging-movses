const Counter = require('./counter');

// class that srtores function calls folders
class FunctionCalls {
  name;

  totalCalls;

  folders;

  files;

  constructor(name) {
    this.name = name;
    this.totalCalls = 0;
    this.folders = new Counter();
    this.files = new Counter();
  }

  addCalls(fileName, folders) {
    this.totalCalls += 1;
    this.files.inc(fileName);

    // include folder only once
    new Set(folders).forEach((folder) => {
      this.folders.inc(folder);
    });
  }
}

module.exports = FunctionCalls;
