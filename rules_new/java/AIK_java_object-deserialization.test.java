import java.io.InputStream;
import java.io.ObjectInputStream;
import javax.servlet.http.HttpServletRequest;
import com.esotericsoftware.kryo.Kryo;
import com.esotericsoftware.kryo.io.Input;
import com.fasterxml.jackson.annotation.JsonTypeInfo;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.jsontype.impl.LaissezFaireSubTypeValidator;
import com.thoughtworks.xstream.XStream;
import org.springframework.web.bind.annotation.RequestParam;
import org.yaml.snakeyaml.Yaml;

class UnsafeDeserialization {
    static class SafeNamedType {}

    @JsonTypeInfo(use = JsonTypeInfo.Id.CLASS)
    static class PolymorphicClass {}

    @JsonTypeInfo(use = JsonTypeInfo.Id.NAME)
    static class NamedType {}

    static class FieldTyping {
        @JsonTypeInfo(use = JsonTypeInfo.Id.CLASS)
        public Object payload;
    }

    @JsonTypeInfo(use = JsonTypeInfo.Id.MINIMAL_CLASS)
    static class PolymorphicClassMinimal {}

    static class FieldTypingMinimal {
        @JsonTypeInfo(use = JsonTypeInfo.Id.MINIMAL_CLASS)
        public Object payload;
    }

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
        // ok: AIK_java_object-deserialization
        mapper.readValue(json, SafeNamedType.class);
        // ok: AIK_java_object-deserialization
        mapper.readValues(json, SafeNamedType.class);
    }

    public void jacksonDefaultTyping(String json) throws Exception {
        ObjectMapper mapper = new ObjectMapper();
        mapper.enableDefaultTyping();
        // ruleid: AIK_java_object-deserialization
        mapper.readValue(json, Object.class);
        ObjectMapper mapper2 = new ObjectMapper();
        mapper2.activateDefaultTyping(LaissezFaireSubTypeValidator.instance);
        // ruleid: AIK_java_object-deserialization
        mapper2.readValues(json, Object.class);
        // ruleid: AIK_java_object-deserialization
        new ObjectMapper().enableDefaultTyping().readValue(json, Object.class);
    }

    public void jacksonDefaultTypingSafe() throws Exception {
        ObjectMapper mapper = new ObjectMapper();
        mapper.enableDefaultTyping();
        mapper.activateDefaultTyping(LaissezFaireSubTypeValidator.instance);
        // ok: AIK_java_object-deserialization
        mapper.readValue("{}", SafeNamedType.class);
    }

    public void jacksonDefaultTypingAsProperty(String json) throws Exception {
        ObjectMapper mapper = new ObjectMapper();
        mapper.enableDefaultTypingAsProperty(ObjectMapper.DefaultTyping.NON_FINAL, "@type");
        // ruleid: AIK_java_object-deserialization
        mapper.readValue(json, Object.class);

        ObjectMapper mapper2 = new ObjectMapper();
        mapper2.activateDefaultTypingAsProperty(LaissezFaireSubTypeValidator.instance, ObjectMapper.DefaultTyping.NON_FINAL, "@type");
        // ruleid: AIK_java_object-deserialization
        mapper2.readValues(json, Object.class);

        // ruleid: AIK_java_object-deserialization
        new ObjectMapper().activateDefaultTypingAsProperty(LaissezFaireSubTypeValidator.instance, ObjectMapper.DefaultTyping.NON_FINAL, "@type").readValues(json, Object.class);
    }

    public void jacksonJsonTypeInfo(String json) throws Exception {
        ObjectMapper mapper = new ObjectMapper();
        // ruleid: AIK_java_object-deserialization
        mapper.readValue(json, PolymorphicClass.class);
        // ruleid: AIK_java_object-deserialization
        mapper.readValues(json, PolymorphicClass.class);
        // ok: AIK_java_object-deserialization
        mapper.readValue(json, NamedType.class);
    }

    public void jacksonJsonTypeInfoOnField(String json) throws Exception {
        ObjectMapper mapper = new ObjectMapper();
        // ruleid: AIK_java_object-deserialization
        mapper.readValue(json, FieldTyping.class);
        // ruleid: AIK_java_object-deserialization
        mapper.readValues(json, FieldTyping.class);
        // ruleid: AIK_java_object-deserialization
        mapper.readValue(json, FieldTypingMinimal.class);
    }

    public void jacksonJsonTypeInfoMinimalClass(String json) throws Exception {
        ObjectMapper mapper = new ObjectMapper();
        // ruleid: AIK_java_object-deserialization
        mapper.readValue(json, PolymorphicClassMinimal.class);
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

    public void snakeYamlLoadSafe() {
        Yaml loader = new Yaml();
        // ok: AIK_java_object-deserialization
        loader.load("safe: true");
    }

    public void commonsLangDeserialize(byte[] data) {
        // ruleid: AIK_java_object-deserialization
        org.apache.commons.lang.SerializationUtils.deserialize(data);
        // ruleid: AIK_java_object-deserialization
        org.apache.commons.lang3.SerializationUtils.deserialize(data);
    }

    public void commonsLangDeserializeSafe() {
        byte[] safeData = new byte[] {1, 2, 3};
        // ok: AIK_java_object-deserialization
        org.apache.commons.lang.SerializationUtils.deserialize(safeData);
        // ok: AIK_java_object-deserialization
        org.apache.commons.lang3.SerializationUtils.deserialize(safeData);
    }

    public void kryoRead(Input input) {
        Kryo kryo = new Kryo();
        // ruleid: AIK_java_object-deserialization
        kryo.readObject(input, SafeNamedType.class);
        // ruleid: AIK_java_object-deserialization
        kryo.readClassAndObject(input);
        kryo.writeClassAndObject(null, new SafeNamedType());
    }

    public void kryoReadSafe(Input input) {
        Kryo kryo = new Kryo();
        Input safeInput = new Input(new byte[0]);
        // ok: AIK_java_object-deserialization
        kryo.readObject(safeInput, SafeNamedType.class);
        // ok: AIK_java_object-deserialization
        kryo.readClassAndObject(safeInput);
    }

    public void fromRequestInputStream(HttpServletRequest request) throws Exception {
        // ruleid: AIK_java_object-deserialization
        ObjectInputStream ois = new ObjectInputStream(request.getInputStream());
        ois.readObject();
    }

    public void fromRequestReader(HttpServletRequest request) throws Exception {
        Yaml loader = new Yaml();
        // ruleid: AIK_java_object-deserialization
        loader.load(request.getReader());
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