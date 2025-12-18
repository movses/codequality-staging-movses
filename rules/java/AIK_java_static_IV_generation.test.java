package others;

import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.InputStream;
import java.io.OutputStream;
import javax.crypto.Cipher;
import javax.crypto.CipherOutputStream;
import javax.crypto.spec.IvParameterSpec;
import javax.crypto.spec.SecretKeySpec;

public class ARC4 {
  public static void encrypt() throws Exception {
    final byte[] buf = new byte[8192];
    final Cipher c = Cipher.getInstance("AES/CTR/NoPadding");
    c.init(
      Cipher.ENCRYPT_MODE,
      new SecretKeySpec("1234567890123456".getBytes(), "AES"),
      new IvParameterSpec(new byte[16])
    );
    final InputStream is = new FileInputStream(
      "/home/dheeraj/dash-junk/manifest1.mpd"
    );
    final OutputStream os = new CipherOutputStream(
      new FileOutputStream("/home/dheeraj/dash-junk/manifest1E.mpd"),
      c
    );
    SecretKeySpec keySpec = new SecretKeySpec(
      "1234567812345678".getBytes(),
      "AES"
    );
    String staticIV = "qwertyuiop";
// ruleid: AIK_java_static_IV_generation
    IvParameterSpec ivSpec = new IvParameterSpec(staticIV.getBytes());
// ruleid: AIK_java_static_IV_generation
    IvParameterSpec ivSpec = new IvParameterSpec("1234567812345678".getBytes());
    Cipher cipher = Cipher.getInstance("AES/GCM/NoPadding");
    cipher.init(Cipher.ENCRYPT_MODE, keySpec, ivSpec);
    while (true) {
      int n = is.read(buf);
      if (n == -1) break;
      os.write(buf, 0, n);
    }
    os.close();
    is.close();
  }

  public static void main(String[] args) throws Exception {
    encrypt();
  }

  public static byte[] aes_cbc_encrypt(byte[] data, byte[] key) {
    String iv = "\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0\0";
// ruleid: AIK_java_static_IV_generation
    IvParameterSpec ivSpec = new IvParameterSpec(iv.getBytes());
    byte[] output = null;
    try {
      SecretKeySpec keySpec = new SecretKeySpec(key, "AES");
      Cipher cipher = Cipher.getInstance("AES/CBC/NOPADDING");
      cipher.init(Cipher.ENCRYPT_MODE, keySpec, ivSpec);
      output = cipher.doFinal(data);
    } catch (Exception e) {
      e.printStackTrace();
    }
    return output;
  }

  public static String encryptPKCS5(String source, String key)
    throws Exception {
    byte[] sourceBytes = source.getBytes(StandardCharsets.UTF_8);
    byte[] keyBytes = key.getBytes();
    Cipher cipher = Cipher.getInstance("AES/CBC/PKCS5Padding");
    cipher.init(
      1,
      new SecretKeySpec(keyBytes, "AES"),
// ok: AIK_java_static_IV_generation
      new IvParameterSpec(key.substring(0, 16).getBytes())
    );
    byte[] decrypted = cipher.doFinal(sourceBytes);
    return Base64.encodeBase64String(decrypted);
  }

  public static String dncryptPKCS5(String source, String key)
    throws Exception {
    byte[] sourceBytes = Base64.decodeBase64(source);
    byte[] keyBytes = key.getBytes();
    Cipher cipher = Cipher.getInstance("AES/CBC/PKCS5Padding");
    cipher.init(
      2,
      new SecretKeySpec(keyBytes, "AES"),
// ok: AIK_java_static_IV_generation
      new IvParameterSpec(key.substring(0, 16).getBytes())
    );

    byte[] decrypted = cipher.doFinal(sourceBytes);

    return new String(decrypted);
  }
}


public class StaticIV {
    byte[] bytes = {
      (byte) 0,
      (byte) 0,
      (byte) 0,
      (byte) 0,
      (byte) 0,
      (byte) 0,
      (byte) 0,
      (byte) 0,
    };

  public void Usafe() {
// ruleid: AIK_java_static_IV_generation
    IvParameterSpec staticIvSpec = new IvParameterSpec(bytes);
  }
}

public class UnsafeIV {
  public void static() {
    byte[] bytes = {
      (byte) 0,
      (byte) 0,
      (byte) 0,
      (byte) 0,
      (byte) 0,
      (byte) 0,
      (byte) 0,
      (byte) 0,
    };
    // ruleid: AIK_java_static_IV_generation
    IvParameterSpec staticIvSpec = new IvParameterSpec(bytes);
  }

    public static String encrypt(String var0, byte[] var1) {
        String var2 = "";

        try {
            byte[] var3 = new byte[]{
                    1,
                    2,
                    3,
                    4,
                    5,
                    6,
                    7,
                    8
            };
            byte[] keyBytes;
            if (var0 != null && !var0.isEmpty()) {
                keyBytes = var0.getBytes();
            } else {
                keyBytes = "ilovethisgame".getBytes();
            }
            DESKeySpec var4 = new DESKeySpec(keyBytes);
            SecretKeyFactory var5 = SecretKeyFactory.getInstance("DES");
            SecretKey var6 = var5.generateSecret(var4);
            Cipher var7 = Cipher.getInstance("DES/CBC/PKCS5Padding");
// ruleid: AIK_java_static_IV_generation
            IvParameterSpec var8 = new IvParameterSpec(var3);
            var7.init(1, var6, var8);
            byte[] var10 = var7.doFinal(var1);
            var2 = Base64.getEncoder().encodeToString(var10);
        } catch (Exception var12) {
            var12.printStackTrace();
        }

        return var2;
    }

}
