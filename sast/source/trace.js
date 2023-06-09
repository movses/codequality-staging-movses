function getTrace(sourceFile, node) {
  const trace = {
    sourceFile,
    node,
    parentFunction: sourceFile.findParentFunction(node),
  };

  if (trace.parentFunction) {
    trace.id = `${sourceFile.path}::${trace.parentFunction.name}`;
  }

  return trace;
}

function buildTracesIteration(sourceFiles, traces) {
  const nextTraces = [];
  sourceFiles.forEach((sourceFile) => {
    const sourceFileImports = sourceFile.extractImports();
    sourceFile.extract_calls().forEach((call) => {
      const trace = traces.find((traceCandidate) => {
        if (traceCandidate.parentFunction.name === call.function) {
          // if function name matches check if path is imported
          // and object is related to path
          return sourceFile.isImported(
            sourceFileImports,
            traceCandidate.sourceFile.path,
            call.object,
          );
        }

        return false;
      });

      if (!trace) {
        return;
      }

      const nextTrace = getTrace(
        sourceFile,
        call.node,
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
      console.error('Too many iterations', { currentTraces });
      throw new Error('Too many iterations', { currentTraces });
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
