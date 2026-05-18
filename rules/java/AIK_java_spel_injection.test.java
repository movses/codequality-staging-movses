package com.example.speltest;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.expression.EvaluationContext;
import org.springframework.expression.ExpressionParser;
import org.springframework.expression.Expression;
import org.springframework.expression.common.TemplateParserContext;
import org.springframework.expression.spel.standard.SpelExpressionParser;
import org.springframework.expression.spel.support.SimpleEvaluationContext;
import org.springframework.expression.spel.support.StandardEvaluationContext;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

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

    public static class DummyObject {
        public String property;
    }
}