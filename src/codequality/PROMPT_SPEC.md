# Code Quality Rule Prompt Specification

## Core Philosophy

**Precision over recall.** Better to miss borderline cases than flood developers with false positives.

**Trust the AI with clear boundaries.** Give reasoning principles AND decision criteria. When uncertain, abstain.

Overfitting is our enemy—but so is over-generalizing without clear guardrails.

## Good vs Bad Prompts

### ❌ BAD (Overfitted)
```yaml
prompt: "IGNORE i,j,k,x,y,z,SQL aliases,id,url,api,db,ctx,req,res,app,env,err,msg..."
```

### ✅ GOOD (Principled with confidence)
```yaml
prompt: |
  Flag variables with cryptic names that obscure code meaning. Consider context - domain conventions and short scopes often justify brief names.
  
  Be conservative with confidence scoring - use high confidence (>0.7) only for clear violations that genuinely harm readability.

confidence_threshold: 0.7
```

## Current Output Format

The LLM returns JSON in this exact format:
```json
[{
  "reasoning": "step-by-step analysis of what the code does and why it violates/doesn't violate the rule",
  "violation": true,  // or false - set to true only if confidence >= threshold
  "confidence": 0.85, // 0-1 scale, how certain the AI is about this finding
  "line": 42,
  "rule": "AIK_AI_rule_name", 
  "msg": "brief actionable description"
}]
```

**Key confidence guidelines:**
- Always include confidence field (0.0-1.0)
- Set violation: true only if confidence >= rule threshold (typically 0.7-0.8)
- When uncertain, be conservative - better to miss borderline cases than create noise

## Rule Structure

```yaml
rules:
  - id: AIK_AI_rule_name
    title: [Engineering principle, ≤ 8 words]
    prompt: |
      [Core principle and context for judgment]
      
      Examples of violations:
      ```lang
      // BAD - explain why this is problematic
      const x = data.filter().map().reduce();
      ```
      
      Examples of acceptable code:
      ```lang  
      // GOOD - explain why this is fine
      const total = items.reduce((sum, item) => sum + item.price, 0);
      ```
      
      Be conservative with confidence - use >0.7 only for clear violations.
    
    languages: [generic]
    severity: ERROR
    complexity: [simple|advanced]
    confidence_threshold: 0.7  # NEW: only report if confidence >= this
    priority: 3
```

## Key Guidelines

1. **Trust AI reasoning** - give context and examples, not rigid checklists
2. **Conservative confidence** - use >0.7 only for clear, harmful violations  
3. **Show examples** - concrete GOOD/BAD code snippets to guide judgment
4. **Actionable reasoning** - explain what the code does and why it's problematic
5. **Confidence scoring** - 0-1 scale for how certain the analysis is
6. **Context over rules** - principles and examples, not pattern matching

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

- **Rigid checklists**: "When to flag (all must be true)" kills contextual reasoning
- **Pattern matching**: Turning AI into a fancy regex engine
- **Missing examples**: No concrete code snippets to guide judgment
- **Over-confidence**: Using high confidence for borderline cases
- **Fuzzy language**: "excessive", "too many" without examples

## Quality Check

1. **Does it have clear decision criteria?** Can the AI know when to abstain?
2. **Are there paired examples?** GOOD/BAD code snippets for each pattern?
3. **Is precision optimized?** Better to miss edge cases than create noise?
4. **Could regex do this?** If yes, don't use AI. If no, focus on reasoning with structure.

## System Integration

The confidence threshold is enforced in `parse_llm_response()`:
- Only findings with `confidence >= rule.confidence_threshold` are reported
- Rules should set `confidence_threshold` between 0.6-0.8
- System prompt instructs LLM to be conservative with confidence scoring

## Author Checklist

- [ ] Provided concrete GOOD/BAD code examples
- [ ] Gave contextual guidance, not rigid checklists
- [ ] Set appropriate confidence threshold (0.6-0.8)
- [ ] Emphasized conservative confidence scoring
- [ ] Preserved AI's contextual reasoning ability
- [ ] Optimized for precision over recall