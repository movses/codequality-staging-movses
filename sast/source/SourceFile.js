const util = require('util');
const Parser = require('tree-sitter');

const SNIPPET_SIZE = 2;

class SourceFile {
  path;

  source;

  tree;

  language;

  parser;

  extractNodeText(node) {
    // extract node text
    const text = this.source.slice(node.startIndex, node.endIndex);

    return text.replace(/\s/g, '');
  }

  extractRawSnippet(startRow, endRow) {
    const lines = this.source.split(/\r?\n/);

    return lines.slice(Math.max(0, startRow), endRow + 1).join('\n');
  }

  extractSnippet(node, size = SNIPPET_SIZE) {
    // node.startPosition - is conterintuitive, but it works
    return this.extractRawSnippet(node.startPosition.row - size, node.startPosition.row + size);
  }

  query(query) {
    return new Parser.Query(this.language, query);
  }

  constructor(path, source, language) {
    this.path = path;
    this.source = source;

    this.parser = new Parser();
    this.language = language;
    this.parser.setLanguage(this.language);
    this.tree = this.parser.parse(this.source);
  }

  /**
   * Walks through a subtree of the AST starting at startNode and ending at endNode, invoking cb
   * on each node.
   *
   * @param {Node} startNode - the starting node to walk from
   * @param {Node} endNode - the ending node to walk to (non-inclusive)
   * @param {function} cb - the callback function to invoke on each node
   */
  static walk(startNode, endNode, cb) {
    const cursor = startNode.walk();
    // iterate to end node
    while (cursor.currentNode.startIndex < endNode.startIndex) {
      cb(cursor.currentNode);
      if (cursor.gotoFirstChild()) {
        // eslint-disable-next-line no-continue
        continue;
      }
      if (cursor.gotoNextSibling()) {
        // eslint-disable-next-line no-continue
        continue;
      }
      // trace parents until we found next sublings
      let tracingUp = true;
      while (tracingUp) {
        if (!cursor.gotoParent()) {
          throw Error('Node without parents');
        }

        tracingUp = !(cursor.gotoNextSibling());
      }
    }
  }

  toJSON() {
    return {
      path: this.path,
    };
  }

  [util.inspect.custom]() {
    return `${this.constructor.name}("${this.path}")`;
  }
}

module.exports = {
  SourceFile,
};
