const { Result } = require('./Result');
const { getTrace, buildTraces, forEachPath } = require('./trace');
const { nodesLineNumbers, range } = require('./SourceFile');

// flag to add full snippets to output (default: true)
const SAST_FULL_SNIPPETS = (process.env.SAST_FULL_SNIPPETS !== 'false');

function extractLocation(sourceFile, lines, additionalLines) {
  // SARIF-like location field with snippet
  const snippet = {
    text: sourceFile.extractSnippetFromLines(lines),
  };
  if (SAST_FULL_SNIPPETS) {
    snippet.fullText = sourceFile.extractSnippetFromLines(lines.concat(additionalLines));
  }

  return {
    uri: sourceFile.path,
    region: {
      startLine: Math.min(...lines),
      endLine: Math.max(...lines),
      snippet,
    },
  };
}

function pathToLocations(fullPath) {
  return fullPath.map((trace) => {
    let lines = [];
    let additionalLines = [];

    // lines with call node
    lines = lines.concat(nodesLineNumbers([trace.node]));

    // lines with import statement
    lines = lines.concat(nodesLineNumbers(trace.importNodes));

    // parent function lines
    if (trace.parentFunction) {
      lines = lines.concat(nodesLineNumbers(
        [trace.parentFunction.nameNode, trace.parentFunction.parametersNode],
      ));
      // all lines between parent fuunction declarationb and call
      additionalLines = range(
        trace.parentFunction.nameNode.startPosition.row,
        trace.node.startPosition.row,
      );
    } else {
      // no parent function, we add 10 previous lines
      additionalLines = range(trace.node.startPosition.row - 10, trace.node.startPosition.row);
    }

    return extractLocation(trace.sourceFile, lines, additionalLines);
  });
}

// inplace fill the traces for each call
function fillCallTraces(sourceFiles, calls) {
  // collect traces
  const traces = [];
  calls.forEach((call) => {
    if ((call.trace) && (call.trace.parentFunction)) {
      traces.push(call.trace);
    }
  });

  const allTraces = buildTraces(sourceFiles, traces);

  calls.forEach((call) => {
    // we update call.pathes inplace
    // eslint-disable-next-line no-param-reassign
    call.pathes = [];
    if ((call.trace) && (call.trace.parentFunction)) {
      forEachPath(allTraces.get(call.trace.id), [], (fullPath) => {
        call.pathes.push(pathToLocations(fullPath));
      });
    }
  });

  return calls;
}

function performSafetyAnalysis(call, danegerousParamsConfig) {
  if (!danegerousParamsConfig) {
    // if no config we switch to default behaviour
    return {
      safe: false,
    };
  }
  if (danegerousParamsConfig.length > 1) {
    // for now we can only support one dangerous parameter
    throw new Error('Only one dangerous parameter is supported');
  }
  const paramIdx = danegerousParamsConfig[0].index;

  const args = call.sourceFile.extractCallArguments(call.node);
  if (!args[paramIdx]) {
    return {
      safe: true,
      description: `No argument at index ${paramIdx}`,
    };
  }
  const argDependencies = call.sourceFile.nodeDependencices(args[paramIdx]);

  if (!argDependencies.length) {
    return {
      safe: true,
      description: `Argument at index ${paramIdx} ${args[0].text} is constant.`,
    };
  }

  return {
    safe: false,
  };
}

function extractDangarousCalls(sourceFiles, dangerousCallsConfigs, danegerousParamsConfig) {
  // collect dangerous calls
  const dangerousCalls = [];
  const dangerousFunctionNames = new Set(dangerousCallsConfigs.map((d) => d.function));
  sourceFiles.queryCallsTo(dangerousFunctionNames, (call) => {
    dangerousCallsConfigs.forEach((dangerousCallConfig) => {
      if (call.function !== dangerousCallConfig.function) {
        return;
      }
      const imports = call.sourceFile.queryImports(dangerousCallConfig.lib);
      if (imports.length === 0) {
        return;
      }
      const dangerousCall = {
        node: call.node,
        sourceFile: call.sourceFile,
      };
      const safetyAnalysis = performSafetyAnalysis(call, danegerousParamsConfig);

      if (safetyAnalysis.safe) {
        dangerousCall.safetyAnalysis = safetyAnalysis;
      } else {
        // we fill trace only on unsafe calls
        dangerousCall.trace = getTrace(call.sourceFile, call.node);
      }

      dangerousCalls.push(dangerousCall);
    });
  });

  return fillCallTraces(sourceFiles, dangerousCalls);
}

function checkRequiredCalls(sourceFiles, rule) {
  // we care on one rule only for now
  const requireCall = rule.require_calls[0];
  let libUsed = false;
  let functionCalled = false;

  sourceFiles.files.forEach((sourceFile) => {
    sourceFile.extractImports().forEach((imp) => {
      if (imp.path.startsWith(requireCall.lib)) {
        libUsed = true;
      }
    });
    sourceFile.extract_calls().forEach((call) => {
      if (call.function === requireCall.function_not_used) {
        functionCalled = true;
      }
    });
  });

  // if library is used, but function not called
  if ((libUsed) && (!functionCalled)) {
    return [
      new Result(undefined, undefined, rule, {}),
    ];
  }

  return [];
}

function runRule(sourceFiles, rule) {
  if (rule.dangerous_calls) {
    return extractDangarousCalls(sourceFiles, rule.dangerous_calls, rule.dangerous_params).map(
      (result) => new Result(
        result.sourceFile,
        result.node,
        rule,
        {
          traceSnippets: result.pathes,
          safetyAnalysis: result.safetyAnalysis,
        },
      ),
    );
  }

  if (rule.require_calls) {
    return checkRequiredCalls(sourceFiles, rule);
  }

  return [];
}

module.exports = {
  runRule,
};
