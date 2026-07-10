import java.io.FileInputStream;
import java.io.StringReader;
import javax.servlet.http.HttpServletRequest;
import javax.xml.transform.Transformer;
import javax.xml.transform.TransformerException;
import javax.xml.transform.TransformerFactory;
import javax.xml.transform.stream.StreamResult;
import javax.xml.transform.stream.StreamSource;

public class XsltTransformTest {

    private String transform(String xml, String xsl) throws TransformerException {
        StringBuilder buffer = new StringBuilder();
        Transformer trans = TransformerFactory.newInstance()
    // ruleid: AIK_java_xml_XsltTransform
            .newTransformer(new StreamSource(new StringReader(xsl)));
    // ruleid: AIK_java_xml_XsltTransform
        trans.transform(new StreamSource(new StringReader(xml)), new StreamResult(buffer));
        return buffer.toString();
    }

    private String transformWithVariable(String xml, String xsl) throws TransformerException {
        StringBuilder buffer = new StringBuilder();
        StreamSource xslSource = new StreamSource(new StringReader(xsl));
        TransformerFactory factory = TransformerFactory.newInstance();
	    // ruleid: AIK_java_xml_XsltTransform
        Transformer trans = factory.newTransformer(xslSource);
	    // ruleid: AIK_java_xml_XsltTransform
        trans.transform(new StreamSource(new StringReader(xml)), new StreamResult(buffer));
        return buffer.toString();
    }

    private String transformFromRequest(HttpServletRequest request) throws Exception {
        String xsl = request.getParameter("xsl");
        String xml = request.getParameter("xml");
        StringBuilder buffer = new StringBuilder();
        TransformerFactory factory = TransformerFactory.newInstance();
    // ruleid: AIK_java_xml_XsltTransform
        Transformer trans = factory.newTransformer(new StreamSource(new StringReader(xsl)));
    // ruleid: AIK_java_xml_XsltTransform
        trans.transform(new StreamSource(new StringReader(xml)), new StreamResult(buffer));
        return buffer.toString();
    }

    private String transformFromFile(String path) throws Exception {
        TransformerFactory factory = TransformerFactory.newInstance();
    // ruleid: AIK_java_xml_XsltTransform
        Transformer trans = factory.newTransformer(new StreamSource(new FileInputStream(path)));
        StringBuilder buffer = new StringBuilder();
    // ruleid: AIK_java_xml_XsltTransform
        trans.transform(new StreamSource(new FileInputStream(path)), new StreamResult(buffer));
        return buffer.toString();
    }

    class ResourcePath {
        String base = "/templates/";
        String transformFromResource(String name) throws Exception {
            TransformerFactory factory = TransformerFactory.newInstance();
            Transformer trans = factory.newTransformer(
    // ruleid: AIK_java_xml_XsltTransform
                new StreamSource(getClass().getResourceAsStream(base + name)));
            StringBuilder buffer = new StringBuilder();
            trans.transform(
    // ruleid: AIK_java_xml_XsltTransform
                new StreamSource(getClass().getResourceAsStream(base + name)),
                new StreamResult(buffer));
            return buffer.toString();
        }
    }

    private String transformHardcoded() throws TransformerException {
        StringBuilder buffer = new StringBuilder();
        Transformer trans = TransformerFactory.newInstance()
// ok: AIK_java_xml_XsltTransform
            .newTransformer(new StreamSource(new StringReader("<xsl:stylesheet version='1.0'/>")));
        trans.transform(new StreamSource(new StringReader("<root/>")), new StreamResult(buffer));
        return buffer.toString();
    }
}
