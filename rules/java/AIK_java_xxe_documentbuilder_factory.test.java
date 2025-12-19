import java.io.FileInputStream;
import java.io.IOException;
import java.io.InputStream;
import javax.xml.parsers.DocumentBuilder;
import javax.xml.parsers.DocumentBuilderFactory;
import javax.xml.parsers.ParserConfigurationException;
import org.w3c.dom.Document;
import org.xml.sax.SAXException;


public class Main {
    public static void main(String[] args) throws ParserConfigurationException, IOException, SAXException {
        InputStream inputStream = new FileInputStream(args[1]);
        parseXML(inputStream);
    }

    public static Document parseXML(InputStream xmlInputStream) throws ParserConfigurationException, IOException, SAXException {
        DocumentBuilderFactory dbFactory = DocumentBuilderFactory.newInstance();
        DocumentBuilder builder = dbFactory.newDocumentBuilder();
        // ruleid: AIK_java_xxe_documentbuilder_factory
        return builder.parse(xmlInputStream);
    }

    public static Document parseXMLSafe(InputStream xmlInputStream) throws ParserConfigurationException, IOException, SAXException {
        DocumentBuilderFactory dbFactory = DocumentBuilderFactory.newInstance();
        dbFactory.setFeature("http://apache.org/xml/features/disallow-doctype-decl", "");
        DocumentBuilder builder = dbFactory.newDocumentBuilder();
        // ok: AIK_java_xxe_documentbuilder_factory
        return builder.parse(xmlInputStream);
    }

    public static Document parseXMLSafe2(InputStream xmlInputStream) throws ParserConfigurationException, IOException, SAXException {
        DocumentBuilderFactory dbFactory = DocumentBuilderFactory.newInstance();
        dbFactory.setFeature("http://javax.xml.XMLConstants/property/accessExternalDTD", "");
        DocumentBuilder builder = dbFactory.newDocumentBuilder();
        // ok: AIK_java_xxe_documentbuilder_factory
        return builder.parse(xmlInputStream);
    }
}