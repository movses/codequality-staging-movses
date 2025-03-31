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
        // TODO:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet("${bad}");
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

    public void getAllFields(@CookieValue String bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        // TODO:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet(String.format("%s", bad));
        client.execute(httpGet);
    }

    public void getAllFields(@ModelAttribute String bad) {
        Connection c = DB.getConnection();
        HttpClient client = new HttpClient();
        // ruleid:AIK_java_tainted-ssrf-spring-add
        HttpGet httpGet = new HttpGet(bad);
        client.execute(httpGet);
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
}
