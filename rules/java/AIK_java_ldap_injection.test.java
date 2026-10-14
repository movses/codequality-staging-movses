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
import org.springframework.ldap.core.AttributesMapper;
import org.springframework.ldap.core.ContextMapper;
import org.springframework.ldap.core.LdapOperations;
import org.springframework.ldap.core.LdapTemplate;
import org.springframework.ldap.filter.EqualsFilter;
import org.springframework.ldap.query.LdapQueryBuilder;
import org.springframework.ldap.support.LdapEncoder;
import org.springframework.ldap.support.LdapNameBuilder;
import org.owasp.esapi.Encoder;
import org.owasp.esapi.reference.DefaultEncoder;
import com.unboundid.ldap.sdk.BindRequest;
import com.unboundid.ldap.sdk.DN;
import com.unboundid.ldap.sdk.DeleteRequest;
import com.unboundid.ldap.sdk.Filter;
import com.unboundid.ldap.sdk.LDAPConnection;
import com.unboundid.ldap.sdk.ModifyRequest;
import com.unboundid.ldap.sdk.SearchRequest;
import com.unboundid.ldap.sdk.SearchScope;
import com.unboundid.ldap.sdk.SimpleBindRequest;
import java.time.LocalDateTime;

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
        ldapTemplate.search("ou=users", filter, attrs -> attrs.get("uid").get().toString());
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

public class UnboundIDConnectionSinkTests {

    public void unsafeSearchStringFilter(HttpServletRequest req, LDAPConnection conn) throws Exception {
        String uid = req.getParameter("uid");
        conn.search("ou=users,dc=example,dc=com", SearchScope.SUB,
// ruleid: AIK_java_ldap_injection
                "(uid=" + uid + ")");
    }

    public void unsafeSearchForEntry(HttpServletRequest req, LDAPConnection conn) throws Exception {
        String uid = req.getParameter("uid");
        conn.searchForEntry("ou=users,dc=example,dc=com", SearchScope.SUB,
// ruleid: AIK_java_ldap_injection
                "(uid=" + uid + ")");
    }

    public void safeSearchStructured(HttpServletRequest req, LDAPConnection conn) throws Exception {
        String uid = req.getParameter("uid");
        conn.search("ou=users,dc=example,dc=com", SearchScope.SUB,
// ok: AIK_java_ldap_injection
                Filter.createEqualityFilter("uid", uid));
    }

    public void safeSearchEncodeValue(HttpServletRequest req, LDAPConnection conn) throws Exception {
        String uid = req.getParameter("uid");
        conn.search("ou=users,dc=example,dc=com", SearchScope.SUB,
// ok: AIK_java_ldap_injection
                "(uid=" + Filter.encodeValue(uid) + ")");
    }

    public void safeBindTypedDN(HttpServletRequest req, LDAPConnection conn) throws Exception {
        String username = req.getParameter("username");
        String password = req.getParameter("password");
        DN base = new DN("ou=users,dc=example,dc=com");
        DN bindDN = new DN(new com.unboundid.ldap.sdk.RDN("uid", username), base);
// ok: AIK_java_ldap_injection
        conn.bind(new SimpleBindRequest(bindDN.toString(), password));
    }
}

public class SpringLdapTemplateSinkTests {

    public void unsafeAuthenticate(HttpServletRequest req, LdapTemplate tpl) {
        String username = req.getParameter("username");
        String password = req.getParameter("password");
        tpl.authenticate("ou=users,dc=example,dc=com",
// ruleid: AIK_java_ldap_injection
                "(uid=" + username + ")",
                password);
    }

    public void safeAuthenticate(HttpServletRequest req, LdapTemplate tpl) {
        String username = req.getParameter("username");
        String password = req.getParameter("password");
        tpl.authenticate("ou=users,dc=example,dc=com",
// ok: AIK_java_ldap_injection
                new EqualsFilter("uid", username).encode(),
                password);
    }

    public void unsafeSearchAttrMapper(HttpServletRequest req, LdapTemplate tpl) {
        String uid = req.getParameter("uid");
        tpl.search("ou=users,dc=example,dc=com",
// ruleid: AIK_java_ldap_injection
                "(uid=" + uid + ")",
                (AttributesMapper<Object>) attrs -> attrs);
    }

    public void unsafeSearchViaInterface(HttpServletRequest req, LdapOperations ops) {
        String uid = req.getParameter("uid");
        ops.search("ou=users,dc=example,dc=com",
// ruleid: AIK_java_ldap_injection
                "(uid=" + uid + ")",
                (ContextMapper<Object>) ctx -> ctx);
    }

    public void unsafeSearchWithScope(HttpServletRequest req, LdapTemplate tpl) {
        String uid = req.getParameter("uid");
        tpl.search("ou=users,dc=example,dc=com",
// ruleid: AIK_java_ldap_injection
                "(uid=" + uid + ")",
                SearchControls.SUBTREE_SCOPE,
                (AttributesMapper<Object>) attrs -> attrs);
    }

    public void unsafeSearchForObject(HttpServletRequest req, LdapTemplate tpl) {
        String uid = req.getParameter("uid");
        tpl.searchForObject("ou=users,dc=example,dc=com",
// ruleid: AIK_java_ldap_injection
                "(uid=" + uid + ")",
                (AttributesMapper<Object>) attrs -> attrs);
    }

    public void unsafeSearchForContext(HttpServletRequest req, LdapTemplate tpl) {
        String uid = req.getParameter("uid");
// ruleid: AIK_java_ldap_injection
        tpl.searchForContext(LdapQueryBuilder.query().filter("(uid=" + uid + ")"));
    }

    public void unsafeQueryBuilderFilterString(HttpServletRequest req, LdapTemplate tpl) {
        String uid = req.getParameter("uid");
        tpl.search(
// ruleid: AIK_java_ldap_injection
                LdapQueryBuilder.query().base("ou=users,dc=example,dc=com").filter("(uid=" + uid + ")"),
                (AttributesMapper<Object>) attrs -> attrs);
    }

    public void safeHybridEncoders(HttpServletRequest req, LdapTemplate tpl) {
        String ou = req.getParameter("ou");
        String uid = req.getParameter("uid");
        tpl.search(
                "ou=" + LdapEncoder.nameEncode(ou) + ",dc=example,dc=com",
// ok: AIK_java_ldap_injection
                "(uid=" + LdapEncoder.filterEncode(uid) + ")",
                (AttributesMapper<Object>) attrs -> attrs);
    }
}

public class LdapCtxSinkTests {
    @SuppressWarnings("restriction")
    public void unsafeSearchViaSunInternal(HttpServletRequest req,
                                           com.sun.jndi.ldap.LdapCtx ctx) throws Exception {
        String uid = req.getParameter("uid");
        // ruleid: AIK_java_ldap_injection
        ctx.search("ou=users,dc=example,dc=com", "(uid=" + uid + ")", new SearchControls());
    }


    @SuppressWarnings("restriction")
    public void safeHardcoded(com.sun.jndi.ldap.LdapCtx ctx) throws Exception {
// ok: AIK_java_ldap_injection
        ctx.search("ou=users,dc=example,dc=com", "(objectclass=person)", new SearchControls());
    }
}

public class StringConcatMethodTests {

    public void unsafeConcatPlainLiteral(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        String filter = "(uid=";
        int ignored = filter.length();
// ruleid: AIK_java_ldap_injection
        String result = filter.concat(uid).concat(")");
        ctx.search("ou=users,dc=example,dc=com", result, new SearchControls());
    }

    public void unsafeConcatInitializedWithConcat(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        String filter = "(uid=" + "";
// ruleid: AIK_java_ldap_injection
        String result = filter.concat(uid).concat(")");
        ctx.search("ou=users,dc=example,dc=com", result, new SearchControls());
    }

    public void unsafeConcatNewString(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        String filter = new String("(uid=");
// ruleid: AIK_java_ldap_injection
        String result = filter.concat(uid).concat(")");
        ctx.search("ou=users,dc=example,dc=com", result, new SearchControls());
    }

    public void unsafeConcatNewStringInitializedWithConcat(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        String filter = new String("(uid=" + "");
// ruleid: AIK_java_ldap_injection
        String result = filter.concat(uid);
        ctx.search("ou=users,dc=example,dc=com", result + ")", new SearchControls());
    }

    public void unsafeConcatWithinExpression(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        String filter = "(cn=";
// ruleid: AIK_java_ldap_injection
        String result = filter.concat(uid.trim().toLowerCase());
        ctx.search("ou=users,dc=example,dc=com", result + ")", new SearchControls());
    }

    public void unsafeConcatManyInterveningStatements(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        String filter = "(mail=";
        System.out.println("processing");
        System.out.println("more");
        SearchControls sc = new SearchControls();
        sc.setSearchScope(SearchControls.SUBTREE_SCOPE);
// ruleid: AIK_java_ldap_injection
        String result = filter.concat(uid).concat(")");
        ctx.search("ou=users,dc=example,dc=com", result, sc);
    }

    public void safeConcatHardcoded(DirContext ctx) throws Exception {
        String filter = "(uid=";
// ok: AIK_java_ldap_injection
        String result = filter.concat("admin").concat(")");
        ctx.search("ou=users,dc=example,dc=com", result, new SearchControls());
    }

    public void safeConcatSanitized(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        String filter = "(uid=";
// ok: AIK_java_ldap_injection
        String result = filter.concat(LdapEncoder.filterEncode(uid)).concat(")");
        ctx.search("ou=users,dc=example,dc=com", result, new SearchControls());
    }

    public void safeNonLdapConcat(HttpServletRequest req) {
        String uid = req.getParameter("uid");
        String msg = "User signed in: ";
// ok: AIK_java_ldap_injection
        String result = msg.concat(uid);
        System.out.println(result);
    }
}

public class StringCompoundAssignTests {

    public void unsafePlusEqualsLiteral(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        String filter = "(uid=";
// ruleid: AIK_java_ldap_injection
        filter += uid;
        filter += ")";
        ctx.search("ou=users,dc=example,dc=com", filter, new SearchControls());
    }

    public void unsafePlusEqualsInitializedWithConcat(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        String filter = "(uid=" + "";
// ruleid: AIK_java_ldap_injection
        filter += uid + ")";
        ctx.search("ou=users,dc=example,dc=com", filter, new SearchControls());
    }

    public void unsafePlusEqualsNewString(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        String filter = new String("(uid=");
// ruleid: AIK_java_ldap_injection
        filter += uid + ")";
        ctx.search("ou=users,dc=example,dc=com", filter, new SearchControls());
    }

    public void unsafePlusEqualsNewStringInitializedWithConcat(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        String filter = new String("(uid=" + "");
// ruleid: AIK_java_ldap_injection
        filter += uid + ")";
        ctx.search("ou=users,dc=example,dc=com", filter, new SearchControls());
    }

    public void unsafePlusEqualsExpression(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        String filter = "(uid=";
// ruleid: AIK_java_ldap_injection
        filter += uid.trim().toLowerCase() + ")";
        ctx.search("ou=users,dc=example,dc=com", filter, new SearchControls());
    }

    public void unsafePlusEqualsBranched(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        String filter = "(uid=";
        if (uid == null) {
            uid = "anonymous";
        }
        System.out.println("building filter");
// ruleid: AIK_java_ldap_injection
        filter += uid + ")";
        ctx.search("ou=users,dc=example,dc=com", filter, new SearchControls());
    }

    public void safePlusEqualsHardcoded(DirContext ctx) throws Exception {
        String filter = "(uid=";
// ok: AIK_java_ldap_injection
        filter += "admin";
        filter += ")";
        ctx.search("ou=users,dc=example,dc=com", filter, new SearchControls());
    }

    public void safePlusEqualsSanitized(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        String filter = "(uid=";
// ok: AIK_java_ldap_injection
        filter += LdapEncoder.filterEncode(uid);
        filter += ")";
        ctx.search("ou=users,dc=example,dc=com", filter, new SearchControls());
    }

    public void safeNonLdap(HttpServletRequest req) {
        String uid = req.getParameter("uid");
        String msg = "User: ";
// ok: AIK_java_ldap_injection
        msg += uid;
        System.out.println(msg);
    }
}

public class StringBuilderTests {

    public void unsafeBuilderEmptyInit(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        StringBuilder sb = new StringBuilder();
        sb.append("(uid=");
// ruleid: AIK_java_ldap_injection
        sb.append(uid);
        sb.append(")");
        ctx.search("ou=users,dc=example,dc=com", sb.toString(), new SearchControls());
    }

    public void unsafeBuilderLiteralInit(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        StringBuilder sb = new StringBuilder("(uid=");
// ruleid: AIK_java_ldap_injection
        sb.append(uid);
        sb.append(")");
        ctx.search("ou=users,dc=example,dc=com", sb.toString(), new SearchControls());
    }

    public void unsafeBuilderConcatInit(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        StringBuilder sb = new StringBuilder("(uid=" + "");
// ruleid: AIK_java_ldap_injection
        sb.append(uid);
        sb.append(")");
        ctx.search("ou=users,dc=example,dc=com", sb.toString(), new SearchControls());
    }

    public void unsafeBuilderWrappedExpression(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        StringBuilder sb = new StringBuilder("(cn=");
// ruleid: AIK_java_ldap_injection
        sb.append(uid.trim().toLowerCase());
        sb.append(")");
        ctx.search("ou=users,dc=example,dc=com", sb.toString(), new SearchControls());
    }

    public void unsafeBuilderManyInterveningStatements(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        StringBuilder sb = new StringBuilder();
        sb.append("(uid=");
        System.out.println("step 1");
        System.out.println("step 2");
        int size = sb.length();
        SearchControls sc = new SearchControls();
// ruleid: AIK_java_ldap_injection
        sb.append(uid);
        sb.append(")");
        ctx.search("ou=users,dc=example,dc=com", sb.toString(), sc);
    }

    public void safeBuilderHardcoded(DirContext ctx) throws Exception {
        StringBuilder sb = new StringBuilder("(uid=");
// ok: AIK_java_ldap_injection
        sb.append("admin");
        sb.append(")");
        ctx.search("ou=users,dc=example,dc=com", sb.toString(), new SearchControls());
    }

    public void safeBuilderSanitized(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        StringBuilder sb = new StringBuilder("(uid=");
// ok: AIK_java_ldap_injection
        sb.append(LdapEncoder.filterEncode(uid));
        sb.append(")");
        ctx.search("ou=users,dc=example,dc=com", sb.toString(), new SearchControls());
    }

    public void safeBuilderNonLdap(HttpServletRequest req) {
        String uid = req.getParameter("uid");
        StringBuilder sb = new StringBuilder("User: ");
// ok: AIK_java_ldap_injection
        sb.append(uid);
        System.out.println(sb.toString());
    }

    public void safeBuilderNoLdapAnchor(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        StringBuilder sb = new StringBuilder();
        sb.append("totally");
// ok: AIK_java_ldap_injection
        sb.append(" unrelated");
        sb.append(uid);
        System.out.println(sb.toString());
    }
}

public class StringBufferTests {

    public void unsafeBufferEmptyInit(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        StringBuffer sb = new StringBuffer();
        sb.append("(uid=");
// ruleid: AIK_java_ldap_injection
        sb.append(uid);
        sb.append(")");
        ctx.search("ou=users,dc=example,dc=com", sb.toString(), new SearchControls());
    }

    public void unsafeBufferLiteralInit(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        StringBuffer sb = new StringBuffer("(uid=");
// ruleid: AIK_java_ldap_injection
        sb.append(uid);
        sb.append(")");
        ctx.search("ou=users,dc=example,dc=com", sb.toString(), new SearchControls());
    }

    public void unsafeBufferConcatInit(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        StringBuffer sb = new StringBuffer("(uid=" + "");
// ruleid: AIK_java_ldap_injection
        sb.append(uid);
        sb.append(")");
        ctx.search("ou=users,dc=example,dc=com", sb.toString(), new SearchControls());
    }

    public void unsafeBufferWrappedExpression(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        StringBuffer sb = new StringBuffer("(cn=");
// ruleid: AIK_java_ldap_injection
        sb.append(uid.trim());
        sb.append(")");
        ctx.search("ou=users,dc=example,dc=com", sb.toString(), new SearchControls());
    }

    public void safeBufferHardcoded(DirContext ctx) throws Exception {
        StringBuffer sb = new StringBuffer("(uid=");
// ok: AIK_java_ldap_injection
        sb.append("admin");
        sb.append(")");
        ctx.search("ou=users,dc=example,dc=com", sb.toString(), new SearchControls());
    }

    public void safeBufferSanitized(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        StringBuffer sb = new StringBuffer("(uid=");
// ok: AIK_java_ldap_injection
        sb.append(LdapEncoder.filterEncode(uid));
        sb.append(")");
        ctx.search("ou=users,dc=example,dc=com", sb.toString(), new SearchControls());
    }

    public void safeBufferNonLdap(HttpServletRequest req) {
        String uid = req.getParameter("uid");
        StringBuffer sb = new StringBuffer("Message: ");
// ok: AIK_java_ldap_injection
        sb.append(uid);
        System.out.println(sb.toString());
    }
}

public class StringFormatTests {

    public void unsafeFormatInline(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
// ruleid: AIK_java_ldap_injection
        String filter = String.format("(uid=%s)", uid);
    }

    public void unsafeFormatMultiArg(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        String mail = req.getParameter("mail");
// ruleid: AIK_java_ldap_injection
        String filter = String.format("(&(uid=%s)(mail=%s))", uid, mail);
    }

    public void unsafeFormatLiteralVar(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        String template = "(uid=%s)";
// ruleid: AIK_java_ldap_injection
        String filter = String.format(template, uid);
        ctx.search("ou=users,dc=example,dc=com", filter, new SearchControls());
    }

    public void unsafeFormatConcatVar(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        String template = "(uid=" + "%s)";
// ruleid: AIK_java_ldap_injection
        String filter = String.format(template, uid);
        ctx.search("ou=users,dc=example,dc=com", filter, new SearchControls());
    }

    public void unsafeFormatNewStringVar(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        String template = new String("(uid=%s)");
// ruleid: AIK_java_ldap_injection
        String filter = String.format(template, uid);
        ctx.search("ou=users,dc=example,dc=com", filter, new SearchControls());
    }

    public void unsafeFormatNewStringConcatVar(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        String template = new String("(uid=" + "%s)");
// ruleid: AIK_java_ldap_injection
        String filter = String.format(template, uid);
        ctx.search("ou=users,dc=example,dc=com", filter, new SearchControls());
    }

    public void unsafeFormatManyInterveningStatements(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        String template = "(mail=%s)";
        System.out.println("building");
        System.out.println("more work");
        SearchControls sc = new SearchControls();
// ruleid: AIK_java_ldap_injection
        String filter = String.format(template, uid);
        ctx.search("ou=users,dc=example,dc=com", filter, sc);
    }

    public void unsafeFormatTaintInMiddle(HttpServletRequest req, DirContext ctx) throws Exception {
        String attr = "uid";  // hardcoded
        String uid = req.getParameter("uid");  // tainted
        String ou = "users";  // hardcoded
// ruleid: AIK_java_ldap_injection
        String filter = String.format("(&(%s=%s)(ou=%s))", attr, uid, ou);
        ctx.search("ou=users,dc=example,dc=com", filter, new SearchControls());
    }

    public void safeFormatSanitized(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
// ok: AIK_java_ldap_injection
        String filter = String.format("(uid=%s)", LdapEncoder.filterEncode(uid));
        ctx.search("ou=users,dc=example,dc=com", filter, new SearchControls());
    }

    public void safeFormatHardcoded(DirContext ctx) throws Exception {
// ok: AIK_java_ldap_injection
        String filter = String.format("(uid=%s)", "admin");
        ctx.search("ou=users,dc=example,dc=com", filter, new SearchControls());
    }

    public void safeFormatNonLdap(HttpServletRequest req) {
        String uid = req.getParameter("uid");
// ok: AIK_java_ldap_injection
        String msg = String.format("Welcome, %s!", uid);
        System.out.println(msg);
    }

    public List<SearchResult> findUsersCreatedAfter(LocalDateTime date) throws Exception {
        List<SearchResult> results = new ArrayList<>();
        Hashtable<String, String> env = new Hashtable<>();
        DirContext ctx = new InitialDirContext(env);

        String ldapDate = date.format(
                java.time.format.DateTimeFormatter.ofPattern("yyyyMMddHHmmss'Z'")
        );

        // ok: AIK_java_ldap_injection
        String filter = "(&(objectClass=person)(createTimestamp>=" + ldapDate + "))";

        NamingEnumeration<SearchResult> search =
                ctx.search("ou=users,dc=example,dc=com", filter, new SearchControls());

        while (search.hasMore()) {
            results.add(search.next());
        }

        ctx.close();
        return results;
    }

    public void searchWithUtilDate(java.util.Date date) throws Exception {
        String ldapDate = new java.text.SimpleDateFormat("yyyyMMddHHmmss'Z'").format(date);
        // ok: AIK_java_ldap_injection
        String filter = "(&(objectClass=person)(createTimestamp>=" + ldapDate + "))";
    }
    public void searchWithSqlDate(java.sql.Date date) throws Exception {
        String ldapDate = new java.text.SimpleDateFormat("yyyyMMdd").format(date);
        // ok: AIK_java_ldap_injection
        String filter = "(&(objectClass=person)(createTimestamp>=" + ldapDate + "))";
    }
    public void searchWithLocalDate(java.time.LocalDate date) throws Exception {
        String ldapDate = date.format(java.time.format.DateTimeFormatter.ofPattern("yyyyMMdd"));
        // ok: AIK_java_ldap_injection
        String filter = "(&(objectClass=person)(createTimestamp>=" + ldapDate + "))";
    }
    public void searchWithZonedDateTime(java.time.ZonedDateTime date) throws Exception {
        String ldapDate = date.withZoneSameInstant(java.time.ZoneOffset.UTC)
                .format(java.time.format.DateTimeFormatter.ofPattern("yyyyMMddHHmmss'Z'"));
        // ok: AIK_java_ldap_injection
        String filter = "(&(objectClass=person)(createTimestamp>=" + ldapDate + "))";
    }
    public void searchWithInstant(java.time.Instant date) throws Exception {
        String ldapDate = java.time.format.DateTimeFormatter
                .ofPattern("yyyyMMddHHmmss'Z'")
                .withZone(java.time.ZoneOffset.UTC)
                .format(date);
        // ok: AIK_java_ldap_injection
        String filter = "(&(objectClass=person)(createTimestamp>=" + ldapDate + "))";
    }
}

public class StringConcatMiddleOperandTests {

    public void unsafeMiddleLiteral(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        // ruleid: AIK_java_ldap_injection
        String filter = "(uid=" + "*" + uid + ")";
        ctx.search("ou=users,dc=example,dc=com", filter, new SearchControls());
    }

    public void unsafeMiddleVariable(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        String wildcard = "*";
        // ruleid: AIK_java_ldap_injection
        String filter = "(&(objectClass=person)(cn=" + wildcard + uid + "))";
        ctx.search("ou=users,dc=example,dc=com", filter, new SearchControls());
    }

    public void unsafeMiddleCall(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        String wildcard = "*";
        // ruleid: AIK_java_ldap_injection
        String filter = "(mail=" + wildcard.trim() + uid + ")";
        ctx.search("ou=users,dc=example,dc=com", filter, new SearchControls());
    }

    public void unsafeSeveralMiddleOperands(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        // ruleid: AIK_java_ldap_injection
        String filter = "(&(objectClass=person)(mail=" + "@example.com)(cn=" + uid + "))";
        ctx.search("ou=users,dc=example,dc=com", filter, new SearchControls());
    }

    public void unsafeTaintedValueIsLastOperand(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        // ruleid: AIK_java_ldap_injection
        String filter = "(uid=" + "*" + uid;
        ctx.search("ou=users,dc=example,dc=com", filter, new SearchControls());
    }

    public void safeHardcoded(DirContext ctx) throws Exception {
        // ok: AIK_java_ldap_injection
        String filter = "(uid=" + "*" + "admin" + ")";
        ctx.search("ou=users,dc=example,dc=com", filter, new SearchControls());
    }

    public void safeSanitized(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        // ok: AIK_java_ldap_injection
        String filter = "(uid=" + "*" + LdapEncoder.filterEncode(uid) + ")";
        ctx.search("ou=users,dc=example,dc=com", filter, new SearchControls());
    }

    public void safeNonLdap(HttpServletRequest req) {
        String uid = req.getParameter("uid");
        // ok: AIK_java_ldap_injection
        String msg = "User " + "name=" + uid;
        System.out.println(msg);
    }
}

public class LdapAttributeSinkTests {

    public void unsafeUncoveredAttributes(HttpServletRequest req, DirContext ctx) throws Exception {
        String value = req.getParameter("value");
        // ruleid: AIK_java_ldap_injection
        String objectCategory = "(objectCategory=" + value + ")";
        // ruleid: AIK_java_ldap_injection
        String sn = "(sn=" + value + ")";
        // ruleid: AIK_java_ldap_injection
        String givenName = "(givenName=" + value + ")";
        // ruleid: AIK_java_ldap_injection
        String memberOf = "(memberOf=" + value + ")";
        // ruleid: AIK_java_ldap_injection
        String member = "(member=" + value + ")";
        // ruleid: AIK_java_ldap_injection
        String distinguishedName = "(distinguishedName=" + value + ")";
        // ruleid: AIK_java_ldap_injection
        String sAMAccountName = "(sAMAccountName=" + value + ")";
        // ruleid: AIK_java_ldap_injection
        String userPrincipalName = "(userPrincipalName=" + value + ")";
        // ruleid: AIK_java_ldap_injection
        String dc = "(dc=" + value + ")";
        // ruleid: AIK_java_ldap_injection
        String o = "(o=" + value + ")";
        // ruleid: AIK_java_ldap_injection
        String l = "(l=" + value + ")";
        // ruleid: AIK_java_ldap_injection
        String st = "(st=" + value + ")";
        // ruleid: AIK_java_ldap_injection
        String c = "(c=" + value + ")";
        // ruleid: AIK_java_ldap_injection
        String telephoneNumber = "(telephoneNumber=" + value + ")";
        // ruleid: AIK_java_ldap_injection
        String description = "(description=" + value + ")";
        // ruleid: AIK_java_ldap_injection
        String displayName = "(displayName=" + value + ")";
        // ruleid: AIK_java_ldap_injection
        String groupType = "(groupType=" + value + ")";
        // ruleid: AIK_java_ldap_injection
        String userAccountControl = "(userAccountControl=" + value + ")";
        ctx.search("dc=example,dc=com", userAccountControl, new SearchControls());
    }

    public void safeNearMissAttributes(HttpServletRequest req, DirContext ctx) throws Exception {
        String value = req.getParameter("value");
        // ok: AIK_java_ldap_injection
        String employeeNumber = "(employeeNumber=" + value + ")";
        // ok: AIK_java_ldap_injection
        String organization = "(organization=" + value + ")";
        // ok: AIK_java_ldap_injection
        String commonName = "(commonName=" + value + ")";
        // ok: AIK_java_ldap_injection
        String country = "(country=" + value + ")";
        // ok: AIK_java_ldap_injection
        String location = "(location=" + value + ")";
        // ok: AIK_java_ldap_injection
        String state = "(state=" + value + ")";
        // ok: AIK_java_ldap_injection
        String membership = "(membership=" + value + ")";
        // ok: AIK_java_ldap_injection
        String owner = "(owner=" + value + ")";
        ctx.search("dc=example,dc=com", employeeNumber, new SearchControls());
    }
}

public class StringConcatMiddleOperandTests {

    public void unsafeMiddleLiteral(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        // ruleid: AIK_java_ldap_injection
        String filter = "(uid=" + "*" + uid + ")";
        ctx.search("ou=users,dc=example,dc=com", filter, new SearchControls());
    }

    public void unsafeMiddleVariable(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        String wildcard = "*";
        // ruleid: AIK_java_ldap_injection
        String filter = "(&(objectClass=person)(cn=" + wildcard + uid + "))";
        ctx.search("ou=users,dc=example,dc=com", filter, new SearchControls());
    }

    public void unsafeMiddleCall(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        String wildcard = "*";
        // ruleid: AIK_java_ldap_injection
        String filter = "(mail=" + wildcard.trim() + uid + ")";
        ctx.search("ou=users,dc=example,dc=com", filter, new SearchControls());
    }

    public void unsafeSeveralMiddleOperands(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        // ruleid: AIK_java_ldap_injection
        String filter = "(&(objectClass=person)(mail=" + "@example.com)(cn=" + uid + "))";
        ctx.search("ou=users,dc=example,dc=com", filter, new SearchControls());
    }

    public void unsafeTaintedValueIsLastOperand(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        // ruleid: AIK_java_ldap_injection
        String filter = "(uid=" + "*" + uid;
        ctx.search("ou=users,dc=example,dc=com", filter, new SearchControls());
    }

    public void safeHardcoded(DirContext ctx) throws Exception {
        // ok: AIK_java_ldap_injection
        String filter = "(uid=" + "*" + "admin" + ")";
        ctx.search("ou=users,dc=example,dc=com", filter, new SearchControls());
    }

    public void safeSanitized(HttpServletRequest req, DirContext ctx) throws Exception {
        String uid = req.getParameter("uid");
        // ok: AIK_java_ldap_injection
        String filter = "(uid=" + "*" + LdapEncoder.filterEncode(uid) + ")";
        ctx.search("ou=users,dc=example,dc=com", filter, new SearchControls());
    }

    public void safeNonLdap(HttpServletRequest req) {
        String uid = req.getParameter("uid");
        // ok: AIK_java_ldap_injection
        String msg = "User " + "name=" + uid;
        System.out.println(msg);
    }
}

public class LdapAttributeSinkTests {

    public void unsafeUncoveredAttributes(HttpServletRequest req, DirContext ctx) throws Exception {
        String value = req.getParameter("value");
        // ruleid: AIK_java_ldap_injection
        String objectCategory = "(objectCategory=" + value + ")";
        // ruleid: AIK_java_ldap_injection
        String sn = "(sn=" + value + ")";
        // ruleid: AIK_java_ldap_injection
        String givenName = "(givenName=" + value + ")";
        // ruleid: AIK_java_ldap_injection
        String memberOf = "(memberOf=" + value + ")";
        // ruleid: AIK_java_ldap_injection
        String member = "(member=" + value + ")";
        // ruleid: AIK_java_ldap_injection
        String distinguishedName = "(distinguishedName=" + value + ")";
        // ruleid: AIK_java_ldap_injection
        String sAMAccountName = "(sAMAccountName=" + value + ")";
        // ruleid: AIK_java_ldap_injection
        String userPrincipalName = "(userPrincipalName=" + value + ")";
        // ruleid: AIK_java_ldap_injection
        String dc = "(dc=" + value + ")";
        // ruleid: AIK_java_ldap_injection
        String o = "(o=" + value + ")";
        // ruleid: AIK_java_ldap_injection
        String l = "(l=" + value + ")";
        // ruleid: AIK_java_ldap_injection
        String st = "(st=" + value + ")";
        // ruleid: AIK_java_ldap_injection
        String c = "(c=" + value + ")";
        // ruleid: AIK_java_ldap_injection
        String telephoneNumber = "(telephoneNumber=" + value + ")";
        // ruleid: AIK_java_ldap_injection
        String description = "(description=" + value + ")";
        // ruleid: AIK_java_ldap_injection
        String displayName = "(displayName=" + value + ")";
        // ruleid: AIK_java_ldap_injection
        String groupType = "(groupType=" + value + ")";
        // ruleid: AIK_java_ldap_injection
        String userAccountControl = "(userAccountControl=" + value + ")";
        ctx.search("dc=example,dc=com", userAccountControl, new SearchControls());
    }

    public void safeNearMissAttributes(HttpServletRequest req, DirContext ctx) throws Exception {
        String value = req.getParameter("value");
        // ok: AIK_java_ldap_injection
        String employeeNumber = "(employeeNumber=" + value + ")";
        // ok: AIK_java_ldap_injection
        String organization = "(organization=" + value + ")";
        // ok: AIK_java_ldap_injection
        String commonName = "(commonName=" + value + ")";
        // ok: AIK_java_ldap_injection
        String country = "(country=" + value + ")";
        // ok: AIK_java_ldap_injection
        String location = "(location=" + value + ")";
        // ok: AIK_java_ldap_injection
        String state = "(state=" + value + ")";
        // ok: AIK_java_ldap_injection
        String membership = "(membership=" + value + ")";
        // ok: AIK_java_ldap_injection
        String owner = "(owner=" + value + ")";
        ctx.search("dc=example,dc=com", employeeNumber, new SearchControls());
    }
}