package com.example;

import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;

import java.util.Scanner;
import java.io.*;

import javax.xml.namespace.QName;
import javax.xml.xpath.*;
import java.util.Set;
import java.util.regex.Pattern;

import org.w3c.dom.Document;
import org.w3c.dom.Node;
import org.w3c.dom.NodeList;

import org.owasp.esapi.ESAPI;
import org.apache.commons.text.StringEscapeUtils;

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

    public Node lambdaResolver(Document doc, HttpServletRequest req)
            throws XPathExpressionException {
        final String user = req.getParameter("user");

        XPath xpath = XPathFactory.newInstance().newXPath();
        xpath.setXPathVariableResolver(name -> {
            if ("user".equals(name.getLocalPart())) {
                return user;
            }
            throw new IllegalArgumentException("Unknown variable: " + name);
        });
// ok: AIK_java_xpath_injection
        return (Node) xpath.compile("//user[name/text()=$user]")
                .evaluate(doc, XPathConstants.NODE);
    }

    public NodeList mapBackedResolver(Document doc, HttpServletRequest req)
            throws XPathExpressionException {
        Map<String, Object> bindings = new HashMap<>();
        bindings.put("role", req.getParameter("role"));
        bindings.put("status", req.getParameter("status"));

        String role = req.getParameter("role");
        String status = req.getParameter("status");

        XPath xpath = XPathFactory.newInstance().newXPath();
        xpath.setXPathVariableResolver(name -> {
            Object value = bindings.get(name.getLocalPart());
            if (value == null) {
                throw new IllegalArgumentException(
                        "Unbound variable: " + name.getLocalPart());
            }
            return value;
        });
// ok: AIK_java_xpath_injection
        XPathExpression expr = xpath.compile(
                "//user[@role='" + role + "' and @status='" + status + "']");
        return (NodeList) expr.evaluate(doc, XPathConstants.NODESET);
    }
}

class VulnScannerEvaluate {
    void searchUserByScannedInput(Document doc) throws Exception {
        Scanner sc = new Scanner(System.in);
        String expr = sc.nextLine();
        // ruleid: AIK_java_xpath_injection
        XPathFactory.newInstance().newXPath().evaluate(expr, doc);
    }
}

class VulnBufferedReaderEvaluate {
    void searchUserByBufferedInput(Document doc) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        String expr = br.readLine();
        // ruleid: AIK_java_xpath_injection
        XPathFactory.newInstance().newXPath().evaluate(expr, doc);
    }
}

class VulnConsoleEvaluate {
    void searchUserByConsoleInput(Document doc) throws Exception {
        String expr = System.console().readLine();
        // ruleid: AIK_java_xpath_injection
        XPathFactory.newInstance().newXPath().evaluate(expr, doc);
    }
}

class VulnScannerCompile {
    void compileExpressionFromScannedInput() throws Exception {
        Scanner sc = new Scanner(System.in);
        String expr = sc.nextLine();
        // ruleid: AIK_java_xpath_injection
        XPathFactory.newInstance().newXPath().compile(expr);
    }
}

class VulnBufferedReaderCompile {
    void compileExpressionFromBufferedInput() throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        String expr = br.readLine();
        // ruleid: AIK_java_xpath_injection
        XPathFactory.newInstance().newXPath().compile(expr);
    }
}

class VulnConsoleCompile {
    void compileExpressionFromConsoleInput() throws Exception {
        String expr = System.console().readLine();
        // ruleid: AIK_java_xpath_injection
        XPathFactory.newInstance().newXPath().compile(expr);
    }
}

class VulnConcatEvaluate {
    void searchUserByNameWithConcatenatedInput(Document doc) throws Exception {
        Scanner sc = new Scanner(System.in);
        String expr = "/users/user[@name='" + sc.nextLine() + "']";
        // ruleid: AIK_java_xpath_injection
        XPathFactory.newInstance().newXPath().evaluate(expr, doc);
    }
}

class VulnStringFormatEvaluate {
    void searchUserByIdWithFormattedInput(Document doc) throws Exception {
        Scanner sc = new Scanner(System.in);
        String expr = String.format("/users/user[@id='%s']", sc.nextLine());
        // ruleid: AIK_java_xpath_injection
        XPathFactory.newInstance().newXPath().evaluate(expr, doc);
    }
}

class VulnReassignment {
    void searchBookByTitleWithBufferedInput(Document doc) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        String base = "/store/book";
        String expr = base + "[@title='" + br.readLine() + "']";
        // ruleid: AIK_java_xpath_injection
        XPathFactory.newInstance().newXPath().evaluate(expr, doc);
    }
}

class VulnInterprocedural {
    XPathExpression compileExpressionFromRawInput(String raw) throws Exception {
        // ruleid: AIK_java_xpath_injection
        return XPathFactory.newInstance().newXPath().compile(raw);
    }

    void forwardScannedInputToCompiler() throws Exception {
        Scanner sc = new Scanner(System.in);
        compileExpressionFromRawInput(sc.nextLine());
    }
}

class VulnTernary {
    void searchWithConditionalUserInput(Document doc, boolean useInput) throws Exception {
        Scanner sc = new Scanner(System.in);
        String input = sc.nextLine();
        String expr = useInput ? input : "/default/path";
        // ruleid: AIK_java_xpath_injection
        XPathFactory.newInstance().newXPath().evaluate(expr, doc);
    }
    void searchBookByTitleWithBufferedInput(java.util.Date date) throws Exception {
        // ok: AIK_java_xpath_injection
        XPathFactory.newInstance().newXPath().evaluate(date, "doc");
    }
    void searchBookByTitleWithBufferedInput(java.sql.Date date) throws Exception {
        // ok: AIK_java_xpath_injection
        XPathFactory.newInstance().newXPath().evaluate(date, "doc");
    }
    void searchBookByTitleWithBufferedInput(java.time.LocalDate date) throws Exception {
        // ok: AIK_java_xpath_injection
        XPathFactory.newInstance().newXPath().evaluate(date, "doc");
    }
    void searchBookByTitleWithBufferedInput(java.time.LocalDateTime date) throws Exception {
        // ok: AIK_java_xpath_injection
        XPathFactory.newInstance().newXPath().evaluate(date, "doc");
    }
    void searchBookByTitleWithBufferedInput(java.time.ZonedDateTime date) throws Exception {
        // ok: AIK_java_xpath_injection
        XPathFactory.newInstance().newXPath().evaluate(date, "doc");
    }
    void searchBookByTitleWithBufferedInput(java.time.Instant date) throws Exception {
        // ok: AIK_java_xpath_injection
        XPathFactory.newInstance().newXPath().evaluate(date, "doc");
    }
}

class XPathIntrafileScannerReturn {
    private String readSearchTerm() {
        Scanner sc = new Scanner(System.in);
        return sc.nextLine();
    }

    void searchByReturnedScannerInput(Document doc) throws Exception {
        String term = readSearchTerm();
        String expr = "/users/user[@name='" + term + "']";
        // ruleid: AIK_java_xpath_injection
        XPathFactory.newInstance().newXPath().evaluate(expr, doc);
    }
}

class XPathIntrafileReaderReturn {
    private String readExpressionFragment() throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        return br.readLine();
    }

    void searchByReturnedReaderInput(Document doc) throws Exception {
        String fragment = readExpressionFragment();
        String expression = "/Employees/Employee[@name='" + fragment + "']";
        // ruleid: AIK_java_xpath_injection
        XPathFactory.newInstance().newXPath().evaluate(expression, doc);
    }
}

class XPathIntrafileConsoleReturn {
    private String readConsoleFilter() {
        return System.console().readLine();
    }

    void compileFromReturnedConsoleInput() throws Exception {
        String filter = readConsoleFilter();
        // ruleid: AIK_java_xpath_injection
        XPathFactory.newInstance().newXPath().compile("/records/record[@id='" + filter + "']");
    }
}

class XPathIntrafileSafeBuilder {
    private String buildStaticQuery() {
        return "/Employees/Employee[@active='true']";
    }

    void searchBySafeReturnedExpression(Document doc) throws Exception {
        String expression = buildStaticQuery();
        // ok: AIK_java_xpath_injection
        XPathFactory.newInstance().newXPath().evaluate(expression, doc);
    }
}