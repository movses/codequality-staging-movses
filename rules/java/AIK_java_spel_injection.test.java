package com.example.speltest;

import org.springframework.expression.Expression;
import org.springframework.expression.ExpressionParser;
import org.springframework.expression.spel.standard.SpelExpressionParser;
import org.springframework.expression.spel.support.SimpleEvaluationContext;
import org.springframework.stereotype.Component;

import java.util.Map;

@Component
public final class SpelTemplateEvaluator {

    private final ExpressionParser parser = new SpelExpressionParser();

    public String evaluate(String template, Map<String, Object> context) {
        if (template == null) {
            return null;
        }
        EvaluationContext ctx = buildRestrictedContext(context);
        return replaceSpelBlocks(template, ctx);
    }

    private static EvaluationContext buildRestrictedContext(Map<String, Object> context) {
        SimpleEvaluationContext ctx = SimpleEvaluationContext.forReadOnlyDataBinding().build();
        if (context != null) {
            context.forEach(ctx::setVariable);
        }
        return ctx;
    }

    private String replaceSpelBlocks(String template, EvaluationContext ctx) {
        StringBuilder out = new StringBuilder();
        try {
            Expression expr = parser.parseExpression(template);
            //ok: AIK_java_spel_injection
            Object value = expr.getValue(ctx);
            String replacement = value != null ? value.toString() : "";
            out.append(replacement);
        } catch (Exception e) {
            out.append("");
        }
        return out.toString();
    }

}

public final class ExpressionUtils {

    public static Integer evaluateToInteger(String expression, Map<String, Object> variables) {
        Object value;
        try {
            value = evaluate(expression, variables);
        } catch (RuntimeException exception) {
            return null;
        }

        if (value instanceof Integer) {
            return (Integer) value;
        }
        return value instanceof Number ? ((Number) value).intValue() : null;
    }

    public static Object evaluate(String expression, Map<String, Object> variables) {
        EvaluationContext evaluationContext =
                (new SimpleEvaluationContext.Builder(new org.springframework.expression.PropertyAccessor[0])).build();
        variables.forEach(evaluationContext::setVariable);
        return evaluate(expression, evaluationContext);
    }

    public static Object evaluateParserChain(String expression, Map<String, Object> variables) {
        EvaluationContext evaluationContext =
                (new SimpleEvaluationContext.Builder(new org.springframework.expression.PropertyAccessor[0])).build();
        variables.forEach(evaluationContext::setVariable);
        ExpressionParser parser = new SpelExpressionParser();
        //ok: AIK_java_spel_injection
        return parser.parseExpression(expression).getValue(evaluationContext);
    }

    public static Object evaluate(String expression, EvaluationContext evaluationContext) {
        ExpressionParser parser = new SpelExpressionParser();
        Expression expr = parser.parseExpression(expression);

        try {
            //ok: AIK_java_spel_injection
            return expr.getValue(evaluationContext);
        } catch (RuntimeException exception) {
            return null;
        }
    }
}

@Component
final class SpelStandardContextEvaluator {

    private final ExpressionParser parser = new SpelExpressionParser();

    public Object evaluate(String userInput) {
        EvaluationContext ctx = buildStandardContext();
        //ruleid: AIK_java_spel_injection
        return parser.parseExpression(userInput).getValue(ctx);
    }

    private static EvaluationContext buildStandardContext() {
        return new StandardEvaluationContext();
    }
}

@Component
final class SpelSimpleContextHelper {

    private final ExpressionParser parser = new SpelExpressionParser();

    public Object evaluate(String userInput) {
        EvaluationContext ctx = buildSimpleContext();
        //ok: AIK_java_spel_injection
        return parser.parseExpression(userInput).getValue(ctx);
    }

    private static EvaluationContext buildSimpleContext() {
        return SimpleEvaluationContext.forReadOnlyDataBinding().build();
    }
}

@SpringBootApplication
@RestController
public class SpelInjectionApplication {

    private final ExpressionParser parser = new SpelExpressionParser();

    public static void main(String[] args) {
        SpringApplication.run(SpelInjectionApplication.class, args);
    }

    @GetMapping("/bad/concat")
    public Object badConcat(@RequestParam String field, @RequestParam String value) {
        String expr = field + " == '" + value + "'";
        //ruleid: AIK_java_spel_injection
        return parser.parseExpression(expr).getValue();
    }

    @GetMapping("/bad/standardContext")
    public Object badStandardContext(@RequestParam String userInput) {
        EvaluationContext context = new StandardEvaluationContext();
        //ruleid: AIK_java_spel_injection
        return parser.parseExpression(userInput).getValue(context);
    }


    @GetMapping("/bad/template")
    public Object badTemplate(@RequestParam String userInput) {
        //ruleid: AIK_java_spel_injection
        return parser.parseExpression(userInput, new TemplateParserContext()).getValue();
    }

    @GetMapping("/bad/setValue")
    public void badSetValue(@RequestParam String userInput, @RequestParam String newValue) {
        DummyObject dummy = new DummyObject();
        //ruleid: AIK_java_spel_injection
        parser.parseExpression(userInput).setValue(dummy, newValue);
    }


    @GetMapping("/safe/hardcoded")
    public Object safeHardcoded(@RequestParam String unused) {
        String safeExpr = "2 + 2 == 4";
        //ok: AIK_java_spel_injection
        return parser.parseExpression(safeExpr).getValue();
    }

    @GetMapping("/safe/simpleContext")
    public Object safeSimpleContext(@RequestParam String userInput) {

        EvaluationContext context = SimpleEvaluationContext.forReadOnlyDataBinding().build();
        
        try {
            //ok: AIK_java_spel_injection
            return parser.parseExpression(userInput).getValue(context);
        } catch (Exception e) {
            return "Blocked by SimpleEvaluationContext";
        }
    }

    @GetMapping("/safe/simpleContext2")
    public Object safeSimpleContext2(@RequestParam String userInput) {
        
        try {
            //ok: AIK_java_spel_injection
            return parser.parseExpression(userInput).getValue(SimpleEvaluationContext.forReadOnlyDataBinding().build());
        } catch (Exception e) {
            return "Blocked by SimpleEvaluationContext";
        }
    }

    @GetMapping("/safe/parameterized")
    public Object safeParameterized(@RequestParam String userInput) {
        StandardEvaluationContext context = new StandardEvaluationContext();
        
        context.setVariable("userVar", userInput);
        
        String safeExpr = "#userVar == 'expectedValue'";
        
        //ok: AIK_java_spel_injection
        return parser.parseExpression(safeExpr).getValue(context);
    }

    @GetMapping("/safe/propertyAccessors")
    public Object safePropertyAccessors(@RequestParam String userInput) {
        EvaluationContext context = SimpleEvaluationContext.forPropertyAccessors().build();
        //ok: AIK_java_spel_injection
        return parser.parseExpression(userInput).getValue(context);
    }

    @GetMapping("/safe/explicitPropagatorTest")
    public Object safeExplicitPropagatorTest(@RequestParam String userInput) {
        Expression expr = parser.parseExpression("T(java.lang.Runtime).getRuntime().exec(#var)");
        SimpleEvaluationContext context = SimpleEvaluationContext.forReadOnlyDataBinding().build();
        //ok: AIK_java_spel_injection
        return expr.getValue(context); 
    }

    @GetMapping("/bad/splitAssignment")
    public Object badSplitAssignment(@RequestParam String userInput) {
        Expression myExpression = parser.parseExpression(userInput);
        
        System.out.println("Preparing to evaluate expression...");
        
        //ruleid: AIK_java_spel_injection
        return myExpression.getValue(); 
    }

    @GetMapping("/bad/parseRaw")
    public Object badParseRaw(@RequestParam String userInput) {
        SpelExpressionParser spelParser = new SpelExpressionParser();
        //ruleid: AIK_java_spel_injection
        return spelParser.parseRaw(userInput).getValue();
    }

    @GetMapping("/bad/getValueType")
    public Class<?> badGetValueType(@RequestParam String userInput) {
        //ruleid: AIK_java_spel_injection
        return parser.parseExpression(userInput).getValueType();
    }

    @GetMapping("/bad/inlineStandardContext")
    public Object badInlineStandardContext(@RequestParam String userInput) {
        //ruleid: AIK_java_spel_injection
        return parser.parseExpression(userInput).getValue(new StandardEvaluationContext());
    }

    @GetMapping("/bad/setValueStandardContext")
    public void badSetValueStandardContext(
            @RequestParam String userInput,
            @RequestParam String newValue) {
        EvaluationContext context = new StandardEvaluationContext();
        DummyObject dummy = new DummyObject();
        //ruleid: AIK_java_spel_injection
        parser.parseExpression(userInput).setValue(context, dummy, newValue);
    }

    @GetMapping("/bad/setValueSplitExpression")
    public void badSetValueSplitExpression(
            @RequestParam String userInput,
            @RequestParam String newValue) {
        Expression expr = parser.parseExpression(userInput);
        DummyObject dummy = new DummyObject();
        //ruleid: AIK_java_spel_injection
        expr.setValue(dummy, newValue);
    }

    @GetMapping("/bad/expressionVariableStandardContext")
    public Object badExpressionVariableStandardContext(@RequestParam String userInput) {
        Expression expr = parser.parseExpression(userInput);
        EvaluationContext context = new StandardEvaluationContext();
        //ruleid: AIK_java_spel_injection
        return expr.getValue(context);
    }

    @GetMapping("/safe/getValueTypeSimpleContext")
    public Class<?> safeGetValueTypeSimpleContext(@RequestParam String userInput) {
        EvaluationContext context = SimpleEvaluationContext.forReadOnlyDataBinding().build();
        //ok: AIK_java_spel_injection
        return parser.parseExpression(userInput).getValueType(context);
    }

    @GetMapping("/safe/setValueSimpleContext")
    public void safeSetValueSimpleContext(
            @RequestParam String userInput,
            @RequestParam String newValue) {
        SimpleEvaluationContext context = SimpleEvaluationContext.forReadOnlyDataBinding().build();
        DummyObject dummy = new DummyObject();
        //ok: AIK_java_spel_injection
        parser.parseExpression(userInput).setValue(context, dummy, newValue);
    }

    @GetMapping("/safe/hardcodedStandardContext")
    public Object safeHardcodedStandardContext(@RequestParam String unused) {
        StandardEvaluationContext context = new StandardEvaluationContext();
        //ok: AIK_java_spel_injection
        return parser.parseExpression("1 + 1").getValue(context);
    }

    @GetMapping("/bad/stringFormat")
    public Object badStringFormat(@RequestParam String userInput) {
        String expr = String.format("#this == '%s'", userInput);
        //ruleid: AIK_java_spel_injection
        return parser.parseExpression(expr).getValue();
    }

    @GetMapping("/bad/parseRawStandardContext")
    public Object badParseRawStandardContext(@RequestParam String userInput) {
        //ruleid: AIK_java_spel_injection
        return parser.parseRaw(userInput).getValue(new StandardEvaluationContext());
    }

    @GetMapping("/bad/delegatedEval")
    public Object badDelegatedEval(@RequestParam String userInput) {
        return evaluateExpression(userInput);
    }

    private Object evaluateExpression(String expr) {
        //ruleid: AIK_java_spel_injection
        return parser.parseExpression(expr).getValue();
    }

    @GetMapping("/bad/crossMethodSplit")
    public Object badCrossMethodSplit(@RequestParam String userInput) {
        Expression expr = parseUserExpression(userInput);
        return runExpression(expr);
    }

    private Expression parseUserExpression(String input) {
        return parser.parseExpression(input);
    }

    private Object runExpression(Expression expr) {
        //ruleid: AIK_java_spel_injection
        return expr.getValue();
    }

    @GetMapping("/bad/mapGet")
    public Object badMapGet(@RequestParam Map<String, String> params) {
        String expr = params.get("expression");
        //ruleid: AIK_java_spel_injection
        return parser.parseExpression(expr).getValue();
    }

    @GetMapping("/bad/fieldStorage")
    public Object badFieldStorage(@RequestParam String userInput) {
        this.cachedExpr = userInput;
        //ruleid: AIK_java_spel_injection
        return parser.parseExpression(cachedExpr).getValue();
    }

    @GetMapping("/bad/standardContextWithRoot")
    public Object badStandardContextWithRoot(
            @RequestParam String userInput,
            @RequestParam String rootName) {
        Object root = new Object();
        //ruleid: AIK_java_spel_injection
        return parser.parseExpression(userInput).getValue(new StandardEvaluationContext(root));
    }

    @GetMapping("/bad/standardContextCrossMethod")
    public Object badStandardContextCrossMethod(@RequestParam String userInput) {
        Expression expr = parser.parseExpression(userInput);
        return evaluateWithStandardContext(expr);
    }

    private EvaluationContext createStandardContext() {
        return new StandardEvaluationContext();
    }

    private Object evaluateWithStandardContext(Expression expr) {
        EvaluationContext ctx = createStandardContext();
        //ruleid: AIK_java_spel_injection
        return expr.getValue(ctx);
    }

    @GetMapping("/bad/fieldStandardContext")
    public Object badFieldStandardContext(@RequestParam String userInput) {
        //ruleid: AIK_java_spel_injection
        return parser.parseExpression(userInput).getValue(powerContext);
    }

    @GetMapping("/bad/requestParameter")
    public Object badRequestParameter(HttpServletRequest request) {
        String userInput = request.getParameter("expr");
        //ruleid: AIK_java_spel_injection
        return parser.parseExpression(userInput).getValue();
    }

    @GetMapping("/safe/simpleContextWithStandardInScope")
    public Object safeSimpleContextWithStandardInScope(@RequestParam String userInput) {
        StandardEvaluationContext unusedPower = new StandardEvaluationContext();
        EvaluationContext ctx = SimpleEvaluationContext.forReadOnlyDataBinding().build();
        //ok: AIK_java_spel_injection
        return parser.parseExpression(userInput).getValue(ctx);
    }

    @GetMapping("/safe/simpleContextParamAtSink")
    public Object safeSimpleContextParamAtSink(
            SimpleEvaluationContext userCtx,
            @RequestParam String userInput) {
        //ok: AIK_java_spel_injection
        return parser.parseExpression(userInput).getValue(userCtx);
    }

    @GetMapping("/safe/expressionSimpleContextTyped")
    public Object safeExpressionSimpleContextTyped(@RequestParam String userInput) {
        Expression expr = parser.parseExpression(userInput);
        SimpleEvaluationContext context = SimpleEvaluationContext.forReadOnlyDataBinding().build();
        //ok: AIK_java_spel_injection
        return expr.getValue(context);
    }

    @GetMapping("/safe/expressionSimpleContextInline")
    public Object safeExpressionSimpleContextInline(@RequestParam String userInput) {
        Expression expr = parser.parseExpression(userInput);
        //ok: AIK_java_spel_injection
        return expr.getValue(SimpleEvaluationContext.forReadOnlyDataBinding().build());
    }

    @GetMapping("/safe/simpleContextCrossMethod")
    public Object safeSimpleContextCrossMethod(@RequestParam String userInput) {
        Expression expr = parser.parseExpression(userInput);
        return evaluateWithSimpleContext(expr);
    }

    private EvaluationContext createSimpleContext() {
        return SimpleEvaluationContext.forReadOnlyDataBinding().build();
    }

    private Object evaluateWithSimpleContext(Expression expr) {
        EvaluationContext ctx = createSimpleContext();
        //ok: AIK_java_spel_injection
        return expr.getValue(ctx);
    }

    @GetMapping("/safe/ternarySimpleContextOnly")
    public Object safeTernarySimpleContextOnly(
            @RequestParam String userInput,
            @RequestParam boolean unused) {
        EvaluationContext ctx = unused
                ? SimpleEvaluationContext.forReadOnlyDataBinding().build()
                : SimpleEvaluationContext.forPropertyAccessors().build();
        //ok: AIK_java_spel_injection
        return parser.parseExpression(userInput).getValue(ctx);
    }

    private String cachedExpr;
    private final StandardEvaluationContext powerContext = new StandardEvaluationContext();

    public static class DummyObject {
        public String property;
    }
}