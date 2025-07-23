import javax.servlet.http.Cookie;
import javax.servlet.http.HttpServletResponse;

public class CookieExample {
    
    // Insecure way - cookie without HttpOnly flag
    public void createInsecureCookie(HttpServletResponse response) {
        // ruleid: AIK_java_cookie_CookieHTTPOnly
        Cookie cookie = new Cookie("sessionId", "abc123");
        cookie.setMaxAge(3600); // 1 hour
        response.addCookie(cookie);
    }
    
    // Secure way - cookie with HttpOnly flag true
    public void createSecureCookie(HttpServletResponse response) {
        // ok: AIK_java_cookie_CookieHTTPOnly
        Cookie cookie = new Cookie("sessionId", "abc123");
        cookie.setMaxAge(3600); // 1 hour
        cookie.setHttpOnly(true); // Protect against XSS attacks
        cookie.setSecure(true);  // Only send over HTTPS
        response.addCookie(cookie);
    }

    // Secure way - cookie with setMaxAge to zero
    public void createSecureCookie(HttpServletResponse response) {
        // ok: AIK_java_cookie_CookieHTTPOnly
        Cookie cookie = new Cookie("sessionId", "abc123");
        cookie.setMaxAge(0); // deletes cookie immediately
        cookie.setSecure(true);  // Only send over HTTPS
        response.addCookie(cookie);
    }

    // Insecure way - cookie with HttpOnly flag false
    public void createSecureCookie(HttpServletResponse response) {
        // ruleid: AIK_java_cookie_CookieHTTPOnly
        Cookie cookie = new Cookie("sessionId", "abc123");
        cookie.setHttpOnly(false);
        response.addCookie(cookie);
    }

    // Secure way - cookie with HttpOnly flag false but cookie with setMaxAge to zero
    public void createSecureCookie(HttpServletResponse response) {
        Cookie cookie = new Cookie("sessionId", "abc123");
        cookie.setMaxAge(0); // deletes cookie immediately
        // ok: AIK_java_cookie_CookieHTTPOnly
        cookie.setHttpOnly(false);
        response.addCookie(cookie);
    }
}