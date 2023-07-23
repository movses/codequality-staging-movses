const { JavascriptFile } = require('./Javascript');
const { PhpFile } = require('./Php');
const { PythonFile } = require('./Python');

function getSourceFile(path, source, languageName) {
  if (languageName === 'javascript') {
    return new JavascriptFile(path, source);
  }

  if (languageName === 'php') {
    return new PhpFile(path, source);
  }

  if (languageName === 'python') {
    return new PythonFile(path, source);
  }

  throw new Error(`Unknown language: ${languageName}`);
}

module.exports = getSourceFile;
