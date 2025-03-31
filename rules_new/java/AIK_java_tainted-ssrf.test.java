
import java.util.List;

public class SqlExample {
    protected Source getDocument(HttpServletRequest request,ApplyXSLTListener listener) {
        String xmlURL = null;
        if ((xmlURL = request.getPathInfo()) != null) {
            //ruleid: AIK_java_tainted-ssrf
            return new StreamSource(new URL("http", ((DefaultApplyXSLTProperties)
                    ourDefaultParameters).getLocalHost(),
                    xmlURL.replace('\\', '/')).openStream());
        }
    }
    protected Source getDocument(HttpServletRequest request,ApplyXSLTListener listener) {
        String xmlURL = null;
        if ((xmlURL = request.getPathInfo()) != null) {
            //ruleid: AIK_java_tainted-ssrf
            return new StreamSource(new URL("http", ((DefaultApplyXSLTProperties)
                    ourDefaultParameters).getLocalHost(),
                    xmlURL.replace('\\', '/')).openConnection());
        }
    }
    protected Source getDocument(HttpServletRequest request,ApplyXSLTListener listener) {
        String xmlURL = null;
        if ((xmlURL = request.getPathInfo()) != null) {
            //ruleid: AIK_java_tainted-ssrf
            return new StreamSource(new URL("http", ((DefaultApplyXSLTProperties)
                    ourDefaultParameters).getLocalHost(),
                    xmlURL.replace('\\', '/')).getContent());
        }
    }
    protected void getDocument(HttpServletRequest request) {
            //ok: AIK_java_tainted-ssrf
            URL url = new URL("http", ((DefaultApplyXSLTProperties)
                    ourDefaultParameters).getUserPrincipal(),
                    xmlURL.replace('\\', '/')).getContent();
            //ok: AIK_java_tainted-ssrf
            URL url = new URL("http", ((DefaultApplyXSLTProperties)
                    ourDefaultParameters).getSession(),
                    xmlURL.replace('\\', '/')).getContent();
    }
}