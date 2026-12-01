import java.io.InputStream;
import javax.xml.XMLConstants;
import javax.xml.transform.stream.StreamSource;
import javax.xml.validation.Schema;
import javax.xml.validation.SchemaFactory;
import javax.xml.validation.Validator;
import org.xml.sax.SAXException;

public class SchemaFactoryXxe {
    public void unsafe(InputStream schemaStream, InputStream xml) throws SAXException {
        SchemaFactory factory = SchemaFactory.newDefaultInstance();
        // ruleid: AIK_java_xxe_schemafactory
        Schema schema = factory.newSchema(new StreamSource(schemaStream));
        Validator validator = schema.newValidator();
        // ruleid: AIK_java_xxe_schemafactory
        validator.validate(new StreamSource(xml));
    }

    public void unsafeChained(InputStream schemaStream) throws SAXException {
        // ruleid: AIK_java_xxe_schemafactory
        SchemaFactory.newInstance(XMLConstants.W3C_XML_SCHEMA_NS_URI).newSchema(new StreamSource(schemaStream));
    }

    public void unsafeJakarta(InputStream schemaStream, InputStream xml) throws SAXException {
        jakarta.xml.validation.SchemaFactory factory = jakarta.xml.validation.SchemaFactory.newInstance(XMLConstants.W3C_XML_SCHEMA_NS_URI);
        // ruleid: AIK_java_xxe_schemafactory
        jakarta.xml.validation.Schema schema = factory.newSchema(new StreamSource(schemaStream));
        jakarta.xml.validation.Validator validator = schema.newValidator();
        // ruleid: AIK_java_xxe_schemafactory
        validator.validate(new StreamSource(xml));
    }

    public void constantSchema() throws SAXException {
        SchemaFactory factory = SchemaFactory.newDefaultInstance();
        // ok: AIK_java_xxe_schemafactory
        factory.newSchema(new StreamSource("schema.xsd"));
        // ok: AIK_java_xxe_schemafactory
        factory.newSchema(new java.io.File("schema.xsd"));
    }

    public void safe(InputStream schemaStream, InputStream xml) throws SAXException {
        SchemaFactory factory = SchemaFactory.newDefaultInstance();
        factory.setProperty(XMLConstants.ACCESS_EXTERNAL_DTD, "");
        factory.setProperty(XMLConstants.ACCESS_EXTERNAL_SCHEMA, "");
        // ok: AIK_java_xxe_schemafactory
        Schema schema = factory.newSchema(new StreamSource(schemaStream));
        Validator validator = schema.newValidator();
        // ok: AIK_java_xxe_schemafactory
        validator.validate(new StreamSource(xml));
    }
}
