package main

import (
	"crypto/hmac"
	"crypto/sha256"
	"encoding/base64"
	"encoding/json"
	"fmt"
	"github.com/golang-jwt/jwt/v5"
)

var testSecret = []byte("test-secret-key-value-1234567890")

func buildTokenWithNoneAlgorithm(subject string) (string, error) {
	// ruleid: AIK_go_unsigned_jwt
	token := jwt.NewWithClaims(jwt.SigningMethodNone, jwt.MapClaims{
		"sub": subject,
	})
	// ok: AIK_go_unsigned_jwt
	return token.SignedString(jwt.UnsafeAllowNoneSignatureType)
}

func getNoneSigningMethod() jwt.SigningMethod {
	// ruleid: AIK_go_unsigned_jwt
	return jwt.SigningMethodNone
}

func signWithNoneKey(token *jwt.Token) (string, error) {
	// ruleid: AIK_go_unsigned_jwt
	return token.SignedString(jwt.UnsafeAllowNoneSignatureType)
}

func parseTokenWithoutVerification(tokenString string) (*jwt.Token, error) {
	// ruleid: AIK_go_unsigned_jwt
	token, _, err := jwt.NewParser().ParseUnverified(tokenString, jwt.MapClaims{})
	return token, err
}

func buildManualNoneHeaderToken(payload string) string {
	// ruleid: AIK_go_unsigned_jwt
	header := base64.RawURLEncoding.EncodeToString([]byte(`{"alg":"none","typ":"JWT"}`))
	body := base64.RawURLEncoding.EncodeToString([]byte(payload))
	return header + "." + body + "."
}

func buildManualNoneHeaderViaMap(payload string) (string, error) {
	// ruleid: AIK_go_unsigned_jwt
	headerBytes, err := json.Marshal(map[string]string{"alg": "none", "typ": "JWT"})
	if err != nil {
		return "", err
	}
	header := base64.RawURLEncoding.EncodeToString(headerBytes)
	body := base64.RawURLEncoding.EncodeToString([]byte(payload))
	return header + "." + body + ".", nil
}

func buildManualNoneHeaderWithSpacingAndCase(payload string) string {
	// ruleid: AIK_go_unsigned_jwt
	header := base64.RawURLEncoding.EncodeToString([]byte(`{ "ALG"  :  "NONE" , "typ":"JWT" }`))
	body := base64.RawURLEncoding.EncodeToString([]byte(payload))
	return header + "." + body + "."
}

func buildManualSignedHeaderToken(payload string) string {
	// ok: AIK_go_unsigned_jwt
	header := base64.RawURLEncoding.EncodeToString([]byte(`{"alg":"HS256","typ":"JWT"}`))
	body := base64.RawURLEncoding.EncodeToString([]byte(payload))
	signingInput := header + "." + body
	mac := hmac.New(sha256.New, testSecret)
	mac.Write([]byte(signingInput))
	signature := base64.RawURLEncoding.EncodeToString(mac.Sum(nil))
	return signingInput + "." + signature
}

func referenceToUnrelatedAlgorithmField() string {
	// ok: AIK_go_unsigned_jwt
	return `{"algorithm":"none-standard","typ":"JWT"}`
}

func buildSignedToken(subject string) (string, error) {
	// ok: AIK_go_unsigned_jwt
	token := jwt.NewWithClaims(jwt.SigningMethodHS256, jwt.MapClaims{
		"sub": subject,
	})
	return token.SignedString(testSecret)
}

func parseTokenWithKey(tokenString string) (jwt.MapClaims, error) {
	// ok: AIK_go_unsigned_jwt
	claims := jwt.MapClaims{}
	_, err := jwt.ParseWithClaims(tokenString, claims, func(token *jwt.Token) (interface{}, error) {
		return testSecret, nil
	})
	return claims, err
}

func parseTokenPlain(tokenString string) (*jwt.Token, error) {
	// ok: AIK_go_unsigned_jwt
	return jwt.Parse(tokenString, func(token *jwt.Token) (interface{}, error) {
		if _, ok := token.Method.(*jwt.SigningMethodHMAC); !ok {
			return nil, fmt.Errorf("unexpected signing method: %v", token.Header["alg"])
		}
		return testSecret, nil
	})
}

// ruleid: AIK_go_unsigned_jwt
func buildManualUnsignedToken() string {
	// ok: AIK_go_unsigned_jwt
	header := base64.RawURLEncoding.EncodeToString(
		[]byte(`{"alg":"HS256","typ":"JWT"}`),
	)

	payload := base64.RawURLEncoding.EncodeToString(
		[]byte(`{"sub":"alice"}`),
	)

	jwtString := header + "." + payload + "."

	return jwtString
}

func buildManualSignedToken() string {
	// ok: AIK_go_unsigned_jwt
	header := base64.RawURLEncoding.EncodeToString(
		[]byte(`{"alg":"HS256","typ":"JWT"}`),
	)

	payload := base64.RawURLEncoding.EncodeToString(
		[]byte(`{"sub":"alice"}`),
	)

	mac := hmac.New(sha256.New, testSecret)
	mac.Write([]byte(header + "." + payload))
	signature := base64.RawURLEncoding.EncodeToString(mac.Sum(nil))

	jwtString := header + "." + payload + "." + signature

	return jwtString
}

func buildInlineUnsignedToken() string {
	// ruleid: AIK_go_unsigned_jwt
	return base64.RawURLEncoding.EncodeToString([]byte(`{"alg":"HS256","typ":"JWT"}`)) + "." +
		base64.RawURLEncoding.EncodeToString([]byte(`{"sub":"alice"}`)) + "."
}

func buildInlineSignedToken(signature string) string {
	// ok: AIK_go_unsigned_jwt
	return base64.RawURLEncoding.EncodeToString([]byte(`{"alg":"HS256","typ":"JWT"}`)) + "." +
		base64.RawURLEncoding.EncodeToString([]byte(`{"sub":"alice"}`)) + "." + signature
}

func buildInlineNoneHeaderToken() string {
	// ruleid: AIK_go_unsigned_jwt
	return base64.RawURLEncoding.EncodeToString([]byte(`{"alg":"none","typ":"JWT"}`)) + "." +
		base64.RawURLEncoding.EncodeToString([]byte(`{"sub":"alice"}`)) + "."
}

// ruleid: AIK_go_unsigned_jwt
func buildManualUnsignedHeaderDirectReturn(payload string) string {
	header := base64.RawURLEncoding.EncodeToString([]byte(`{"alg":"HS256","typ":"JWT"}`))
	body := base64.RawURLEncoding.EncodeToString([]byte(payload))
	return header + "." + body + "."
}

func buildManualSignedHeaderDirectReturn(payload string) string {
	// ok: AIK_go_unsigned_jwt
	header := base64.RawURLEncoding.EncodeToString([]byte(`{"alg":"HS256","typ":"JWT"}`))
	body := base64.RawURLEncoding.EncodeToString([]byte(payload))
	mac := hmac.New(sha256.New, testSecret)
	mac.Write([]byte(header + "." + body))
	signature := base64.RawURLEncoding.EncodeToString(mac.Sum(nil))
	return header + "." + body + "." + signature
}

// ruleid: AIK_go_unsigned_jwt
func buildUnsignedTokenWithErrorReturn() (string, error) {
	header := base64.RawURLEncoding.EncodeToString([]byte(`{"alg":"HS256","typ":"JWT"}`))
	payload := base64.RawURLEncoding.EncodeToString([]byte(`{"sub":"alice"}`))
	return header + "." + payload + ".", nil
}

func buildSignedTokenWithErrorReturn() (string, error) {
	// ok: AIK_go_unsigned_jwt
	header := base64.RawURLEncoding.EncodeToString([]byte(`{"alg":"HS256","typ":"JWT"}`))
	payload := base64.RawURLEncoding.EncodeToString([]byte(`{"sub":"alice"}`))
	mac := hmac.New(sha256.New, testSecret)
	mac.Write([]byte(header + "." + payload))
	signature := base64.RawURLEncoding.EncodeToString(mac.Sum(nil))
	return header + "." + payload + "." + signature, nil
}