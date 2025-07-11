import { analyzeFile, analyzeMultipleFiles, getRuleById, getEnabledRules } from './index';

async function runExample() {
  // Example 1: Analyze a single file with all enabled rules
  console.log('=== Example 1: Analyzing a single file ===');
  const sampleCode = `
function add(a, b) {
    return a + b;
}

function x(data) {
    if (val = getData()) {
        try {
            processData(val);
        } catch(e) {
            // ignore
        }
    }
}
`;

  const results = await analyzeFile('example.js', sampleCode);
  
  for (const result of results) {
    console.log(`\nRule: ${result.ruleId}`);
    if (result.error) {
      console.log(`  Error: ${result.error}`);
    } else if (result.findings.length === 0) {
      console.log('  No issues found');
    } else {
      for (const finding of result.findings) {
        console.log(`  Line ${finding.line}: ${finding.msg}`);
      }
    }
  }

  // Example 2: Analyze with specific rules only
  console.log('\n\n=== Example 2: Analyzing with specific rules ===');
  const specificRules = [
    getRuleById('intentful-names'),
    getRuleById('empty-catch'),
    getRuleById('assign-in-condition')
  ].filter(Boolean) as any[];

  const specificResults = await analyzeFile('example.js', sampleCode, specificRules);
  console.log(`Found ${specificResults.reduce((sum, r) => sum + r.findings.length, 0)} issues with specific rules`);

  // Example 3: Analyze multiple files with concurrency control
  console.log('\n\n=== Example 3: Analyzing multiple files ===');
  const files = [
    {
      path: 'src/utils.js',
      content: `// Utility functions
function processUserData(u) { return u; }`
    },
    {
      path: 'src/long-file.js',
      content: Array(150).fill('const x = 1;').join('\n')
    }
  ];

  const multiResults = await analyzeMultipleFiles(files, undefined, { maxConcurrency: 2 });
  
  for (const [filePath, fileResults] of multiResults) {
    console.log(`\nFile: ${filePath}`);
    const totalFindings = fileResults.reduce((sum, r) => sum + r.findings.length, 0);
    console.log(`  Total findings: ${totalFindings}`);
  }
}

// Run the example
if (require.main === module) {
  runExample().catch(console.error);
} 