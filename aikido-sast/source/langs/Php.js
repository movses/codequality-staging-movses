const TreeSitterPhp = require('tree-sitter-php');
const { SourceFile } = require('../SourceFile');

class PhpFile extends SourceFile {
  constructor(path, source) {
    super(path, source, TreeSitterPhp);
  }

  extract_calls() {
    const matches = this.query(`
        (function_call_expression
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
  PhpFile,
};
