import java.io.ObjectInputStream;
import com.esotericsoftware.kryo.Kryo;
import com.esotericsoftware.kryo.io.Input;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.jsontype.impl.LaissezFaireSubTypeValidator;
import com.thoughtworks.xstream.XStream;
import org.yaml.snakeyaml.Yaml;

class UnsafeDeserialization {
    static class SafeNamedType {}

    public void nativeDeserialization() throws Exception {
        // ruleid: AIK_java_object-deserialization
        ObjectInputStream ois = new ObjectInputStream(System.in);
        ois.readObject();
    }

    public void jacksonEnableDefaultTyping() {
        ObjectMapper mapper = new ObjectMapper();
        // ruleid: AIK_java_object-deserialization
        mapper.enableDefaultTyping();
        // ruleid: AIK_java_object-deserialization
        mapper.enableDefaultTyping(ObjectMapper.DefaultTyping.NON_FINAL);
        // ruleid: AIK_java_object-deserialization
        mapper.enableDefaultTypingAsProperty(ObjectMapper.DefaultTyping.NON_FINAL, "@class");
        // ruleid: AIK_java_object-deserialization
        new ObjectMapper().enableDefaultTyping();
    }

    public void jacksonActivateDefaultTyping() {
        ObjectMapper mapper = new ObjectMapper();
        // ruleid: AIK_java_object-deserialization
        mapper.activateDefaultTyping(LaissezFaireSubTypeValidator.instance);
        // ruleid: AIK_java_object-deserialization
        mapper.activateDefaultTyping(LaissezFaireSubTypeValidator.instance, ObjectMapper.DefaultTyping.NON_FINAL);
        // ruleid: AIK_java_object-deserialization
        mapper.activateDefaultTypingAsProperty(LaissezFaireSubTypeValidator.instance, ObjectMapper.DefaultTyping.NON_FINAL, "@class");
    }

    public void xstreamFromXml(String xml) {
        XStream xstream = new XStream();
        // ruleid: AIK_java_object-deserialization
        xstream.fromXML(xml);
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

    public void safeJackson() throws Exception {
        ObjectMapper mapper = new ObjectMapper();
        mapper.readValue("{}", SafeNamedType.class);
    }
}
