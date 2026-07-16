package com.example.security

import io.jsonwebtoken.Jwts
import io.jsonwebtoken.SignatureAlgorithm
import io.jsonwebtoken.security.Keys
import io.jsonwebtoken.JwtBuilder
import com.auth0.jwt.algorithms.Algorithm
import com.nimbusds.jwt.PlainJWT
import com.nimbusds.jwt.JWTClaimsSet
import com.example.custom.Algorithm as CustomAlgorithm
import java.util.Base64
import kotlin.io.encoding.Base64 as KtBase64
import kotlin.io.encoding.ExperimentalEncodingApi

class JwtComprehensiveTest {
    
    val secureKey = Keys.secretKeyFor(SignatureAlgorithm.HS256)
    val claims = JWTClaimsSet.Builder().subject("admin").build()

    fun testBasicSourcesAndSinks() {
        // ruleid: AIK_kotlin_unsigned_jwt
        Jwts.builder().setSubject("admin").compact()
        
        // ruleid: AIK_kotlin_unsigned_jwt
        io.jsonwebtoken.Jwts.builder().setSubject("admin").compact()
        
        // ruleid: AIK_kotlin_unsigned_jwt
        Algorithm.none()
        
        // ruleid: AIK_kotlin_unsigned_jwt
        com.auth0.jwt.algorithms.Algorithm.none()
        
        // ruleid: AIK_kotlin_unsigned_jwt
        PlainJWT(claims)
        
        // ruleid: AIK_kotlin_unsigned_jwt
        com.nimbusds.jwt.PlainJWT.parse("eyJhbGciOiJub25lIn0.")
        
        // ok: AIK_kotlin_unsigned_jwt
        Jwts.builder().setSubject("admin").signWith(secureKey).compact()
        
        // ok: AIK_kotlin_unsigned_jwt
        Algorithm.HMAC256("super_secret_key")
        
        // ok: AIK_kotlin_unsigned_jwt
        CustomAlgorithm.none()
    }

    @OptIn(ExperimentalEncodingApi::class)
    fun testManualParsing(jwt: String) {
        // ruleid: AIK_kotlin_unsigned_jwt
        Base64.getUrlDecoder().decode(jwt.split(".")[1])
        
        // ruleid: AIK_kotlin_unsigned_jwt
        Base64.getDecoder().decode(jwt.split("\\.").get(1))
        
        // ruleid: AIK_kotlin_unsigned_jwt
        android.util.Base64.decode(jwt.split(".")[1], android.util.Base64.DEFAULT)

        val parts = jwt.split(".")
        // ruleid: AIK_kotlin_unsigned_jwt
        Base64.getUrlDecoder().decode(parts[1])
        
        // ruleid: AIK_kotlin_unsigned_jwt
        KtBase64.UrlSafe.decode(parts.get(1))

        val (header, payload, signature) = jwt.split(".")
        // ruleid: AIK_kotlin_unsigned_jwt
        Base64.getUrlDecoder().decode(payload)
        
        // ruleid: AIK_kotlin_unsigned_jwt
        KtBase64.UrlSafe.decode(payload)

        val payloadSub = jwt.substringAfter(".").substringBefore(".")
        // ruleid: AIK_kotlin_unsigned_jwt
        Base64.getUrlDecoder().decode(payloadSub)

        // ruleid: AIK_kotlin_unsigned_jwt
        Base64.getUrlDecoder().decode(jwt.split(".").elementAt(1))

        // ruleid: AIK_kotlin_unsigned_jwt
        Base64.getUrlDecoder().decode(jwt.split(".").component2())

        // ruleid: AIK_kotlin_unsigned_jwt
        Base64.getUrlDecoder().decode(jwt.split(".").drop(1).first())

        // ruleid: AIK_kotlin_unsigned_jwt
        org.apache.commons.codec.binary.Base64.decodeBase64(jwt.split(".")[1])

        val (h, p, s) = jwt.split(".")
        // ok: AIK_kotlin_unsigned_jwt
        Base64.getUrlDecoder().decode(h)

        val csvParts = "name,age,city".split(",")
        // ok: AIK_kotlin_unsigned_jwt
        Base64.getUrlDecoder().decode(csvParts[1])
        
        val jwtParts = jwt.split(".")
        // ok: AIK_kotlin_unsigned_jwt
        Base64.getUrlDecoder().decode(jwtParts[0])

        // ok: AIK_kotlin_unsigned_jwt
        Base64.getUrlDecoder().decode(jwtParts[2])

        val authHeader = "Basic dXNlcjpwYXNz"
        val basicPayload = authHeader.substringAfter(" ").substringBefore(":")
        // ok: AIK_kotlin_unsigned_jwt
        Base64.getUrlDecoder().decode(basicPayload)

        val (first, second, third) = "a|b|c".split("|")
        // ok: AIK_kotlin_unsigned_jwt
        Base64.getUrlDecoder().decode(second)

        val someString = "randomBase64"
        // ok: AIK_kotlin_unsigned_jwt
        Base64.getDecoder().decode(someString)
    }

    fun testVulnerableScopeFunctions() {
        val bApply = Jwts.builder().apply { setSubject("admin") }
        // ruleid: AIK_kotlin_unsigned_jwt
        bApply.compact()

        val bAlso = Jwts.builder().also { it.setSubject("admin") }
        // ruleid: AIK_kotlin_unsigned_jwt
        bAlso.compact()

        val bLet = Jwts.builder().let {
            it.setSubject("admin")
            it 
        }
        // ruleid: AIK_kotlin_unsigned_jwt
        bLet.compact()

        val bRun = Jwts.builder().run {
            setSubject("admin")
            this
        }
        // ruleid: AIK_kotlin_unsigned_jwt
        bRun.compact()
    }

    fun testSecureScopeFunctions() {
        val safeApply = Jwts.builder().apply { signWith(secureKey) }
        // ok: AIK_kotlin_unsigned_jwt
        safeApply.compact()

        val safeAlso = Jwts.builder().also { it.signWith(secureKey) }
        // ok: AIK_kotlin_unsigned_jwt
        safeAlso.compact()

        val safeLet = Jwts.builder().let {
            it.signWith(secureKey)
            it
        }
        // ok: AIK_kotlin_unsigned_jwt
        safeLet.compact()

        val safeRun = Jwts.builder().run {
            signWith(secureKey)
            this
        }
        // ok: AIK_kotlin_unsigned_jwt
        safeRun.compact()
        
        val safeBuilder = Jwts.builder()
        safeBuilder.signWith(secureKey)
        // ok: AIK_kotlin_unsigned_jwt
        safeBuilder.compact()
    }

    fun testChainingAndReassignments() {
        val b1 = Jwts.builder()
        val b2 = b1.setSubject("admin")
        // ruleid: AIK_kotlin_unsigned_jwt
        b2.compact()
        
        val complexBuilder = Jwts.builder().apply {
            setSubject("admin")
        }.also {
            it.setAudience("users")
        }
        // ruleid: AIK_kotlin_unsigned_jwt
        complexBuilder.compact()

        val complexBuilderSafe = Jwts.builder().apply {
            setSubject("admin")
        }.also {
            it.signWith(secureKey)
        }
        // ok: AIK_kotlin_unsigned_jwt
        complexBuilderSafe.compact()
    }

    fun generateUnsignedBuilder(): JwtBuilder {
        return Jwts.builder().setSubject("intrafile_user")
    }

    fun testIntrafileSourceToSink() {
        val intraBuilder = generateUnsignedBuilder()
        
        // ruleid: AIK_kotlin_unsigned_jwt
        intraBuilder.compact()
    }
    
    fun compactUnsafeBuilder(builder: JwtBuilder): String {
        // ruleid: AIK_kotlin_unsigned_jwt
        return builder.compact()
    }
    
    fun testIntrafileSinkPass() {
        val b = Jwts.builder().setSubject("sink_test")
        compactUnsafeBuilder(b)
    }
}

class RobustManualJwtTest {

    fun testVulnerableManualDecodes(accessToken: String) {
        // ruleid: AIK_kotlin_unsigned_jwt
        val payloadDirect = Base64.getUrlDecoder().decode(accessToken.split(".")[1])

        val parts = accessToken.split(".")
        // ruleid: AIK_kotlin_unsigned_jwt
        val payloadArray = Base64.getUrlDecoder().decode(parts[1])

        val (header, payload, sig) = accessToken.split(".")
        // ruleid: AIK_kotlin_unsigned_jwt
        val payloadDestruct = Base64.getUrlDecoder().decode(payload)
    }

    fun testSafeVariableNames(state: String, dpopProof: String, hmacToken: String) {
        // ok: AIK_kotlin_unsigned_jwt
        val stateParts = state.split(".")
        Base64.getUrlDecoder().decode(stateParts[1])

        // ok: AIK_kotlin_unsigned_jwt
        val dpopPayload = Base64.getUrlDecoder().decode(dpopProof.split(".")[1])

        // ok: AIK_kotlin_unsigned_jwt
        val (h, p, s) = hmacToken.split(".")
        Base64.getUrlDecoder().decode(p)
    }

    fun testSafeManualVerificationWithMac(jwtToken: String) {
        val parts = jwtToken.split(".")
        // ok: AIK_kotlin_unsigned_jwt
        val payload = Base64.getUrlDecoder().decode(parts[1])
        
        val mac = Mac.getInstance("HmacSHA256")
        mac.init(secureKey)
    }

    fun testSafeManualVerificationWithSignature(customToken: String) {
        // ok: AIK_kotlin_unsigned_jwt
        val decoded = Base64.getUrlDecoder().decode(customToken.split(".")[1])
        
        val sig = Signature.getInstance("SHA256withRSA")
        sig.initVerify(publicKey)
    }

    fun testSafePreParsingWithJwts(token: String) {
        val parts = token.split(".")
        
        // ok: AIK_kotlin_unsigned_jwt
        val unverifiedPayload = Base64.getUrlDecoder().decode(parts[1])
        val kid = extractKid(unverifiedPayload)
        
        val parser = Jwts.parser().setSigningKey(getKey(kid)).build()
        parser.parseClaimsJws(token)
    }
    
    private fun extractKid(payload: ByteArray): String = "dummy_kid"
    private fun getKey(kid: String): ByteArray = ByteArray(32)

    fun testManualEncodingConcat(payloadMap: Map<String, Any>): String {
        // Taint Source
        val headerMap = mapOf("alg" to "HS256", "typ" to "JWT")
        
        val encodedHeader = Base64.getUrlEncoder().encodeToString(Gson().toJson(headerMap).toByteArray())
        val encodedPayload = Base64.getUrlEncoder().encodeToString(Gson().toJson(payloadMap).toByteArray())
        
        // ruleid: AIK_kotlin_unsigned_jwt
        val unsignedToken = "$encodedHeader.$encodedPayload"
        
        // ruleid: AIK_kotlin_unsigned_jwt
        return encodedHeader + "." + encodedPayload
    }

    fun testSafeKotlinOopVerification(token: String) {
        val parts = token.split(".")
        
        // ok: AIK_kotlin_unsigned_jwt
        val decodedPayload = Base64.getUrlDecoder().decode(parts[1])
        
        if (!myCryptoService.verifySignature(parts[0] + "." + parts[1], parts[2])) {
            throw SecurityException("Invalid token")
        }
    }

    fun testThreePartManualEncodingTemplate(payloadMap: Map<String, Any>): String {
        // Taint Source
        val headerMap = mapOf("alg" to "HS256", "typ" to "JWT")
        val h = Base64.getUrlEncoder().encodeToString(Gson().toJson(headerMap).toByteArray())
        val p = Base64.getUrlEncoder().encodeToString(Gson().toJson(payloadMap).toByteArray())
        val s = "unsigned_sig_value"
        
        // ruleid: AIK_kotlin_unsigned_jwt
        return "$h.$p.$s"
    }

    fun testManualEncodingJoinToString(payloadMap: Map<String, Any>): String {
        val headerMap = mapOf("alg" to "RS256", "typ" to "JWT")
        val h = Base64.getUrlEncoder().encodeToString(Gson().toJson(headerMap).toByteArray())
        val p = Base64.getUrlEncoder().encodeToString(Gson().toJson(payloadMap).toByteArray())
        
        // ruleid: AIK_kotlin_unsigned_jwt
        return listOf(h, p).joinToString(".")
    }

    fun testKotlinSpecificDecoders(genericToken: String) {
        val payload = genericToken.split(".")[1]
        
        // ruleid: AIK_kotlin_unsigned_jwt
        val decodedStr = Base64.getUrlDecoder().decode(payload).decodeToString()
        
        // ruleid: AIK_kotlin_unsigned_jwt
        val b64Bytes = payload.decodeBase64()
    }

    fun testOauthVariableIgnores(response: Map<String, String>, idToken: String) {
        val p1 = idToken.split(".")[1]
        // ok: AIK_kotlin_unsigned_jwt
        Base64.getUrlDecoder().decode(p1)
        
    }

    fun testSafeEncodingWithOopSigner(payloadMap: Map<String, Any>): String {
        val headerMap = mapOf("alg" to "HS256", "typ" to "JWT")
        val h = Base64.getUrlEncoder().encodeToString(Gson().toJson(headerMap).toByteArray())
        val p = Base64.getUrlEncoder().encodeToString(Gson().toJson(payloadMap).toByteArray())
        
        // ok: AIK_kotlin_unsigned_jwt
        val signingInput = "$h.$p"
        
        val signature = myCryptoService.sign(signingInput)
        
        return "$signingInput.$signature"
    }
}