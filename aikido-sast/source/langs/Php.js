const TreeSitterPhp = require('tree-sitter-php');
const { SourceFile } = require('../SourceFile');

class PhpFile extends SourceFile {
  importsCache = undefined;

  constructor(path, source) {
    super(path, source, TreeSitterPhp);
  }

  extract_calls() {
    const matches = this.query(`
      (
        [
          (scoped_call_expression)
          (member_call_expression)
        ] @call_expression
      )
      `).matches(this.tree.rootNode);

    return matches.map((match) => {
      const { node } = match.captures[0];

      return {
        node,
        function: node.namedChildren[1].text,
      };
    });
  }

  extractImportsUncached() {
    const matches = this.query(`
    (namespace_use_clause) @use_clause
    `).matches(this.tree.rootNode);
    return matches.map((match) => {
      const { node } = match.captures[0];
      const [nameNode, aliasNode] = node.namedChildren;

      return {
        node,
        path: nameNode.text,
        alias: aliasNode ? aliasNode.text : undefined,
      };
    });
  }

  extractImports() {
    // check if imporst cache undefined
    if (!this.importsCache) {
      this.importsCache = this.extractImportsUncached();
    }

    return this.importsCache;
  }
}

module.exports = {
  PhpFile,
};
