const util = require('util');
const Parser = require('tree-sitter');

const SNIPPET_SIZE = 2;

// function that returns range from start to end as array
function range(start, end) {
  return Array.from({ length: end - start + 1 }, (_, i) => i + start);
}

function nodesLineNumbers(nodes) {
  const lineNumbers = [];
  nodes.forEach((node) => {
    if (!node) {
      return;
    }
    lineNumbers.push(...range(node.startPosition.row, node.endPosition.row));
  });

  return lineNumbers;
}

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

  extractSnippetFromLines(lineNumbers) {
    // sort as numbers
    const uniqueLineNumbers = Array.from(new Set(lineNumbers)).sort((a, b) => a - b);
    const sourceLines = this.source.split(/\r?\n/);

    let snippet = '';
    let previousLineNumber = Math.min(uniqueLineNumbers);

    uniqueLineNumbers.forEach((lineNumber) => {
      if ((lineNumber < 0) || (lineNumber >= sourceLines.length)) {
        return;
      }

      if (lineNumber === (previousLineNumber + 2)) {
        // do not skip one line
        snippet += `${sourceLines[previousLineNumber + 1]}\n`;
      } else if (lineNumber > (previousLineNumber + 2)) {
        // add comment witth line numbers that removed
        // line numbers in comments are 1-based
        snippet += `// Lines ${previousLineNumber + 2}...${lineNumber} removed from snippet\n`;
      }

      previousLineNumber = lineNumber;
      snippet += `${sourceLines[lineNumber]}\n`;
    });

    return snippet;
  }

  extractSnippetFromNodes(nodes) {
    return this.extractSnippetFromLines(nodesLineNumbers(nodes));
  }

  extractRawSnippet(startRow, endRow) {
    const lineNumbers = range(startRow, endRow);
    return this.extractSnippetFromLines(lineNumbers);
  }

  extractSnippet(node, size = SNIPPET_SIZE) {
    return this.extractRawSnippet(node.startPosition.row - size, node.endPosition.row + size);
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
  nodesLineNumbers,
  range,
};
