import javax.crypto.Cipher;
import javax.crypto.spec.IvParameterSpec;
import javax.crypto.spec.SecretKeySpec;

package servlets;

import java.io.File;
import java.io.IOException;
import java.io.PrintWriter;

import javax.servlet.ServletException;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import javax.servlet.http.HttpSession;

public class VulnerableEncryption {
    public static void main(String[] args) throws Exception {
        String key = "1234567890123456"; // 128 bit key
        String initVector = "RandomInitVector"; // 16 bytes IV

        System.out.println(encrypt(key, initVector, "Hello World"));
    }

    public static String encrypt(String key, String initVector, String value) {
        try {
            IvParameterSpec iv = new IvParameterSpec(initVector.getBytes("UTF-8"));
            SecretKeySpec skeySpec = new SecretKeySpec(key.getBytes("UTF-8"), "AES");
// ruleid: AIK_java_crypto_weak-cipher-mode
            Cipher cipher = Cipher.getInstance("AES/CBC/PKCS5PADDING");
            cipher.init(Cipher.ENCRYPT_MODE, skeySpec, iv);

            byte[] encrypted = cipher.doFinal(value.getBytes());
            return Base64.getEncoder().encodeToString(encrypted);
        } catch (Exception ex) {
            ex.printStackTrace();
        }
        return null;
    }
}

public class Cls extends HttpServlet
{
    private static org.apache.log4j.Logger log = Logger.getLogger(Register.class);

    // cf. https://find-sec-bugs.github.io/bugs.htm#TDES_USAGE
    protected void danger(HttpServletRequest req, HttpServletResponse resp) throws ServletException, IOException {
        // ruleid: AIK_java_crypto_weak-cipher-mode
        Cipher c = Cipher.getInstance("AES/CBC/PKCS5Padding");
        c.init(Cipher.ENCRYPT_MODE, k, iv);
        byte[] cipherText = c.doFinal(plainText);
    }

    protected void ok(HttpServletRequest req, HttpServletResponse resp) throws ServletException, IOException {
        // ok: AIK_java_crypto_weak-cipher-mode
        Cipher c = Cipher.getInstance("AES/GCM/NoPadding");
        c.init(Cipher.ENCRYPT_MODE, k, iv);
        byte[] cipherText = c.doFinal(plainText);
    }
}

class ECBCipher {

  public void ecbCipher() {
    // ruleid: AIK_java_crypto_weak-cipher-mode
    Cipher c = Cipher.getInstance("AES/ECB/NoPadding");
    c.init(Cipher.ENCRYPT_MODE, k, iv);
    byte[] cipherText = c.doFinal(plainText);
  }
  public void noEcbCipher() {
    // ok: AIK_java_crypto_weak-cipher-mode
    Cipher c = Cipher.getInstance("AES/GCM/NoPadding");
    c.init(Cipher.ENCRYPT_MODE, k, iv);
    byte[] cipherText = c.doFinal(plainText);
  }
}

public class Cls extends HttpServlet
{
    private static org.apache.log4j.Logger log = Logger.getLogger(Register.class);

    // cf. https://find-sec-bugs.github.io/bugs.htm#TDES_USAGE
    protected void danger(HttpServletRequest req, HttpServletResponse resp) throws ServletException, IOException {
        // ruleid: AIK_java_crypto_weak-cipher-mode
        Cipher c = Cipher.getInstance("DES/ECB/PKCS5Padding");
        c.init(Cipher.ENCRYPT_MODE, k, iv);
        byte[] cipherText = c.doFinal(plainText);
    }

    protected void ok(HttpServletRequest req, HttpServletResponse resp) throws ServletException, IOException {
        // ok: AIK_java_crypto_weak-cipher-mode
        Cipher c = Cipher.getInstance("AES/GCM/NoPadding");
        c.init(Cipher.ENCRYPT_MODE, k, iv);
        byte[] cipherText = c.doFinal(plainText);
    }
}

class AES{
  public void useofAES() {
    // ruleid: AIK_java_crypto_weak-cipher-mode
    Cipher.getInstance("AES/ECB/NoPadding");
  }

  public void useofAES2() {
    // ruleid: AIK_java_crypto_weak-cipher-mode
    useCipher(Cipher.getInstance("AES/ECB/PKCS5Padding"));
  }

  public void notok() {
    // ruleid: AIK_java_crypto_weak-cipher-mode
    Cipher.getInstance("AES/CBC/PKCS7PADDING");
  }
}

class AES{
  public void useofDefault() {
    // ruleid: AIK_java_crypto_weak-cipher-mode
    Cipher.getInstance("Blowfish");

    // ruleid: AIK_java_crypto_weak-cipher-mode
    crypto.Cipher.getInstance("DESede");

    // ruleid: AIK_java_crypto_weak-cipher-mode
    javax.crypto.Cipher.getInstance("AES");

    // ok: AIK_java_crypto_weak-cipher-mode
    KeyGenerator.getInstance("AES");

    // ok: AIK_java_crypto_weak-cipher-mode
    crypto.KeyGenerator.getInstance("AES");

    // ok: AIK_java_crypto_weak-cipher-mode
    javax.crypto.KeyGenerator.getInstance("AES");
  }

  public void useofDefautl2() {

    // ok: AIK_java_crypto_weak-cipher-mode
    useCipher(KeyGenerator.getInstance("SHA256"));

    // ok: AIK_java_crypto_weak-cipher-mode
    useCipher(crypto.KeyGenerator.getInstance("RSA"));

    // ok: AIK_java_crypto_weak-cipher-mode
    useCipher(javax.crypto.KeyGenerator.getInstance("RSA"));
  }

  public void ok() {
    // ruleid: AIK_java_crypto_weak-cipher-mode
    Cipher.getInstance("AES/CBC/PKCS7PADDING");

    // ruleid: AIK_java_crypto_weak-cipher-mode
    crypto.Cipher.getInstance("AES/CBC/PKCS7PADDING");

    // ruleid: AIK_java_crypto_weak-cipher-mode
    javax.crypto.Cipher.getInstance("AES/CBC/PKCS7PADDING");

    // ruleid: AIK_java_crypto_weak-cipher-mode
    KeyGenerator.getInstance("AES/CBC/PKCS7PADDING");

    // ruleid: AIK_java_crypto_weak-cipher-mode
    crypto.KeyGenerator.getInstance("AES/CBC/PKCS7PADDING");

    // ruleid: AIK_java_crypto_weak-cipher-mode
    javax.crypto.KeyGenerator.getInstance("AES/CBC/PKCS7PADDING");
  }
}

import javax.crypto.Cipher;
import javax.crypto.spec.IvParameterSpec;
import javax.crypto.spec.SecretKeySpec;

package servlets;

import java.io.File;
import java.io.IOException;
import java.io.PrintWriter;

import javax.servlet.ServletException;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import javax.servlet.http.HttpSession;

public class VulnerableEncryption {
    public static void main(String[] args) throws Exception {
        String key = "1234567890123456"; // 128 bit key
        String initVector = "RandomInitVector"; // 16 bytes IV

        System.out.println(encrypt(key, initVector, "Hello World"));
    }

    public static String encrypt(String key, String initVector, String value) {
        try {
            IvParameterSpec iv = new IvParameterSpec(initVector.getBytes("UTF-8"));
            SecretKeySpec skeySpec = new SecretKeySpec(key.getBytes("UTF-8"), "AES");
// ruleid: AIK_java_crypto_weak-cipher-mode
            Cipher cipher = Cipher.getInstance("AES/CBC/PKCS5PADDING");
            cipher.init(Cipher.ENCRYPT_MODE, skeySpec, iv);

            byte[] encrypted = cipher.doFinal(value.getBytes());
            return Base64.getEncoder().encodeToString(encrypted);
        } catch (Exception ex) {
            ex.printStackTrace();
        }
        return null;
    }
}

public class Cls extends HttpServlet
{
    private static org.apache.log4j.Logger log = Logger.getLogger(Register.class);

    // cf. https://find-sec-bugs.github.io/bugs.htm#TDES_USAGE
    protected void danger(HttpServletRequest req, HttpServletResponse resp) throws ServletException, IOException {
        // ruleid: AIK_java_crypto_weak-cipher-mode
        Cipher c = Cipher.getInstance("AES/CBC/PKCS5Padding");
        c.init(Cipher.ENCRYPT_MODE, k, iv);
        byte[] cipherText = c.doFinal(plainText);
    }

    protected void ok(HttpServletRequest req, HttpServletResponse resp) throws ServletException, IOException {
        // ok: AIK_java_crypto_weak-cipher-mode
        Cipher c = Cipher.getInstance("AES/GCM/NoPadding");
        c.init(Cipher.ENCRYPT_MODE, k, iv);
        byte[] cipherText = c.doFinal(plainText);
    }
}

class ECBCipher {

  public void ecbCipher() {
    // ruleid: AIK_java_crypto_weak-cipher-mode
    Cipher c = Cipher.getInstance("AES/ECB/NoPadding");
    c.init(Cipher.ENCRYPT_MODE, k, iv);
    byte[] cipherText = c.doFinal(plainText);
  }
  public void noEcbCipher() {
    // ok: AIK_java_crypto_weak-cipher-mode
    Cipher c = Cipher.getInstance("AES/GCM/NoPadding");
    c.init(Cipher.ENCRYPT_MODE, k, iv);
    byte[] cipherText = c.doFinal(plainText);
  }
}

public class Cls extends HttpServlet
{
    private static org.apache.log4j.Logger log = Logger.getLogger(Register.class);

    // cf. https://find-sec-bugs.github.io/bugs.htm#TDES_USAGE
    protected void danger(HttpServletRequest req, HttpServletResponse resp) throws ServletException, IOException {
        // ruleid: AIK_java_crypto_weak-cipher-mode
        Cipher c = Cipher.getInstance("DES/ECB/PKCS5Padding");
        c.init(Cipher.ENCRYPT_MODE, k, iv);
        byte[] cipherText = c.doFinal(plainText);
    }

    protected void ok(HttpServletRequest req, HttpServletResponse resp) throws ServletException, IOException {
        // ok: AIK_java_crypto_weak-cipher-mode
        Cipher c = Cipher.getInstance("AES/GCM/NoPadding");
        c.init(Cipher.ENCRYPT_MODE, k, iv);
        byte[] cipherText = c.doFinal(plainText);
    }
}

class AES{
  public void useofAES() {
    // ruleid: AIK_java_crypto_weak-cipher-mode
    Cipher.getInstance("AES/ECB/NoPadding");
  }

  public void useofAES2() {
    // ruleid: AIK_java_crypto_weak-cipher-mode
    useCipher(Cipher.getInstance("AES/ECB/PKCS5Padding"));
  }

  public void notok() {
    // ruleid: AIK_java_crypto_weak-cipher-mode
    Cipher.getInstance("AES/CBC/PKCS7PADDING");
  }
}

class RSA{
  public void useofRSA() {
    // ok: AIK_java_crypto_weak-cipher-mode
    Cipher.getInstance("RSA/ECB/OAEPPadding");
  }

  public void useofRSA2() {
    // ok: AIK_java_crypto_weak-cipher-mode
    useCipher(Cipher.getInstance("RSA/ECB/PKCS1Padding"));
  }

  public void isOK() {
    // ok: AIK_java_crypto_weak-cipher-mode
    Cipher.getInstance("RSA/ECB/OAEPWithSHA-256AndMGF1Padding");
  }
}

class AES{
  public void useofDefault() {
    // ruleid: AIK_java_crypto_weak-cipher-mode
    Cipher.getInstance("Blowfish");

    // ruleid: AIK_java_crypto_weak-cipher-mode
    crypto.Cipher.getInstance("DESede");

    // ruleid: AIK_java_crypto_weak-cipher-mode
    javax.crypto.Cipher.getInstance("AES");

    // ok: AIK_java_crypto_weak-cipher-mode
    KeyGenerator.getInstance("AES");

    // ok: AIK_java_crypto_weak-cipher-mode
    crypto.KeyGenerator.getInstance("AES");

    // ok: AIK_java_crypto_weak-cipher-mode
    javax.crypto.KeyGenerator.getInstance("AES");
  }

  public void useofDefautl2() {

    // ok: AIK_java_crypto_weak-cipher-mode
    useCipher(KeyGenerator.getInstance("SHA256"));

    // ok: AIK_java_crypto_weak-cipher-mode
    useCipher(crypto.KeyGenerator.getInstance("RSA"));

    // ok: AIK_java_crypto_weak-cipher-mode
    useCipher(javax.crypto.KeyGenerator.getInstance("RSA"));
  }

  public void ok() {
    // ruleid: AIK_java_crypto_weak-cipher-mode
    Cipher.getInstance("AES/CBC/PKCS7PADDING");

    // ruleid: AIK_java_crypto_weak-cipher-mode
    crypto.Cipher.getInstance("AES/CBC/PKCS7PADDING");

    // ruleid: AIK_java_crypto_weak-cipher-mode
    javax.crypto.Cipher.getInstance("AES/CBC/PKCS7PADDING");

    // ruleid: AIK_java_crypto_weak-cipher-mode
    KeyGenerator.getInstance("AES/CBC/PKCS7PADDING");

    // ruleid: AIK_java_crypto_weak-cipher-mode
    crypto.KeyGenerator.getInstance("AES/CBC/PKCS7PADDING");

    // ruleid: AIK_java_crypto_weak-cipher-mode
    javax.crypto.KeyGenerator.getInstance("AES/CBC/PKCS7PADDING");
  }
}

public class SecureEncryption {
    public static void main(String[] args) throws Exception {
        SecretKey key = generateKey(256);
        byte[] initVector = generateIV(12); // GCM recommends 12 bytes IV

        System.out.println(encrypt(key, initVector, "Hello World"));
    }

    public static SecretKey generateKey(int n) throws Exception {
        // Use a secure key generation method
        KeyGenerator keyGenerator = KeyGenerator.getInstance("AES");
        keyGenerator.init(n);
        return keyGenerator.generateKey();
    }

    public static byte[] generateIV(int n) {
        // Use a secure random number generator
        byte[] iv = new byte[n];
        new SecureRandom().nextBytes(iv);
        return iv;
    }

    public static String encrypt(SecretKey key, byte[] initVector, String value) {
        try {
            IvParameterSpec iv = new IvParameterSpec(initVector);
// ok: AIK_java_crypto_weak-cipher-mode
            Cipher cipher = Cipher.getInstance("AES/GCM/NoPadding");
            cipher.init(Cipher.ENCRYPT_MODE, key, iv);

            byte[] encrypted = cipher.doFinal(value.getBytes());
            return Base64.getEncoder().encodeToString(encrypted);
        } catch (Exception ex) {
            ex.printStackTrace();
        }
        return null;
    }
}