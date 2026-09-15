import java.io.InputStream;
import java.io.ObjectInputStream;
import javax.servlet.http.HttpServletRequest;
import com.esotericsoftware.kryo.Kryo;
import com.esotericsoftware.kryo.io.Input;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.thoughtworks.xstream.XStream;
import org.springframework.web.bind.annotation.RequestParam;
import org.yaml.snakeyaml.Yaml;

class UnsafeDeserialization {
    static class SafeNamedType {}

    public void nativeDeserialization(InputStream in) throws Exception {
        // ruleid: AIK_java_object-deserialization
        ObjectInputStream ois = new ObjectInputStream(in);
        ois.readObject();
    }

    public void nativeDeserializationSafe() throws Exception {
        // ok: AIK_java_object-deserialization
        ObjectInputStream ois = new ObjectInputStream(System.in);
        ois.readObject();
    }

    public void jacksonReadValue(String json) throws Exception {
        ObjectMapper mapper = new ObjectMapper();
        // ruleid: AIK_java_object-deserialization
        mapper.readValue(json, Object.class);
        // ruleid: AIK_java_object-deserialization
        mapper.readValues(json, Object.class);
    }

    public void jacksonReadValueSafe() throws Exception {
        ObjectMapper mapper = new ObjectMapper();
        mapper.enableDefaultTyping();
        mapper.activateDefaultTyping(null);
        // ok: AIK_java_object-deserialization
        mapper.readValue("{}", SafeNamedType.class);
    }

    public void xstreamFromXml(String xml) {
        XStream xstream = new XStream();
        // ruleid: AIK_java_object-deserialization
        xstream.fromXML(xml);
        // ok: AIK_java_object-deserialization
        xstream.fromXML("<safe/>");
    }

    public void snakeYamlLoad(String yaml) {
        Yaml loader = new Yaml();
        // ruleid: AIK_java_object-deserialization
        loader.load(yaml);
        loader.dump(new SafeNamedType());
    }

    public void commonsLangDeserialize(byte[] data) {
        // ruleid: AIK_java_object-deserialization
        org.apache.commons.lang.SerializationUtils.deserialize(data);
        // ruleid: AIK_java_object-deserialization
        org.apache.commons.lang3.SerializationUtils.deserialize(data);
    }

    public void kryoRead(Input input) {
        Kryo kryo = new Kryo();
        // ruleid: AIK_java_object-deserialization
        kryo.readObject(input, SafeNamedType.class);
        // ruleid: AIK_java_object-deserialization
        kryo.readClassAndObject(input);
        kryo.writeClassAndObject(null, new SafeNamedType());
    }

    public void fromRequestParameter(HttpServletRequest request) {
        XStream xstream = new XStream();
        // ruleid: AIK_java_object-deserialization
        xstream.fromXML(request.getParameter("payload"));
    }

    public void fromRequestQuery(HttpServletRequest request) {
        Yaml loader = new Yaml();
        // ruleid: AIK_java_object-deserialization
        loader.load(request.getQueryString());
    }

    public void fromRequestParamAnnotation(@RequestParam String payload) {
        Yaml loader = new Yaml();
        // ruleid: AIK_java_object-deserialization
        loader.load(payload);
    }

    public String getPayload(HttpServletRequest request) {
        return request.getParameter("payload");
    }

    public void fromHelper(HttpServletRequest request) {
        XStream xstream = new XStream();
        // ruleid: AIK_java_object-deserialization
        xstream.fromXML(getPayload(request));
    }
}
