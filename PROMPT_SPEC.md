# Code Quality Rule Prompt Specification

## Core Philosophy

**Trust the AI.** Give reasoning principles, not exhaustive checklists.

Overfitting is our enemy—when you find yourself writing regex-like exception lists, you've already lost.

## Good vs Bad Prompts

### ❌ BAD (Overfitted)
```yaml
prompt: "IGNORE i,j,k,x,y,z,SQL aliases,id,url,api,db,ctx,req,res,app,env,err,msg..."
```

### ✅ GOOD (Principled) 
```yaml
prompt: "Flag variables with cryptic names that obscure code meaning. Consider context - domain conventions and short scopes often justify brief names."
```

## Prompt Structure

```yaml
title: [Clear engineering principle]
prompt: |
  [1-2 sentence core principle]
  
  [Brief context on when this matters]
  
  [1-2 clear examples of the pattern - optional]
  
  [Major context consideration - no exhaustive exceptions]
```

## Key Guidelines

1. **State the engineering principle** - not implementation details
2. **Give judgment context** - what makes this harmful vs acceptable  
3. **Provide minimal examples** - show the pattern, don't enumerate cases
4. **No exception lists** - trust AI reasoning with context
5. **Focus on intent** - why this damages code quality

## Rule Categories by Approach

### Should Use AI (Judgment Required)
- Code duplication (semantic similarity)
- Variable naming (context-dependent)  
- Function complexity (business logic assessment)
- Comment quality (intent vs mechanics)
- Single responsibility (concern separation)

### Should NOT Use AI (Algorithmic)
- Line counting (`> 800 lines`)
- Token matching (`goto`, `TODO`)
- Nesting depth counting
- Regex pattern validation
- Assignment operator detection

## Anti-Patterns to Avoid

- **Exception lists**: `NEVER flag if...` with 6+ conditions
- **Hardcoded categories**: Predefined lists of concern areas
- **Line counting**: Using AI for simple arithmetic
- **Pattern matching**: Token detection masquerading as reasoning
- **Over-specification**: More implementation than principle

## Quality Check

Ask: "Could a junior developer implement this rule with regex/counting?" 

If yes, don't use AI. If no, focus on the reasoning principle.