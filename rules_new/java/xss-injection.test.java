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

    protected void doPost(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        response.setContentType("text/html");
        String paramValue = request.getParameter("param");
        // todoruleid: AIK_xss_injection
        PrintWriter out = response.getWriter();
        out.print(paramValue);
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
