import pdi.jwt.{Jwt, JwtJson, JwtCirce, JwtAlgorithm, JwtClaim, JwtHeader, JwtOptions}

object UnsignedJwtTestCases {
  val secretKey = "test-secret-key-value-1234567890"
  val claim = JwtClaim(content = """{"sub":"alice"}""")
  val header = JwtHeader(JwtAlgorithm.HS256)

  def buildUnsignedTokenSingleArg(): String = {
    // ruleid: AIK_scala_unsigned_jwt
    Jwt.encode(claim)
  }

  def buildUnsignedTokenHeaderClaim(): String = {
    // ruleid: AIK_scala_unsigned_jwt
    Jwt.encode(header, claim)
  }

  def decodeWithoutVerification(token: String) = {
    // ruleid: AIK_scala_unsigned_jwt
    Jwt.decode(token)
  }

  def decodeJsonWithoutVerification(token: String) = {
    // ruleid: AIK_scala_unsigned_jwt
    JwtJson.decodeJson(token)
  }

  def decodeJsonAllWithoutVerificationCirce(token: String) = {
    // ruleid: AIK_scala_unsigned_jwt
    JwtCirce.decodeJsonAll(token)
  }

  def decodeRawWithoutVerification(token: String) = {
    // ruleid: AIK_scala_unsigned_jwt
    Jwt.decodeRaw(token)
  }

  def decodeRawAllWithoutVerification(token: String) = {
    // ruleid: AIK_scala_unsigned_jwt
    Jwt.decodeRawAll(token)
  }

  def buildOptionsSkippingSignature() = {
    // ruleid: AIK_scala_unsigned_jwt
    JwtOptions(signature = false)
  }

  def decodeWithSeparatelyBuiltOptions(token: String) = {
    // ok: AIK_scala_unsigned_jwt
    val opts = JwtOptions(signature = false)
    // ruleid: AIK_scala_unsigned_jwt
    Jwt.decodeAll(token, opts)
  }

  def decodeWithInlineNamedOptions(token: String) = {
    // ruleid: AIK_scala_unsigned_jwt
    Jwt.decode(token, JwtOptions(signature = false))
  }

  def decodeWithInlineDefaultOptions(token: String) = {
    // ruleid: AIK_scala_unsigned_jwt
    Jwt.decode(token, JwtOptions())
  }

  def decodeWithInlinePositionalUnsafeOptions(token: String) = {
    // ruleid: AIK_scala_unsigned_jwt
    Jwt.decode(token, JwtOptions(false, true, true, 0))
  }

  def decodeWithInlinePositionalOptionsAndKey(token: String) = {
    // ok: AIK_scala_unsigned_jwt
    Jwt.decode(token, JwtOptions(true, true, true, 0), Seq(JwtAlgorithm.HS256))
  }

  def decodeWithInlinePositionalOptions(token: String) = {
    // ruleid: AIK_scala_unsigned_jwt
    Jwt.decode(token, JwtOptions(true, true, true, 0))
  }

  def decodeJsonMultiline(token: String) = {
    JwtJson
      // ruleid: AIK_scala_unsigned_jwt
      .decodeJson(token, JwtOptions(signature = false))
  }

  def decodeWithKey(token: String) = {
    // ok: AIK_scala_unsigned_jwt
    Jwt.decode(token, secretKey, Seq(JwtAlgorithm.HS256))
  }

  def buildSignedToken(): String = {
    // ok: AIK_scala_unsigned_jwt
    Jwt.encode(claim, secretKey, JwtAlgorithm.HS256)
  }

  def decodeUnrelatedObject(payload: String) = {
    // ok: AIK_scala_unsigned_jwt
    SomeOtherObject.decode(payload)
  }

  def buildOptionsWithDefaults() = {
    // ok: AIK_scala_unsigned_jwt
    JwtOptions(leeway = 5)
  }

  def decodeJsonFourArgSafe(token: String) = {
    // ok: AIK_scala_unsigned_jwt
    JwtJson.decodeJson(token, secretKey, Seq(JwtAlgorithm.HS256), JwtOptions())
  }

  def isValidCheck(token: String) = {
    // ruleid: AIK_scala_unsigned_jwt
    Jwt.isValid(token)
  }

  def isValidCheckWithKey(token: String) = {
  // ok: AIK_scala_unsigned_jwt
  Jwt.isValid(token, secretKey, Seq(JwtAlgorithm.HS256))
  }
}

object SomeOtherObject {
  def decode(payload: String): String = payload
}