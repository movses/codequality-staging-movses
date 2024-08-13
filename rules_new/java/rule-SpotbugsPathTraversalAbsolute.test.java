
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import javax.activation.FileDataSource;
import java.io.*;
import java.net.URI;
import java.net.URISyntaxException;
import java.nio.file.*;

@RestController
public class VulnerableController {

    @GetMapping("/unsafeUri")
    public String unsafeUriHandling(@RequestParam String filePath) throws URISyntaxException, IOException {
        URI uri = new URI(filePath);
        // ruleid: AIK_java_inject_rule-SpotbugsPathTraversalAbsolute
        File file = new File(uri);
        // ruleid: AIK_java_inject_rule-SpotbugsPathTraversalAbsolute
        BufferedReader reader = new BufferedReader(new FileReader(file));
        StringBuilder content = new StringBuilder();
        String line;
        while ((line = reader.readLine()) != null) {
            content.append(line).append("\n");
        }
        reader.close();
        return content.toString();
    }

    @GetMapping("/unsafeRandomAccess")
    public String unsafeRandomAccessFile(@RequestParam String filePath) throws IOException {
        // ruleid: AIK_java_inject_rule-SpotbugsPathTraversalAbsolute
        RandomAccessFile randomAccessFile = new RandomAccessFile(filePath, "r");
        byte[] data = new byte[(int) randomAccessFile.length()];
        randomAccessFile.readFully(data);
        randomAccessFile.close();
        return new String(data);
    }

    @GetMapping("/unsafeFileDataSource")
    public String unsafeFileDataSource(@RequestParam String filePath) {
        // ruleid: AIK_java_inject_rule-SpotbugsPathTraversalAbsolute
        FileDataSource dataSource = new FileDataSource(filePath);
        return "FileDataSource created for: " + dataSource.getName();
    }

    @GetMapping("/unsafeFileOutput")
    public String unsafeFileOutput(@RequestParam String filePath, @RequestParam String data) throws IOException {
        // ruleid: AIK_java_inject_rule-SpotbugsPathTraversalAbsolute
        FileOutputStream fos = new FileOutputStream(filePath, true);
        fos.write(data.getBytes());
        fos.close();
        return "Data written to file: " + filePath;
    }

    @GetMapping("/unsafeResourceAccess")
    public String unsafeResourceAccess(@RequestParam String resourceName) {
        // ruleid: AIK_java_inject_rule-SpotbugsPathTraversalAbsolute
        InputStream resourceStream = getClass().getClassLoader().getResourceAsStream(resourceName);
        if (resourceStream == null) {
            return "Resource not found: " + resourceName;
        }
        return "Resource loaded: " + resourceName;
    }

    private File createFileFromUri(URI uri) {
        // ruleid: AIK_java_inject_rule-SpotbugsPathTraversalAbsolute
        return new File(uri);
    }

    private String readFileContent(File file) throws IOException {
        // ruleid: AIK_java_inject_rule-SpotbugsPathTraversalAbsolute
        BufferedReader reader = new BufferedReader(new FileReader(file));
        StringBuilder content = new StringBuilder();
        String line;
        while ((line = reader.readLine()) != null) {
            content.append(line).append("\n");
        }
        reader.close();
        return content.toString();
    }
}
