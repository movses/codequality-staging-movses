package com.example;

import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import javax.xml.xpath.XPath;
import javax.xml.xpath.XPathFactory;
import org.w3c.dom.Document;

public class XPathInjectionTest {

    public void vulnerableGetParameter(HttpServletRequest request, Document doc) throws Exception {
        String input = request.getParameter("name");
        XPathFactory xpf = XPathFactory.newInstance();
        XPath xp = xpf.newXPath();
        String expression = "/Employees/Employee[@name='" + input + "']";
    // ruleid: AIK_java_xpath_injection
        xp.evaluate(expression, doc);
    }

    public void vulnerableGetHeader(HttpServletRequest request, Document doc) throws Exception {
        String token = request.getHeader("X-User-Token");
        XPathFactory xpf = XPathFactory.newInstance();
        XPath xp = xpf.newXPath();
        String expr = "/root/user[@token='" + token + "']";
    // ruleid: AIK_java_xpath_injection
        xp.evaluate(expr, doc);
    }

    public void vulnerableGetParameterValues(HttpServletRequest request, Document doc) throws Exception {
        String[] values = request.getParameterValues("role");
        if (values != null && values.length > 0) {
            XPathFactory xpf = XPathFactory.newInstance();
            XPath xp = xpf.newXPath();
    // ruleid: AIK_java_xpath_injection
            xp.evaluate("/data/item[@role='" + values[0] + "']", doc);
        }
    }

    public void vulnerableCompile(HttpServletRequest request) throws Exception {
        String input = request.getParameter("filter");
        XPathFactory xpf = XPathFactory.newInstance();
        XPath xp = xpf.newXPath();
    // ruleid: AIK_java_xpath_injection
        xp.compile("/records/record[@id='" + input + "']");
    }

    public void vulnerableGetQueryString(HttpServletRequest request, Document doc) throws Exception {
        String qs = request.getQueryString();
        XPathFactory xpf = XPathFactory.newInstance();
        XPath xp = xpf.newXPath();
    // ruleid: AIK_java_xpath_injection
        xp.evaluate("/items/item[contains(@q,'" + qs + "')]", doc);
    }

    public void vulnerableMultiStep(HttpServletRequest request, Document doc) throws Exception {
        String raw = request.getParameter("id");
        String normalized = raw.trim();
        String expression = "/Catalog/Book[@id='" + normalized + "']";
        XPathFactory xpf = XPathFactory.newInstance();
        XPath xp = xpf.newXPath();
    // ruleid: AIK_java_xpath_injection
        xp.evaluate(expression, doc);
    }

    public void safeHardcodedExpression(Document doc) throws Exception {
        XPathFactory xpf = XPathFactory.newInstance();
        XPath xp = xpf.newXPath();
 // ok: AIK_java_xpath_injection
        xp.evaluate("/Employees/Employee[@active='true']", doc);
    }

    public void safeSanitizedInput(HttpServletRequest request, Document doc) throws Exception {
        String raw = request.getParameter("name");
        String safe = raw.replaceAll("[^a-zA-Z0-9]", "");
        XPathFactory xpf = XPathFactory.newInstance();
        XPath xp = xpf.newXPath();
 // ok: AIK_java_xpath_injection
        xp.evaluate("/Employees/Employee[@name='" + safe + "']", doc);
    }

    public void XPath(HttpServletRequest request, Document doc) throws Exception {
        String input = request.getParameter("id");
        XPathFactory xpf = XPathFactory.newInstance();
        XPath xp = xpf.newXPath();
        javax.xml.xpath.XPathVariableResolver resolver = qname -> {
            if (qname.getLocalPart().equals("id")) return input;
            return null;
        };
        xp.setXPathVariableResolver(resolver);
// ok: AIK_java_xpath_injection
        xp.evaluate("/Employees/Employee[@emplid=$id]", doc);
    }
}