import io.jsonwebtoken.Jwts;
import io.jsonwebtoken.Claims;
import io.jsonwebtoken.security.Keys;
import com.nimbusds.jwt.PlainJWT;
import com.nimbusds.jwt.SignedJWT;
import com.nimbusds.jwt.JWTClaimsSet;
import com.nimbusds.jose.JWSHeader;
import com.nimbusds.jose.JWSAlgorithm;
import com.nimbusds.jose.crypto.MACSigner;

import java.security.Key;
import java.text.ParseException;

public class UnsignedJwtTestCases {

    private Key signingKey = Keys.hmacShaKeyFor("test-secret-key-value-1234567890".getBytes());

    public String buildTokenWithoutSigning(String subject) {
        // ruleid: AIK_java_unsigned_jwt
        String token = Jwts.builder()
                .setSubject(subject)
                .setIssuer("aikido")
                .compact();
        return token;
    }

    public String buildTokenWithClaimsNoSignature(String userId, String role) {
        // ruleid: AIK_java_unsigned_jwt
        return Jwts.builder()
                .claim("userId", userId)
                .claim("role", role)
                .compact();
    }

     public void initParserWithKeyLocator() {
        // ok: AIK_java_unsigned_jwt
        this.jwtParser = Jwts.parser().keyLocator(header -> {
                    String kid = getKid(header);
                    if (StringUtils.isNotBlank(kid)) {
                        return secretKeyMap.get(kid);
                    } else {
                        return secretKeyMap.get(JwtConstants.DEFAULT_KID);
                    }
                })
                .json(new JacksonDeserializer<>(objectMapper))
                .build();
    }

    public Claims parseTokenWithoutVerification(String token) {
        // ruleid: AIK_java_unsigned_jwt
        return Jwts.parserBuilder()
                .build()
                .parseClaimsJws(token)
                .getBody();
    }

    public Claims parseTokenNewApiNoKey(String token) {
        // ruleid: AIK_java_unsigned_jwt
        return Jwts.parser()
                .build()
                .parseSignedClaims(token)
                .getPayload();
    }

    public String buildPlainNimbusJwt(String subject) {
        // ruleid: AIK_java_unsigned_jwt
        PlainJWT jwt = new PlainJWT(new JWTClaimsSet.Builder()
                .subject(subject)
                .build());
        return jwt.serialize();
    }

    public PlainJWT parsePlainNimbusJwt(String token) throws ParseException {
        // ruleid: AIK_java_unsigned_jwt
        return PlainJWT.parse(token);
    }

    public String buildSignedToken(String subject) {
        // ok: AIK_java_unsigned_jwt
        String token = Jwts.builder()
                .setSubject(subject)
                .setIssuer("aikido")
                .signWith(signingKey)
                .compact();
        return token;
    }

    public String buildSignedTokenWithClaims(String userId, String role) {
        // ok: AIK_java_unsigned_jwt
        return Jwts.builder()
                .claim("userId", userId)
                .claim("role", role)
                .signWith(signingKey)
                .compact();
    }

    public Claims parseTokenWithKey(String token) {
        // ok: AIK_java_unsigned_jwt
        return Jwts.parserBuilder()
                .setSigningKey(signingKey)
                .build()
                .parseClaimsJws(token)
                .getBody();
    }

    public Claims parseTokenNewApiWithKey(String token) {
        // ok: AIK_java_unsigned_jwt
        return Jwts.parser()
                .verifyWith((javax.crypto.SecretKey) signingKey)
                .build()
                .parseSignedClaims(token)
                .getPayload();
    }

    public String buildSignedNimbusJwt(String subject) throws Exception {
        // ok: AIK_java_unsigned_jwt
        JWTClaimsSet claims = new JWTClaimsSet.Builder()
                .subject(subject)
                .build();
        SignedJWT signedJWT = new SignedJWT(
                new JWSHeader(JWSAlgorithm.HS256),
                claims);
        signedJWT.sign(new MACSigner("test-secret-key-value-1234567890"));
        return signedJWT.serialize();
    }

    public SignedJWT parseSignedNimbusJwt(String token) throws ParseException {
        // ok: AIK_java_unsigned_jwt
        return SignedJWT.parse(token);
    }

    public String buildTokenWithNoneAlgorithm(String subject) {
        // ok: AIK_java_unsigned_jwt
        return Jwts.builder()
                .setSubject(subject)
                .signWith(io.jsonwebtoken.SignatureAlgorithm.NONE, "")
                .compact();
    }

    private String getVetImpressJwt(LoginDetailsTO login) {
        String viId = systemParameterCache.getValue(login);
        String viUserName = systemParameterCache.getValue(login);
        String viPass = systemParameterCache.getValue(login);
        // ruleid: AIK_java_unsigned_jwt
        return Jwts.builder()
                .setIssuer(JWT_CLAIMS_ISSUER)
                .claim("id", viId)
                .claim("username", viUserName)
                .claim("password", viPass)
                .compact();
    }
}