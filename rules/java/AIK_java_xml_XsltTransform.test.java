import java.io.FileInputStream;
import java.io.StringReader;
import javax.servlet.http.HttpServletRequest;
import javax.xml.XMLConstants;
import javax.xml.transform.Transformer;
import javax.xml.transform.TransformerException;
import javax.xml.transform.TransformerFactory;
import javax.xml.transform.stream.StreamResult;
import javax.xml.transform.stream.StreamSource;

public class XsltTransformTest {

  private String transform(String xml, String xsl) throws TransformerException {
    StringBuilder buffer = new StringBuilder();
    Transformer trans = TransformerFactory
      .newInstance()
      // ruleid: AIK_java_xml_XsltTransform
      .newTransformer(new StreamSource(new StringReader(xsl)));
    trans.transform(
      new StreamSource(new StringReader(xml)),
      new StreamResult(buffer)
    );
    return buffer.toString();
  }

  private String transformWithVariable(String xml, String xsl)
    throws TransformerException {
    StringBuilder buffer = new StringBuilder();
    StreamSource xslSource = new StreamSource(new StringReader(xsl));
    TransformerFactory factory = TransformerFactory.newInstance();
    // ruleid: AIK_java_xml_XsltTransform
    Transformer trans = factory.newTransformer(xslSource);
    trans.transform(
      new StreamSource(new StringReader(xml)),
      new StreamResult(buffer)
    );
    return buffer.toString();
  }

  private String transformFromRequest(HttpServletRequest request)
    throws Exception {
    String xsl = request.getParameter("xsl");
    String xml = request.getParameter("xml");
    StringBuilder buffer = new StringBuilder();
    TransformerFactory factory = TransformerFactory.newInstance();
    Transformer trans = factory.newTransformer(
    // ruleid: AIK_java_xml_XsltTransform
      new StreamSource(new StringReader(xsl))
    );
    trans.transform(
      new StreamSource(new StringReader(xml)),
      new StreamResult(buffer)
    );
    return buffer.toString();
  }

  public void transform(Socket socket, String inputXml) throws Exception {
    StreamSource xslt = new StreamSource(socket.getInputStream());
    StreamSource xml = new StreamSource(new StringReader(inputXml));
    StringWriter result = new StringWriter();
    TransformerFactory factory = TransformerFactory.newInstance();

    // ruleid: AIK_java_xml_XsltTransform
    factory.newTransformer(xslt).transform(xml, new StreamResult(result));

    // ok: AIK_java_xml_XsltTransform
    factory.setFeature(XMLConstants.FEATURE_SECURE_PROCESSING, true);
    factory.newTransformer(xslt).transform(xml, new StreamResult(result));
  }

  private String transformFromFile(String path) throws Exception {
    TransformerFactory factory = TransformerFactory.newInstance();
    Transformer trans = factory.newTransformer(
    // ruleid: AIK_java_xml_XsltTransform
      new StreamSource(new FileInputStream(path))
    );
    StringBuilder buffer = new StringBuilder();
    trans.transform(
      new StreamSource(new FileInputStream(path)),
      new StreamResult(buffer)
    );
    return buffer.toString();
  }

  class ResourcePath {

    String base = "/templates/";

    String transformFromResource(String name) throws Exception {
      TransformerFactory factory = TransformerFactory.newInstance();
      Transformer trans = factory.newTransformer(
        // ruleid: AIK_java_xml_XsltTransform
        new StreamSource(getClass().getResourceAsStream(base + name))
      );
      StringBuilder buffer = new StringBuilder();
      trans.transform(
        new StreamSource(getClass().getResourceAsStream(base + name)),
        new StreamResult(buffer)
      );
      return buffer.toString();
    }
  }

  private String transformHardcoded() throws TransformerException {
    StringBuilder buffer = new StringBuilder();
    Transformer trans = TransformerFactory
      .newInstance()
      // ok: AIK_java_xml_XsltTransform
      .newTransformer(
        new StreamSource(new StringReader("<xsl:stylesheet version='1.0'/>"))
      );
    trans.transform(
      new StreamSource(new StringReader("<root/>")),
      new StreamResult(buffer)
    );
    return buffer.toString();
  }

  void viaFactoryVar(Socket socket) throws Exception {
    StreamSource xslt = new StreamSource(socket.getInputStream());
    TransformerFactory factory = TransformerFactory.newInstance();
    // ruleid: AIK_java_xml_XsltTransform
    factory.newTransformer(xslt).transform(null, null);
  }

  void viaNewTemplates(Socket socket) throws Exception {
    StreamSource xslt = new StreamSource(socket.getInputStream());
    TransformerFactory factory = TransformerFactory.newInstance();
    // ruleid: AIK_java_xml_XsltTransform
    factory.newTemplates(xslt).newTransformer().transform(null, null);
  }

  void chainedNewTransformer(Socket socket) throws Exception {
    StreamSource xslt = new StreamSource(socket.getInputStream());
    // ruleid: AIK_java_xml_XsltTransform
    TransformerFactory.newInstance().newTransformer(xslt).transform(null, null);
  }

  void chainedNewTemplates(Socket socket) throws Exception {
    StreamSource xslt = new StreamSource(socket.getInputStream());
    TransformerFactory
      .newInstance()
    // ruleid: AIK_java_xml_XsltTransform
      .newTemplates(xslt)
      .newTransformer()
      .transform(null, null);
  }

  void externalAccessDisabledStillBad(Socket socket) throws Exception {
    StreamSource xslt = new StreamSource(socket.getInputStream());
    TransformerFactory factory = TransformerFactory.newInstance();
    factory.setAttribute(javax.xml.XMLConstants.ACCESS_EXTERNAL_DTD, "");
    factory.setAttribute(javax.xml.XMLConstants.FEATURE_SECURE_PROCESSING, "");
    // ruleid: AIK_java_xml_XsltTransform
    factory.newTransformer(xslt).transform(null, null);
  }

  void secureProcessingFalse(Socket socket) throws Exception {
    StreamSource xslt = new StreamSource(socket.getInputStream());
    TransformerFactory factory = TransformerFactory.newInstance();
    factory.setFeature(javax.xml.XMLConstants.FEATURE_SECURE_PROCESSING, false);
    // ruleid: AIK_java_xml_XsltTransform
    factory.newTransformer(xslt).transform(null, null);
  }
}

public class XsltSanitizerHits {

  void secureProcessingConstant(Socket socket) throws Exception {
    // ok: AIK_java_xml_XsltTransform
    StreamSource xslt = new StreamSource(socket.getInputStream());
    TransformerFactory factory = TransformerFactory.newInstance();
    factory.setFeature(XMLConstants.FEATURE_SECURE_PROCESSING, true);
    factory.newTransformer(xslt).transform(null, null);
  }

  void secureProcessingStringUri(Socket socket) throws Exception {
    // ok: AIK_java_xml_XsltTransform
    StreamSource xslt = new StreamSource(socket.getInputStream());
    TransformerFactory factory = TransformerFactory.newInstance();
    factory.setFeature(
      "http://javax.xml.XMLConstants/feature/secure-processing",
      true
    );
    factory.newTransformer(xslt).transform(null, null);
  }
}
