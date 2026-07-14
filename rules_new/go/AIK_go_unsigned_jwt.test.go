package main

import (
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