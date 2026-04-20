package org.owasp.benchmark.testcode;

import java.io.IOException;
import java.util.Hashtable;
import java.util.Properties;
import javax.naming.Context;
import javax.naming.NamingException;
import javax.naming.directory.*;
import javax.naming.ldap.*;
import javax.servlet.ServletException;
import javax.servlet.annotation.WebServlet;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import org.apache.directory.api.ldap.model.filter.FilterEncoder;
import org.springframework.ldap.core.LdapTemplate;
import org.springframework.ldap.core.LdapOperations;
import com.unboundid.ldap.sdk.LDAPConnection;
import com.unboundid.ldap.sdk.SearchRequest;
import com.unboundid.ldap.sdk.SearchScope;
import com.unboundid.ldap.sdk.Filter;
import org.owasp.esapi.Encoder;
import org.owasp.esapi.reference.DefaultEncoder;

@WebServlet(value = "/ldapi-tp/Unsafe01")
public class Unsafe01 extends HttpServlet {
    @Override
    public void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        String param = request.getParameter("username");
        // ruleid: AIK_java_ldap_injection
        String filter = "(&(objectclass=person)(uid=" + param + "))";
        try {
            DirContext ctx = new InitialDirContext();
            SearchControls sc = new SearchControls();
            ctx.search("ou=users,ou=system", filter, sc);
        } catch (NamingException e) { throw new ServletException(e); }
    }
}

@WebServlet(value = "/ldapi-tp/Unsafe02")
class Unsafe02 extends HttpServlet {
    @Override
    public void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        String param = request.getParameter("uid");
        String bar;
        String guess = "ABC";
        char switchTarget = guess.charAt(2);
        switch (switchTarget) {
            case 'A': bar = param; break;
            case 'B': bar = "safe_value"; break;
            case 'C':
            case 'D': bar = param; break;
            default:  bar = "safe_value"; break;
        }
        // ruleid: AIK_java_ldap_injection
        String filter = "(&(objectclass=person)(uid=" + bar + "))";
        try {
            DirContext ctx = new InitialDirContext();
            SearchControls sc = new SearchControls();
            ((InitialDirContext) ctx).search("ou=users,ou=system", filter, sc);
        } catch (NamingException e) { throw new ServletException(e); }
    }
}

@WebServlet(value = "/ldapi-tp/Unsafe03")
class Unsafe03 extends HttpServlet {
    @Override
    public void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        org.owasp.benchmark.helpers.SeparateClassRequest scr =
                new org.owasp.benchmark.helpers.SeparateClassRequest(request);
        String param = scr.getTheParameter("Unsafe03");
        // ruleid: AIK_java_ldap_injection
        String filter = "(cn=" + param + ")";
        try {
            DirContext ctx = new InitialDirContext();
            SearchControls sc = new SearchControls();
            ctx.search("ou=groups,ou=system", filter, sc);
        } catch (NamingException e) { throw new ServletException(e); }
    }
}

@WebServlet(value = "/ldapi-tp/Unsafe04")
class Unsafe04 extends HttpServlet {
    @Override
    public void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        String param = request.getHeader("X-Username");
        // ruleid: AIK_java_ldap_injection
        String filter = "(uid=" + param + ")";
        try {
            LdapContext ctx = new InitialLdapContext();
            SearchControls sc = new SearchControls();
            ctx.search("ou=users,ou=system", filter, sc);
        } catch (NamingException e) { throw new ServletException(e); }
    }
}

@WebServlet(value = "/ldapi-tp/Unsafe05")
class Unsafe05 extends HttpServlet {
    private LdapTemplate ldapTemplate;
    @Override
    public void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        String param = request.getParameter("cn");
        // ruleid: AIK_java_ldap_injection
        String filter = "(cn=" + param + ")";
        // ruleid: AIK_java_ldap_injection
        ldapTemplate.search("ou=users", filter, attrs -> attrs.get("uid").get().toString());
    }
}

@WebServlet(value = "/ldapi-tp/Unsafe06")
class Unsafe06 extends HttpServlet {
    private LdapOperations ldapOperations;
    @Override
    public void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        String base = request.getParameter("base");
        // ruleid: AIK_java_ldap_injection
        ldapOperations.search(base, "(objectclass=person)", attrs -> attrs.get("uid").get().toString());
    }
}


@WebServlet(value = "/ldapi-tp/Unsafe08")
class Unsafe08 extends HttpServlet {
    @Override
    public void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        String param = request.getParameter("uid");
        // ruleid: AIK_java_ldap_injection
        String filter = "(uid=" + param + ")";
        try {
            LDAPConnection conn = new LDAPConnection("localhost", 389);
            conn.search("ou=users,dc=example,dc=com", com.unboundid.ldap.sdk.SearchScope.SUB, filter);
        } catch (Exception e) { throw new ServletException(e); }
    }
}

@WebServlet(value = "/ldapi-tp/Unsafe09")
class Unsafe09 extends HttpServlet {
    @Override
    public void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        String param = request.getParameter("mail");
        // ruleid: AIK_java_ldap_injection
        String filter = "(mail=" + param + ")";
        try {
            Hashtable<String, String> env = new Hashtable<>();
            env.put(Context.INITIAL_CONTEXT_FACTORY, "com.sun.jndi.ldap.LdapCtxFactory");
            env.put(Context.PROVIDER_URL, "ldap://localhost:389");
            javax.naming.event.EventDirContext ctx =
                    (javax.naming.event.EventDirContext) new InitialDirContext(env);
            SearchControls sc = new SearchControls();
// ruleid: AIK_java_ldap_injection
            ctx.search("ou=users,ou=system", filter, sc);
        } catch (NamingException e) { throw new ServletException(e); }
    }
}

@WebServlet(value = "/ldapi-tp/Unsafe10")
class Unsafe10 extends HttpServlet {
    @Override
    public void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        String param = request.getParameter("uid");
        // ruleid: AIK_java_ldap_injection
        String filter = "(&(objectclass=person)(uid=" + param + "))";
        try {
            DirContext ctx = new InitialDirContext();
            SearchControls sc = new SearchControls();
            ctx.search("ou=users,ou=system", filter, sc);
        } catch (NamingException e) { throw new ServletException(e); }
    }
}

@WebServlet(value = "/ldapi-tp/Unsafe11")
class Unsafe11 extends HttpServlet {
    @Override
    public void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        String param = request.getParameter("uid");
        String intermediate = param;
        String bar = intermediate;
        // ruleid: AIK_java_ldap_injection
        String filter = "(uid=" + bar + ")";
        try {
            DirContext ctx = new InitialDirContext();
            SearchControls sc = new SearchControls();
            ctx.search("ou=users,ou=system", filter, sc);
        } catch (NamingException e) { throw new ServletException(e); }
    }
}

@WebServlet(value = "/ldapi-tp/Unsafe12")
class Unsafe12 extends HttpServlet {
    @Override
    public void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        String param = request.getParameter("uid");
        // ruleid: AIK_java_ldap_injection
        String filter = "(uid=" + param + ")";
        try {
            LdapContext ctx = new InitialLdapContext(new Hashtable<>(), null);
            SearchControls sc = new SearchControls();
            ctx.search("ou=users,ou=system", filter, sc);
        } catch (NamingException e) { throw new ServletException(e); }
    }
}

@WebServlet(value = "/ldapi-tp/Unsafe13")
class Unsafe13 extends HttpServlet {
    private LdapTemplate ldapTemplate;
    @Override
    public void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        String dn = request.getParameter("dn");
        // ruleid: AIK_java_ldap_injection
        ldapTemplate.lookup(dn);
    }
}

@WebServlet(value = "/ldapi-tp/Unsafe14")
class Unsafe14 extends HttpServlet {
    private LdapTemplate ldapTemplate;
    @Override
    public void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        String base = request.getParameter("base");
        // ruleid: AIK_java_ldap_injection
        ldapTemplate.list(base);
    }
}

@WebServlet(value = "/ldapi-tp/Unsafe15")
class Unsafe15 extends HttpServlet {
    @Override
    public void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        String base  = request.getParameter("base");
        String param = request.getParameter("uid");
        // ruleid: AIK_java_ldap_injection
        String filter = "(uid=" + param + ")";
        try {
            DirContext ctx = new InitialDirContext();
            SearchControls sc = new SearchControls();
            ctx.search(base, filter, sc);
        } catch (NamingException e) { throw new ServletException(e); }
    }
}

@WebServlet(value = "/ldapi-tp/Unsafe16")
class Unsafe16 extends HttpServlet {
    @Override
    public void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        String param = null;
        javax.servlet.http.Cookie[] cookies = request.getCookies();
        if (cookies != null && cookies.length > 0) {
            param = cookies[0].getValue();
        }
        // ruleid: AIK_java_ldap_injection
        String filter = "(uid=" + param + ")";
        try {
            DirContext ctx = new InitialDirContext();
            SearchControls sc = new SearchControls();
            ctx.search("ou=users,ou=system", filter, sc);
        } catch (NamingException e) { throw new ServletException(e); }
    }
}

@WebServlet(value = "/ldapi-tp/Unsafe17")
class Unsafe17 extends HttpServlet {
    @Override
    public void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        String param = request.getParameter("uid");
        // ruleid: AIK_java_ldap_injection
        String filter = "(uid=" + param + ")";
        try {
            Hashtable<String, String> env = new Hashtable<>();
            env.put(Context.INITIAL_CONTEXT_FACTORY, "com.sun.jndi.ldap.LdapCtxFactory");
            env.put(Context.PROVIDER_URL, "ldap://localhost:389");
            com.sun.jndi.ldap.LdapCtx ctx =
                    (com.sun.jndi.ldap.LdapCtx) new InitialDirContext(env);
            SearchControls sc = new SearchControls();
// ruleid: AIK_java_ldap_injection
            ctx.search("ou=users,ou=system", filter, sc);
        } catch (NamingException e) { throw new ServletException(e); }
    }
}

@WebServlet(value = "/ldapi-tp/Unsafe18")
class Unsafe18 extends HttpServlet {
    @Override
    public void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        String raw = request.getHeader("X-UID");
        String param = (raw != null) ? raw.trim() : "";
        // ruleid: AIK_java_ldap_injection
        String filter = "(&(objectclass=inetOrgPerson)(uid=" + param + "))";
        try {
            DirContext ctx = new InitialDirContext();
            SearchControls sc = new SearchControls();
            ctx.search("ou=users,ou=system", filter, sc);
        } catch (NamingException e) { throw new ServletException(e); }
    }
}

@WebServlet(value = "/ldapi-fp/Benchmark1")
class BenchmarkFP1 extends HttpServlet {
    @Override
    public void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        // ok: AIK_java_ldap_injection
        String filter = "(&(objectclass=person)(uid=jdoe))";
        try {
            DirContext ctx = new InitialDirContext();
            SearchControls sc = new SearchControls();
            ctx.search("ou=users,ou=system", filter, sc);
        } catch (NamingException e) { throw new ServletException(e); }
    }
}

@WebServlet(value = "/ldapi-fp/Benchmark2")
class BenchmarkFP2 extends HttpServlet {
    @Override
    public void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        String param = request.getParameter("uid");
        // ok: AIK_java_ldap_injection
        String safe = org.owasp.esapi.ESAPI.encoder().encodeForLDAP(param);
        String filter = "(uid=" + safe + ")";
        try {
            DirContext ctx = new InitialDirContext();
            SearchControls sc = new SearchControls();
            ctx.search("ou=users,ou=system", filter, sc);
        } catch (NamingException e) { throw new ServletException(e); }
    }
}

@WebServlet(value = "/ldapi-fp/Benchmark3")
class BenchmarkFP3 extends HttpServlet {
    @Override
    public void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        String param = request.getParameter("dn");
        // ok: AIK_java_ldap_injection
        String safe = org.owasp.esapi.ESAPI.encoder().encodeForDN(param);
        String filter = "(uid=" + safe + ")";
        try {
            DirContext ctx = new InitialDirContext();
            SearchControls sc = new SearchControls();
            ctx.search("ou=users,ou=system", filter, sc);
        } catch (NamingException e) { throw new ServletException(e); }
    }
}

@WebServlet(value = "/ldapi-fp/Benchmark4")
class BenchmarkFP4 extends HttpServlet {
    @Override
    public void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        String param = request.getParameter("uid");
        String safe = org.springframework.ldap.filter.LdapEncoder.filterEncode(param);
        // ok: AIK_java_ldap_injection
        String filter = "(uid=" + safe + ")";
        try {
            DirContext ctx = new InitialDirContext();
            SearchControls sc = new SearchControls();
            ctx.search("ou=users,ou=system", filter, sc);
        } catch (NamingException e) { throw new ServletException(e); }
    }
}

@WebServlet(value = "/ldapi-fp/Benchmark5")
class BenchmarkFP5 extends HttpServlet {
    @Override
    public void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        String param = request.getParameter("uid");
        // ok: AIK_java_ldap_injection
        String safe = javax.naming.ldap.Rdn.escapeValue(param);
        String filter = "(uid=" + safe + ")";
        try {
            DirContext ctx = new InitialDirContext();
            SearchControls sc = new SearchControls();
            ctx.search("ou=users,ou=system", filter, sc);
        } catch (NamingException e) { throw new ServletException(e); }
    }
}

@WebServlet(value = "/ldapi-fp/BenchmarkTestFP_ESAPI")
class BenchmarkTestFP_ESAPI extends HttpServlet {
    @Override
    public void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        String param = request.getParameter("uid");
        String safe = org.owasp.esapi.ESAPI.encoder().encodeForLDAP(param);
        // ok: AIK_java_ldap_injection
        String filter = "(uid=" + safe + ")";
        try {
            DirContext ctx = new InitialDirContext();
            SearchControls sc = new SearchControls();
            ctx.search(param, filter, sc);
        } catch (NamingException e) { throw new ServletException(e); }
    }
}

public class ApacheDirectoryFilterTests {

    public void safeEncodeFilterValue(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        // ok: AIK_java_ldap_injection
        String filter = "(uid=" + FilterEncoder.encodeFilterValue(uid) + ")";
        ctx.search("ou=users,dc=example,dc=com", filter, new SearchControls());
    }
 
    public void safeFormat(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        // ok: AIK_java_ldap_injection
        String filter = FilterEncoder.format("(uid={0})", uid);
        ctx.search("ou=users,dc=example,dc=com", filter, new SearchControls());
    }

    public void safeFormatMulti(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        String mail = req.getParameter("mail");
        // ok: AIK_java_ldap_injection
        String filter = FilterEncoder.format("(&(uid={0})(mail={1}))", uid, mail);
        ctx.search("ou=users,dc=example,dc=com", filter, new SearchControls());
    }
}

public class UnboundIDFilterTests {

    public void safeEncodeValue(HttpServletRequest req, LDAPConnection conn) throws Exception {
        String uid = req.getParameter("uid");
    // ok: AIK_java_ldap_injection
        Filter filter = Filter.create("(uid=" + Filter.encodeValue(uid) + ")");
        conn.search(new SearchRequest("ou=users,dc=example,dc=com", SearchScope.SUB, filter));
    }

    public void safeCreateEquality(HttpServletRequest req, LDAPConnection conn) throws Exception {
        String uid = req.getParameter("uid");
// ok: AIK_java_ldap_injection
        Filter filter = Filter.createEqualityFilter("uid", uid);
        conn.search(new SearchRequest("ou=users,dc=example,dc=com", SearchScope.SUB, filter));
    }

    public void safeCreateSubstring(HttpServletRequest req, LDAPConnection conn) throws Exception {
        String partial = req.getParameter("q");
// ok: AIK_java_ldap_injection
        Filter filter = Filter.createSubstringFilter("cn", null, new String[]{partial}, null);
        conn.search(new SearchRequest("ou=users,dc=example,dc=com", SearchScope.SUB, filter));
    }

    public void safeCompositional(HttpServletRequest req, LDAPConnection conn) throws Exception {
        String uid = req.getParameter("uid");
        String mail = req.getParameter("mail");
// ok: AIK_java_ldap_injection
        Filter filter = Filter.createANDFilter(
                Filter.createEqualityFilter("uid", uid),
                Filter.createEqualityFilter("mail", mail)
        );
        conn.search(new SearchRequest("ou=users,dc=example,dc=com", SearchScope.SUB, filter));
    }
}