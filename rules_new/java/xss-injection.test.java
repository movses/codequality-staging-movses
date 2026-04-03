import javax.servlet.ServletException;
import javax.servlet.annotation.WebServlet;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import java.io.IOException;

@WebServlet("/vulnerable")
public class VulnerableServlet extends HttpServlet {
    protected void doGet(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        response.setContentType("text/html");

        String action = request.getParameter("action");
        String param = request.getParameter("param");

        if ("echo".equals(action)) {
            // ruleid: AIK_xss_injection
            response.getOutputStream().print(param);
        } else if ("echoWithSuffix".equals(action)) {
            // ruleid: AIK_xss_injection
            response.getOutputStream().print(param + "test");
        } else if ("hardcoded".equals(action)) {
            // ok: AIK_xss_injection
            response.getOutputStream().print("hardcoded");
        }
    }

    private void sendResponse(HttpServletResponse res, String message) throws IOException {
        res.addHeader(HttpHeaders.CACHE_CONTROL, NO_CACHE_NO_STORE); // HTTP 1.1
        res.addHeader(HttpHeaders.PRAGMA, NO_CACHE); // HTTP 1.0
        res.addHeader(HttpHeaders.EXPIRES, "0"); // Proxies
        // ruleid: AIK_xss_injection
        res.getOutputStream().write(message.getBytes(StandardCharsets.UTF_8));
        res.setContentType("text/html");
        res.setStatus(HttpServletResponse.SC_OK);
        res.getOutputStream().close();
    }

    private void sendResponse(HttpServletResponse res, String message) throws IOException {
        res.addHeader(HttpHeaders.CACHE_CONTROL, NO_CACHE_NO_STORE); // HTTP 1.1
        res.addHeader(HttpHeaders.PRAGMA, NO_CACHE); // HTTP 1.0
        res.addHeader(HttpHeaders.EXPIRES, "0"); // Proxies
        // ok: AIK_xss_injection
        res.getOutputStream().write(message.getBytes(StandardCharsets.UTF_8));
        res.setContentType("application/json");
        res.setStatus(HttpServletResponse.SC_OK);
        res.getOutputStream().close();
    }

    protected void doPost(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        response.setContentType("text/html");
        String paramValue = request.getParameter("param");
        PrintWriter out = response.getWriter();
        // todoruleid: AIK_xss_injection
        out.print(paramValue);
    }

    @GetMapping("/vulnerable-xss")
	public String greet(@RequestParam(value = "name", required = false, defaultValue = "John Doe") String name) {
        // ruleid: AIK_xss_injection
		return "{\"greetings\": \"Hello! " + name + "\"}";
	}
}

public class ResponseUtil {
    public void Respond(String message, HttpServletResponse response) throws IOException {
        response.setContentType("text/html");
        PrintWriter out = response.getWriter();
        // todoruleid: AIK_xss_injection
        out.print(message);
    }
}
