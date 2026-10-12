import javax.servlet.ServletException;
import javax.servlet.annotation.WebServlet;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import java.io.IOException;

@WebServlet("/vulnerable")
public class VulnerableServlet extends HttpServlet {
    private void sendResponse(HttpServletResponse res, String message) throws IOException {
        res.addHeader(HttpHeaders.CACHE_CONTROL, NO_CACHE_NO_STORE); // HTTP 1.1
        res.addHeader(HttpHeaders.PRAGMA, NO_CACHE); // HTTP 1.0
        res.addHeader(HttpHeaders.EXPIRES, "0"); // Proxies
        res.setContentType("text/html");
        // ruleid: AIK_java_servletresponse-writer-xss
        res.getWriter().write("hi" + message);
        res.setStatus(HttpServletResponse.SC_OK);
        res.getOutputStream().close();
    }

    protected void doPost(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        response.setContentType("text/html");
        String paramValue = request.getParameter("param");
        // ruleid: AIK_java_servletresponse-writer-xss
        PrintWriter out = response.getWriter();
        out.print(paramValue);
    }

    protected void doPost3(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        response.setContentType("application/json");
        String paramValue = request.getParameter("param");
        // ok: AIK_java_servletresponse-writer-xss
        PrintWriter out = response.getWriter();
        out.print(paramValue);
    }

     protected void doPost4(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        response.setContentType("application/json;charset=utf-8");
        String paramValue = request.getParameter("param");
        // ok: AIK_java_servletresponse-writer-xss
        PrintWriter out = response.getWriter();
        out.print(paramValue);
    }


    protected void doPost4(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        response.setContentType("application/vnd.ms-excel");
        String paramValue = request.getParameter("param");
        // ok: AIK_java_servletresponse-writer-xss
        PrintWriter out = response.getWriter();
        out.print(paramValue);
    }

    protected void doPost6(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        response.setContentType("application/vnd.ms-excel");
        String paramValue = request.getParameter("param");
        // ok: AIK_java_servletresponse-writer-xss
        PrintWriter out = response.getWriter();
        response.setHeader("Content-Desposition","attachment; filename=downloaded.pdf");
        out.print(paramValue);
    }

    protected void doPost4(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        response.setContentType("application/json"); // without charset
        String paramValue = request.getParameter("param");
        // ok: AIK_java_servletresponse-writer-xss
        PrintWriter out = response.getWriter();
        out.print(paramValue);
    }


    protected void doPost7(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        String paramValue = request.getParameter("param");
        // ruleid: AIK_java_servletresponse-writer-xss
        PrintWriter out = response.getWriter();
        response.setHeader("Content-Desposition","inline"); // inline is bad, should always trigger.
        out.print(paramValue);
    }

    protected void doPost2(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        String paramValue = request.getParameter("param");
        // ruleid: AIK_java_servletresponse-writer-xss
        PrintWriter out = response.getWriter();
        out.print(paramValue);
    }
}

public class ResponseUtil {
    public void Respond(HttpServletRequest request, HttpServletResponse response) {
        String name = request.getParameter("name");
        // ruleid: AIK_java_servletresponse-writer-xss
        response.getWriter().write("hi" + name);
    }
}

public class ResponseUtil {
    public void Respond(HttpServletRequest request, HttpServletResponse response) {
        String name = request.getParameter("name");
        // ok: AIK_java_servletresponse-writer-xss
        response.getWriter().write("hi" + org.owasp.ESAPI.encode().encodeForHTML(name));
        // ok: AIK_java_servletresponse-writer-xss
        response.getWriter().write("hi" + org.owasp.encoder.Encode.forJavaScript(name));
        // ok: AIK_java_servletresponse-writer-xss
        response.getWriter().write("hi" + org.owasp.encoder.Encode.forHtml(name));
        // ok: AIK_java_servletresponse-writer-xss
        response.getWriter().write("hi" + Encode.forJavaScript(name));
        // ok: AIK_java_servletresponse-writer-xss
        response.getWriter().write("hi" + Encode.forHtml(name));
    }
}

public class ResponseUtil {
    public void Respond(HttpServletRequest request, HttpServletResponse response) {
        String name = request.getParameter("name");
        // ok: AIK_java_servletresponse-writer-xss
        response.getWriter().write("hi" + HtmlEntityEncoder.encodeXSS(name));
    }
}