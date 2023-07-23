const log = require('./log');

function getTrace(sourceFile, node, importNodes = []) {
  const trace = {
    sourceFile,
    node,
    parentFunction: sourceFile.findParentFunction(node),
    importNodes,
  };

  if (trace.parentFunction) {
    trace.id = `${sourceFile.path}::${trace.parentFunction.name}`;
  }

  return trace;
}

function buildTracesIteration(sourceFiles, traces) {
  const nextTraces = [];
  const parentFunctionNames = new Set(traces.map((t) => t.parentFunction.name));

  sourceFiles.queryCallsTo(parentFunctionNames, (call) => {
    const trace = traces.find((traceCandidate) => {
      if (traceCandidate.parentFunction.name === call.function) {
        // if function name matches check if path is imported
        // and object is related to path
        return call.sourceFile.isImported(
          traceCandidate.sourceFile.path,
          call.object,
        );
      }

      return false;
    });

    if (!trace) {
      return;
    }

    const importNodes = call.sourceFile.queryImports(trace.sourceFile.path).map((imp) => imp.node);
    const nextTrace = getTrace(
      call.sourceFile,
      call.node,
      importNodes,
    );

    // add trace to previous call
    if (!trace.pathes) {
      trace.pathes = [];
    }
    trace.pathes.push(nextTrace);

    // traces for next iteration
    if (nextTrace.parentFunction) {
      //     // if (!allTraces.has(nextTrace.id)) {
      //   allTraces.set(nextTrace.id, nextTrace);
      // };
      nextTraces.push(nextTrace);
    }
  });

  return nextTraces;
}

const MAX_TRACES_ITERATIONS = 20;

function buildTraces(sourceFiles, traces) {
  const allTraces = new Map();

  traces.forEach((trace) => {
    allTraces.set(trace.id, trace);
  });

  let currentTraces = traces;
  let iterationsCount = 0;
  while (currentTraces.length > 0) {
    currentTraces = buildTracesIteration(sourceFiles, currentTraces);

    iterationsCount += 1;
    if (iterationsCount >= MAX_TRACES_ITERATIONS) {
      // This should never happen. The number of iterations should be at most MAX_TRACES_ITERATIONS
      log.error('Too many iterations', { currentTraces });
      return allTraces;
    }
  }

  return allTraces;
}

// Iterate over trace tree and call cb on each path
function forEachPath(firstTrace, fullPath, callback) {
  const newFullPath = fullPath.concat([firstTrace]);
  if (firstTrace.pathes) {
    firstTrace.pathes.forEach((trace) => {
      forEachPath(trace, newFullPath, callback);
    });
  } else {
    // end of tree
    callback(newFullPath);
  }
}

module.exports = {
  getTrace,
  buildTraces,
  forEachPath,
};
