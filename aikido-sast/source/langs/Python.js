const TreeSitterPython = require('tree-sitter-python');
const { SourceFile } = require('../SourceFile');

class PythonFile extends SourceFile {
  constructor(path, source) {
    super(path, source, TreeSitterPython);
  }

  extract_calls() {
    const matches = this.query(`
        (call
          function: (_) @function
        ) @call
      `).matches(this.tree.rootNode);

    return matches.map((match) => ({
      function: this.extractNodeText(match.captures[1].node),
      node: match.captures[0].node,
    }));
  }
}

module.exports = {
  PythonFile,
};
