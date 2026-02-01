package sql.injection;

import com.biz.org.AccountDTO;
import com.biz.org.DB;

import java.sql.Connection;
import java.sql.SQLException;
import java.util.List;
import javax.persistence.EntityManager;
import javax.persistence.EntityManagerFactory;
import javax.persistence.Persistence;
import javax.persistence.Query;
import javax.persistence.criteria.CriteriaBuilder;
import java.net.Socket;
import java.net.InetAddress;
import javax.ws.rs.client.Client;

public class SqlExample {

    public void getAllFields(@PathVariable Properties bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        // ruleid:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet(bad.getUrl());
        client.execute(httpGet);
    }

    public void getAllFields(@RequestParam String bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        // ok:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet("bad");
        client.execute(httpGet);
    }

    public void getAllFields(@RequestBody String bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        // ruleid:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet(bad);
        client.execute(httpGet);
    }

    public void getAllFields(@RequestHeader String bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        // ok:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet("goto" + bad);
        client.execute(httpGet);
    }

    public void getAllFields(@RequestHeader String bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        // ruleid:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet("https://" + bad);
        client.execute(httpGet);
    }

    public void getAllFields(@RequestHeader String bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        // ruleid:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet("http://" + bad);
        client.execute(httpGet);
    }

    public void getAllFields(@RequestHeader String bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        // ruleid:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet("//" + bad);
        client.execute(httpGet);
    }

    public void getAllFields(@CookieValue String bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        // ruleid:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet(String.format("%s", bad));
        client.execute(httpGet);
    }

    public void getAllFields(@CookieValue String bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        // ruleid:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet(String.format("%s/params", bad));
        client.execute(httpGet);
    }

    public void getAllFields(@CookieValue String bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        // ruleid:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet(String.format("%s", bad));
        client.execute(httpGet);
    }

    public void getAllFields(@CookieValue String bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        // ruleid:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet(String.format("//%s", bad));
        client.execute(httpGet);
    }

    public void getAllFields(@CookieValue String bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        // ruleid:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet(String.format("http://%s", bad));
        client.execute(httpGet);
    }

    public void getAllFields(@CookieValue String bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        // ruleid:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet(String.format("https://%s", bad));
        client.execute(httpGet);
    }

    public void getAllFields(@CookieValue String bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        // ok:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet(String.format("goto%s", bad));
        client.execute(httpGet);
    }

    public void getAllFields(String bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        String str = "goto";
        str += bad;
        // ok:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet(str);
        client.execute(httpGet);
    }

    public void getAllFields(String bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        String str = "https://";
        str += bad;
        // ruleid:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet(str);
        client.execute(httpGet);
    }

    public void getAllFields(String bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        String str = new String("https://");
        str += bad;
        // ruleid:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet(str);
        client.execute(httpGet);
    }

    public void getAllFields(String bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        String str = new String("blabla");
        str += bad;
        // ok:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet(str);
        client.execute(httpGet);
    }

    public void getAllFields(String bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        // ruleid:AIK_java_tainted-ssrf-spring-add
        GetMethod httpGet = new GetMethod(bad);
        client.executeMethod(httpGet);
    }

    public void getAllFields(String bad) {
        HttpClient client = HttpClient.newHttpClient();
        HttpRequest request = HttpRequest.newBuilder()
                // ruleid:AIK_java_tainted-ssrf-spring-add
                .uri(URI.create(bad))
                .build();
        client.send(request, BodyHandlers.ofString());
    }

    public void getAllFields(String bad) {
        HttpClient client = HttpClient.newHttpClient();
        HttpRequest request = HttpRequest.newBuilder()
                // ruleid:AIK_java_tainted-ssrf-spring-add
                .newBuilder(URI.create(bad))
                .build();
        client.send(request, BodyHandlers.ofString());
    }

    public void getAllFields(String bad) {
        // ruleid:AIK_java_tainted-ssrf-spring-add
        URL url = new URL(bad);
        InputStream in = url.openConnection();
    }

    public void getAllFields(String bad) {
        // ruleid:AIK_java_tainted-ssrf-spring-add
        URL url = new URL(bad).openConnection();
    }

    public void getAllFields(String bad) {
        // ruleid:AIK_java_tainted-ssrf-spring-add
        URI uri = new URI(bad);
        InputStream in = uri.toUrl().openStream().connect();
    }

    public void getAllFields(String bad) {
        // ruleid:AIK_java_tainted-ssrf-spring-add
        URI uri = new URI(bad).toUrl().openStream().connect();
    }

    public void getAllFields(String bad) {
        // ruleid:AIK_java_tainted-ssrf-spring-add
        Socket socket = new Socket(bad, port);
    }

    public void getAllFields(String bad) {
        // ruleid:AIK_java_tainted-ssrf-spring-add
        InetAddress addr = InetAddress.getByName(bad);
    }

    public void getAllFields(String bad) {
        Client client = ClientBuilder.newClient();
        // ruleid:AIK_java_tainted-ssrf-spring-add
        String response = client.target(bad).request().get(String.class);
    }

    public void getAllFields(String bad) {
        // ruleid:AIK_java_tainted-ssrf-spring-add
        WebClient.uri(bad).retrieve();
    }

    public void getAllFields(String bad) {
        // ruleid:AIK_java_tainted-ssrf-spring-add
        WebClient.baseUrl(bad).retrieve();
    }

    public void getAllFields(String bad) {
        // ruleid:AIK_java_tainted-ssrf-spring-add
        WebClient.create(bad).retrieve();
    }

    public void getAllFields(String bad) {
        RestTemplate restTemplate = new RestTemplate();
        // ruleid:AIK_java_tainted-ssrf-spring-add
        String result = restTemplate.exchange(bad, String.class);
    }

    public void getAllFields(String bad) {
        // ruleid:AIK_java_tainted-ssrf-spring-add
        String result = new RestTemplate().doExecute(bad, String.class);
    }

    public void getAllFields(String bad) {
        // ruleid:AIK_java_tainted-ssrf-spring-add
        String result = new RestTemplate().execute(bad, String.class);
    }

    public void getAllFields(String bad) {
        // ruleid:AIK_java_tainted-ssrf-spring-add
        String result = new RestTemplate().exchange(bad, String.class);
    }

    public void getAllFields(String bad) {
        // ruleid:AIK_java_tainted-ssrf-spring-add
        String result = new RestTemplate().getForEntity(bad, String.class);
    }

    public void getAllFields(String bad) {
        // ruleid:AIK_java_tainted-ssrf-spring-add
        String result = new RestTemplate().getForObject(bad, String.class);
    }

    public void getAllFields(String bad) {
        // ruleid:AIK_java_tainted-ssrf-spring-add
        String result = new RestTemplate().patchForObject(bad, String.class);
    }

    public void getAllFields(String bad) {
        // ruleid:AIK_java_tainted-ssrf-spring-add
        String result = new RestTemplate().postForEntity(bad, String.class);
    }

    public void getAllFields(String bad) {
        // ruleid:AIK_java_tainted-ssrf-spring-add
        String result = new RestTemplate().postForLocation(bad, String.class);
    }

    public void getAllFields(String bad) {
        // ruleid:AIK_java_tainted-ssrf-spring-add
        String result = new RestTemplate().postForObject(bad, String.class);
    }

    public void getAllFields(String bad) {
        // ruleid:AIK_java_tainted-ssrf-spring-add
        String result = new RestTemplate().put(bad, String.class);
    }

    public void getAllFields(String bad) {
        OkHttpClient client = new OkHttpClient();
        // ruleid:AIK_java_tainted-ssrf-spring-add
        Request request = new Request.Builder().url(bad).build();
        Response response = client.newCall(request).execute();
    }

    public void getAllFields(String bad) {
        OkHttpClient client = new OkHttpClient();
        // ruleid:AIK_java_tainted-ssrf-spring-add
        Request request = new Request.Builder().url(bad).build();
        Call call = client.newCall(request);
        Response response = call.execute();
    }

    public void getAllFields(String bad) {
        OkHttpClient client = new OkHttpClient();
        // ruleid:AIK_java_tainted-ssrf-spring-add
        Request request = new Request.Builder().url(bad).build();
        Call call = client.newCall(request);
        Response response = call.execute();
    }

    public void getAllFields(@ModelAttribute String bad) {
        // ruleid:AIK_java_tainted-ssrf-spring-add
        Jsoup.connect(bad).execute();
        // ruleid:AIK_java_tainted-ssrf-spring-add
        Jsoup.connect(bad).get();
        // ruleid:AIK_java_tainted-ssrf-spring-add
        Jsoup.connect(bad).post();
    }

    public void getAllFields(@PathVariable("bad") String bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        // ruleid:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet(bad);
        client.execute(httpGet);
    }

    public void getAllFields(@PathVariable int bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        // ok:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet(bad);
        client.execute(httpGet);
    }

    public void getAllFields(@PathVariable Integer bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        // ok:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet(bad);
        client.execute(httpGet);
    }

    public void getAllFields(@PathVariable Long bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        // ok:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet(bad);
        client.execute(httpGet);
    }

    public void getAllFields(@PathVariable Float bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        // ok:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet(bad);
        client.execute(httpGet);
    }

    public void getAllFields(@PathVariable Double bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        // ok:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet(bad);
        client.execute(httpGet);
    }

    public void getAllFields(@PathVariable Char bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        // ok:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet(bad);
        client.execute(httpGet);
    }

    public void getAllFields(@PathVariable Boolean bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        // ok:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet(bad);
        client.execute(httpGet);
    }

    public void getAllFields(@PathVariable Date bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        // ok:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet(bad);
        client.execute(httpGet);
    }

    public void getAllFields(@PathVariable long bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        // ok:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet(bad);
        client.execute(httpGet);
    }

    public void getAllFields(@PathVariable float bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        // ok:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet(bad);
        client.execute(httpGet);
    }

    public void getAllFields(@PathVariable double bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        // ok:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet(bad);
        client.execute(httpGet);
    }

    public void getAllFields(@PathVariable char bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        // ok:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet(bad);
        client.execute(httpGet);
    }

    public void getAllFields(@PathVariable boolean bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        // ok:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet(bad);
        client.execute(httpGet);
    }

    public void getAllFields(@PathVariable String bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        // ok:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet((int) bad);
        client.execute(httpGet);
    }

    public void getAllFields(@PathVariable String bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        // ok:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet((long) bad);
        client.execute(httpGet);
    }

    public void getAllFields(@PathVariable String bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        // ok:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet((float) bad);
        client.execute(httpGet);
    }

    public void getAllFields(@PathVariable String bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        // ok:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet((double) bad);
        client.execute(httpGet);
    }

    public void getAllFields(@PathVariable String bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        // ok:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet((boolean) bad);
        client.execute(httpGet);
    }

    private String tainted;
    private String not_tainted;
    private int taintedint;
    private MyClass tainted_obj;

    private final RestTemplate restTemplate;

    public BffResponse getBffResponse(final String eigeneUstIdNummer, final String fremdeUstIdNummer) {

        final String formattedUri = String.format(URI_WITH_PLACEHOLDERS, eigeneUstIdNummer, fremdeUstIdNummer);

        //ruleid: AIK_java_tainted-ssrf-spring-add
        final ResponseEntity<String> entity = restTemplate.getForEntity(formattedUri, String.class);

    }

    public SqlExample(String tainted, int taintedint, float taintedfloat, Integer fancy_int, MyClass incoming_obj) {
        this.tainted = tainted;
        this.taintedint = taintedint;
        this.tainted_obj = incoming_obj;

        this.not_tainted = "urlString";

        //ruleid: AIK_java_tainted-ssrf-spring-add
        HttpURLConnection connection = new URL(tainted).openConnection();

        //ruleid: AIK_java_tainted-ssrf-spring-add
        HttpURLConnection connection = new URL(this.tainted).openConnection();

        //ok: AIK_java_tainted-ssrf-spring-add
        HttpURLConnection connection = new URL(this.not_tainted).openConnection();

        connection.setRequestMethod("GET");

        //ok: AIK_java_tainted-ssrf-spring-add
        HttpURLConnection connection = new URL(taintedint).openConnection();


        //ruleid: AIK_java_tainted-ssrf-spring-add
        HttpURLConnection connection = new URL(incoming_obj.field).openConnection();

        //ruleid: AIK_java_tainted-ssrf-spring-add
        HttpURLConnection connection = new URL(incoming_obj).openConnection();


        //ok: AIK_java_tainted-ssrf-spring-add
        HttpURLConnection connection = new URL(taintedfloat).openConnection();


        //ok: AIK_java_tainted-ssrf-spring-add
        HttpURLConnection connection = new URL(fancy_int).openConnection();


        //ok: AIK_java_tainted-ssrf-spring-add
        HttpURLConnection connection = new URL(this.taintedint).openConnection();

    }

    public String sendGetRequest() throws Exception {

        //TODO: AIK_java_tainted-ssrf-spring-add
        HttpURLConnection connection = new URL(this.tainted_obj.field).openConnection();

        //TODO: AIK_java_tainted-ssrf-spring-add
        HttpURLConnection connection = new URL(this.tainted_obj).openConnection();

        connection.setRequestMethod("GET");

    }

    public String sendGetRequest() throws Exception {

        //ok: AIK_java_tainted-ssrf-spring-add
        HttpURLConnection connection = new URL(this.not_tainted).openConnection();

        connection.setRequestMethod("GET");

    }

    public String sendGetRequest() throws Exception {

        //ok: AIK_java_tainted-ssrf-spring-add
        HttpURLConnection connection = new URL(this.tainted).openConnection();

        connection.setRequestMethod("GET");

    }

    public String sendGetRequest() throws Exception {

        //ok: AIK_java_tainted-ssrf-spring-add
        HttpURLConnection connection = new URL(this.taintedint).openConnection();

        connection.setRequestMethod("GET");

    }

    public String sendGetRequest(String very_tainted) throws Exception {

        //ruleid: AIK_java_tainted-ssrf-spring-add
        HttpURLConnection connection = new URL(very_tainted).openConnection();

        connection.setRequestMethod("GET");


    }

    public String sendGetRequest(Myclass very_tainted_obj) throws Exception {

        //ruleid: AIK_java_tainted-ssrf-spring-add
        HttpURLConnection connection = new URL(very_tainted_obj.field).openConnection();

        connection.setRequestMethod("GET");


    }

    public String sendGetRequest(Myclass very_tainted_obj) throws Exception {

        //ruleid: AIK_java_tainted-ssrf-spring-add
        HttpURLConnection connection = new URL(very_tainted_obj.getBadField()).openConnection();

        connection.setRequestMethod("GET");


    }

    public String sendGetRequest(Myclass very_tainted_obj) throws Exception {

        int aight = very_tainted_obj.getBadField();

        //ok: AIK_java_tainted-ssrf-spring-add
        HttpURLConnection connection = new URL(aight).openConnection();

        connection.setRequestMethod("GET");


    }

    public String sendGetRequest(String very_tainted) throws Exception {
        //ruleid: AIK_java_tainted-ssrf-spring-add
        URL url = new URL(very_tainted);
        HttpURLConnection connection = (HttpURLConnection) url.openConnection();
        connection.setRequestMethod("GET");
        int responseCode = connection.getResponseCode();
        if (responseCode != HttpURLConnection.HTTP_OK) {
            throw new RuntimeException("GET request failed with response code: " + responseCode);
        }
        BufferedReader in = new BufferedReader(new InputStreamReader(connection.getInputStream()));
        StringBuilder response = new StringBuilder();
        String inputLine;
        while ((inputLine = in.readLine()) != null) {
            response.append(inputLine).append("\n");
        }
        in.close();
        return response.toString();
    }

    public String proxyUrlWithHttpClient(String host, String url, String header) {
        CloseableHttpClient httpclient;

        //ruleid: AIK_java_tainted-ssrf-spring-add
        HttpGet httpget = new HttpGet(url);

        execute = httpclient.execute(httpget, httpContext);
    }
}
