const Parser = require('tree-sitter');
const Javascript = require('tree-sitter-javascript');

const parser = new Parser();
parser.setLanguage(Javascript);

function extractNodeText(source, node) {
  // extract node text
  const text = source.slice(node.startIndex, node.endIndex);

  return text.replace(/\s/g, '');
}

function extractCalls(source) {
  const tree = parser.parse(source);
  const query = new Parser.Query(
    Javascript,
    `(call_expression
      function: (_) @function
      arguments: (_) @args
    ) @call
  `,
  );

  const matches = query.matches(tree.rootNode);
  return matches.map((match) => extractNodeText(source, match.captures[0].node));
}

module.exports = {
  extractCalls,
};
