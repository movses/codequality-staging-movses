<?php

namespace App\Security;

use Lcobucci\JWT\Builder;
use Lcobucci\JWT\Signer\Hmac\Sha256;
use Lcobucci\JWT\Signer\None;
use SomeOther\Random\Builder as RandomBuilder;

use Firebase\JWT\JWT;
use Firebase\JWT\Key;
use Jose\Component\Signature\Algorithm\None as JoseNone;
use Jose\Component\Signature\AlgorithmManager;
use Jose\Component\Signature\Algorithm\HS256 as JoseHS256;
use Namshi\JOSE\JWS;

class JwtTest {

    public function testTruePositives() {
        // ruleid: AIK_php_unsigned_jwt
        $token1 = (new Builder())->issuedBy('http://example.com')->getToken();

        // ruleid: AIK_php_unsigned_jwt
        $token2 = (new \Lcobucci\JWT\Builder())->issuedBy('http://example.com')->getToken();

        // ruleid: AIK_php_unsigned_jwt
        $signer = new None();

        // ruleid: AIK_php_unsigned_jwt
        $signer2 = new \Lcobucci\JWT\Signer\None();

        $payload = ['user_id' => 123];
        $key = 'secret';
        
        // ruleid: AIK_php_unsigned_jwt
        $firebaseToken = JWT::encode($payload, $key, 'none');
        
        // ruleid: AIK_php_unsigned_jwt
        $firebaseToken2 = \Firebase\JWT\JWT::encode($payload, $key, 'none');
    }

    public function testTrueNegatives() {        
        $signer = new Sha256();
        $key = 'secret_key_here';

        // ok: AIK_php_unsigned_jwt
        $token1 = (new Builder())
            ->issuedBy('http://example.com')
            ->sign($signer, $key)
            ->getToken();

        // ok: AIK_php_unsigned_jwt
        $token2 = (new \Lcobucci\JWT\Builder())
            ->issuedBy('http://example.com')
            ->sign($signer, $key)
            ->getToken();

        $payload = ['user_id' => 123];
        
        // ok: AIK_php_unsigned_jwt
        $firebaseToken = JWT::encode($payload, $key, 'HS256');
    }

    public function testFalsePositives() {
        // ok: AIK_php_unsigned_jwt
        $unrelatedBuilder = (new RandomBuilder())->withData('x')->getToken();

    }

    public function testFalseNegatives() {
        $builder = new Builder();
        $builder->issuedBy('http://example.com');
        // ruleid: AIK_php_unsigned_jwt 
        $token = $builder->getToken(); 
    }
}

class ExpandedJwtTest {

    public function testNewTruePositives() {
        $jwtStr = "eyJhbGciOiBub25lIn0.eyIpZCI6MTIzfQ.";
        
        // ruleid: AIK_php_unsigned_jwt
        $decoded1 = JWT::decode($jwtStr, ['HS256', 'none']); 
        
        // ruleid: AIK_php_unsigned_jwt
        $decoded2 = \Firebase\JWT\JWT::decode($jwtStr, ['none', 'RS256']); 

        // ruleid: AIK_php_unsigned_jwt
        $keyObj = new Key('secret', 'none'); 

        // ruleid: AIK_php_unsigned_jwt
        $keyObj2 = new \Firebase\JWT\Key('secret', 'none');

        // ruleid: AIK_php_unsigned_jwt
        $joseAlg = new JoseNone();

        // ruleid: AIK_php_unsigned_jwt
        $joseAlg2 = new \Jose\Component\Signature\Algorithm\None();

        // ruleid: AIK_php_unsigned_jwt
        $jws1 = new JWS(['alg' => 'none']);

        // ruleid: AIK_php_unsigned_jwt
        $jws2 = new \Namshi\JOSE\JWS(['typ' => 'JWT', 'alg' => 'none']);
    }

    public function testNewTrueNegatives() {
        $jwtStr = "eyJhbGciOiJIUzI1NiJ9.eyIpZCI6MTIzfQ.signature";

        // ok: AIK_php_unsigned_jwt
        $decoded1 = JWT::decode($jwtStr, ['HS256', 'RS256']); 
        
        // ok: AIK_php_unsigned_jwt
        $keyObj = new Key('secret', 'HS256'); 

        // ok: AIK_php_unsigned_jwt
        $joseAlg = new JoseHS256();

        // ok: AIK_php_unsigned_jwt
        $jws1 = new JWS(['alg' => 'HS256']);
        
        // ok: AIK_php_unsigned_jwt
        $jws2 = new JWS(['typ' => 'JWT', 'alg' => 'RS512']);
    }

    public function testNewFalsePositives() {
        // ok: AIK_php_unsigned_jwt
        $safeKey = new Key('none', 'HS256'); 

        $config = ['theme' => 'none', 'mode' => 'dark']; 
        // ok: AIK_php_unsigned_jwt
        $unrelatedJws = new \SomeUnrelatedClass($config); 
    }

    public function testNewFalseNegatives() {
        $headers = [
            'typ' => 'JWT',
            'alg' => 'none'
        ];
        // ruleid: AIK_php_unsigned_jwt 
        $jws = new JWS($headers); 
    }
}

class EdgeCasesJwtTest {

    public function testLcobucciV4SecureFix() {
        $tokenBuilder = new Builder();
        $signer = new Sha256();
        $signingKey = 'my_secure_key';
        
        // ok: AIK_php_unsigned_jwt
        $token = $tokenBuilder
            ->issuedBy('http://example.com')
            ->getToken($signer, $signingKey);
    }

    public function testTaintDataFlows() {
        $payload = ['user_id' => 123];
        $key = 'secret';
        $alg = 'none';
        
        // ruleid: AIK_php_unsigned_jwt
        $firebaseToken = JWT::encode($payload, $key, $alg);
        
        $allowedAlgs = ['HS256', 'none'];
        $jwtStr = "eyJhbGciOiBub25lIn0.eyIpZCI6MTIzfQ.";
        
        // ruleid: AIK_php_unsigned_jwt
        $decoded = JWT::decode($jwtStr, $allowedAlgs);
        
        $badAlg = 'none'; 
        
        // ruleid: AIK_php_unsigned_jwt
        $keyObj = new Key('secret', $badAlg);
    }

    public function testAdhocoreTruePositives() {
        $secret = 'super_secret';
        $alg = 'none'; // Tainted source
        
        // ruleid: AIK_php_unsigned_jwt
        $jwt = new \Ahc\Jwt\JWT($secret, $alg);
    }

    public function testAdhocoreTrueNegatives() {
        // ok: AIK_php_unsigned_jwt
        $jwt = new \Ahc\Jwt\JWT('secret', 'HS256');
    }

    public function testAlgorithmManagerVulnerability() {
        
        $manager = new AlgorithmManager([
            new JoseHS256(),
            // ruleid: AIK_php_unsigned_jwt
            new JoseNone() 
        ]);
    }
}

class IntrafileTaintTest {
    private function getInsecureAlgorithm(): string {
        return 'none'; 
    }

    public function testDataFlowFromReturn() {
        $payload = ['user_id' => 123];
        $key = 'secret';

        $alg = $this->getInsecureAlgorithm();

        // ruleid: AIK_php_unsigned_jwt
        $firebaseToken = \Firebase\JWT\JWT::encode($payload, $key, $alg);
    }

    public function testDataFlowIntoArgument() {
        $badAlg = 'none'; 
        $this->wrapperMethodForDecoding("eyJhbGciOiBub25lIn0...", $badAlg);
    }

    private function wrapperMethodForDecoding(string $jwt, string $algorithm) {
        // ruleid: AIK_php_unsigned_jwt
        $keyObj = new \Firebase\JWT\Key('secret', $algorithm);
    }

    public function testBuilderPassedAcrossMethods() {
        $builder = new \Lcobucci\JWT\Builder();
        $builder->issuedBy('http://example.com');
        
        return $this->finalizeInsecureToken($builder);
    }

    private function finalizeInsecureToken($b) {
        // ruleid: AIK_php_unsigned_jwt
        return $b->getToken(); 
    }
}

class ManualJwtTest {

    public function testVulnerableManualDecodes($accessToken) {
        // ruleid: AIK_php_unsigned_jwt
        $payloadDirect = base64_decode(explode('.', $accessToken)[1]);

        $parts = explode('.', $accessToken);
        // ruleid: AIK_php_unsigned_jwt
        $payloadArray = base64_decode($parts[1]);

        // List destructuring
        list($header, $payload, $sig) = explode('.', $accessToken);
        // ruleid: AIK_php_unsigned_jwt
        $payloadDestruct = base64_decode($payload);

        // Array destructuring (PHP 7.1+)
        [$hdr, $pld, $signature] = explode('.', $accessToken);
        // ruleid: AIK_php_unsigned_jwt
        $payloadDestructShort = base64_decode($pld);
    }

    public function testSafeVariableNames($state, $dpopProof, $hmacToken) {
        // ok: AIK_php_unsigned_jwt
        $stateParts = explode('.', $state);
        $decodedState = base64_decode($stateParts[1]);

        // ok: AIK_php_unsigned_jwt
        $dpopPayload = base64_decode(explode('.', $dpopProof)[1]);

        // ok: AIK_php_unsigned_jwt
        list($h, $p, $s) = explode('.', $hmacToken);
        $decodedHmac = base64_decode($p);
    }

    public function testSafeManualVerificationWithHmac($jwtToken, $secret) {
        $parts = explode('.', $jwtToken);
        
        // ok: AIK_php_unsigned_jwt
        $payload = base64_decode($parts[1]);
        
        $signature = hash_hmac('sha256', $parts[0] . '.' . $parts[1], $secret, true);
        $expected = base64_decode($parts[2]);
        
        if (!hash_equals($signature, $expected)) {
            throw new Exception("Invalid Signature");
        }
    }

    public function testSafeManualVerificationWithRsa($customToken, $publicKey) {
        // ok: AIK_php_unsigned_jwt
        $decodedPayload = base64_decode(explode('.', $customToken)[1]);
        
        $parts = explode('.', $customToken);
        $data = $parts[0] . '.' . $parts[1];
        $signature = base64_decode($parts[2]);
        
        if (openssl_verify($data, $signature, $publicKey, OPENSSL_ALGO_SHA256) !== 1) {
            throw new Exception("Invalid RSA Signature");
        }
    }

    public function sign($string) {
		$salt = wp_salt('auth');
		return hash_hmac('sha256', $string, $salt, true);
	}

    public function verifySignature($signature, $message) {
        return hash_equals($this->sign($message), $signature);
    }

    public function decodeString($data) {
		return base64_decode(strtr($data, '-_', '+/'));
	}

    public function testHashEquals($jwtToken, $secret) {
        list($header, $body, $signature) = explode('.', $token);

        // Verify signature matches the supplied payload.
        if (!$this->verifySignature($this->decodeString($signature), sprintf('%s.%s', $header, $body))) {
            throw new wfJWTException('Invalid signature.');
        }

        // Test that the token is valid and not expired.
        $decodedHeader = base64_decode($header);

        if (!(is_string($decodedHeader) && $decodedHeader)) {
            throw new wfJWTException('Token header is invalid.');
        }

        $header = json_decode($decodedHeader, true);
        if (!(
            is_array($header) &&
            array_key_exists('alg', $header) &&
            $header['alg'] === 'HS256' &&
            $header['typ'] === 'JWT'
        )) {
            throw new wfJWTException('Token header is invalid.');
        }
        // ok: AIK_php_unsigned_jwt
        $decodedBody = base64_decode($body);
    }

    public function testManualEncodingConcat($payload) {
        $header = ['alg' => 'HS256', 'typ' => 'JWT'];
        
        $encodedHeader = base64_encode(json_encode($header));
        $encodedPayload = base64_encode(json_encode($payload));
        
        // ruleid: AIK_php_unsigned_jwt
        $jwt = $encodedHeader . '.' . $encodedPayload;
        
        // ruleid: AIK_php_unsigned_jwt
        return $jwt . '.' . base64_encode('fake_signature');
    }

    public function testManualEncodingSprintf($claims) {
        $header = array("typ" => "JWT", "alg" => "RS256");
        
        $b64head = base64_encode(json_encode($header));
        $b64body = base64_encode(json_encode($claims));
        
        // ruleid: AIK_php_unsigned_jwt
        $unsignedToken = sprintf('%s.%s', $b64head, $b64body);
    }
    
    public function testManualEncodingImplode($claims) {
        $header = ["alg" => "HS256"];
        
        $h = base64_encode(json_encode($header));
        $p = base64_encode(json_encode($claims));
        $s = base64_encode('signature');
        
        // ruleid: AIK_php_unsigned_jwt
        $token = implode('.', [$h, $p, $s]);
    }

    public function testSafeStringOperations($userData) {
        $genericData = ['user_id' => 123, 'role' => 'admin'];
        
        $encoded = base64_encode(json_encode($genericData));
        $fileExtension = 'txt';
        
        // ok: AIK_php_unsigned_jwt
        $filename = $encoded . '.' . $fileExtension;
        
        // ok: AIK_php_unsigned_jwt
        $formatted = sprintf('%s.%s', $encoded, 'backup');
    }

    public function samTest(){
        $header = ['alg' => 'none', 'typ' => 'JWT'];
        $payload = ['sub' => 'alice'];

        // ruleid: AIK_php_unsigned_jwt
        $jwt = rtrim(strtr(base64_encode(json_encode($header)), '+/', '-_'), '=') . '.' . rtrim(strtr(base64_encode(json_encode($payload)), '+/', '-_'), '=') . '.';
    }

    public function ppTest(){
        $header = json_encode(['typ' => 'JWT', 'alg' => 'HS256']);

        // Create token payload as a JSON string
        $payload = json_encode([
            "api_key" => $this->api_key,
            "exp" => $exp,
        ]);

        // Encode Header to Base64Url String
        $base64UrlHeader = str_replace(
            ['+', '/', '='], ['-', '_', ''], base64_encode($header)
        );

        // Encode Payload to Base64Url String
        $base64UrlPayload = str_replace(
            ['+', '/', '='], ['-', '_', ''], base64_encode($payload)
        );

        // Create Signature Hash
        $signature = hash_hmac(
            'sha256', $base64UrlHeader . "." . $base64UrlPayload, $this->api_secret, true
        );

        // Encode Signature to Base64Url String
        $base64UrlSignature = str_replace(
            ['+', '/', '='], ['-', '_', ''], base64_encode($signature)
        );

        // ok: AIK_php_unsigned_jwt
        return $base64UrlHeader . "." . $base64UrlPayload . "." . $base64UrlSignature;

    }
}

class RealWorldManualJwtTest {


    public function testSafeOauthArrayKeys($response, $refresh_token_data) {
        $idTokenStr = explode('.', $response['id_token'] ?? null)[1] ?? null;
        // ok: AIK_php_unsigned_jwt
        $decodedId = base64_decode($idTokenStr);
        
        return $decoded_access;
    }

    public function testSafeSodiumCryptoSign($claims, $secretBytes) {
        $header = [
            'typ' => 'JWT',
            'alg' => 'EdDSA',
            'kid' => '12345',
        ];

        $encHeader = base64_encode(json_encode($header));
        $encPayload = base64_encode(json_encode($claims));
        
        // ok: AIK_php_unsigned_jwt
        $signingInput = $encHeader . '.' . $encPayload;

        $signature = sodium_crypto_sign_detached($signingInput, $secretBytes);

        return $encHeader . '.' . $encPayload . '.' . base64_encode($signature);
    }

    public function testSafeGoogleOopSigner($payload, $privateKey) {
        $header = array('typ' => 'JWT', 'alg' => 'RS256');
        $payloadJson = json_encode($payload);
        
        $segments = array(
          base64_encode(json_encode($header)),
          base64_encode($payloadJson)
        );

        // ok: AIK_php_unsigned_jwt
        $signingInput = implode('.', $segments);
        
        $signer = new Google_Signer_P12($privateKey, 'password');
        $signature = $signer->sign($signingInput);
        
        return $signingInput . '.' . base64_encode($signature);
    }
    
    public function testSafeStaticValidatorWrapper($token, $secret) {
        $parts = explode('.', $token);
        
        // ok: AIK_php_unsigned_jwt
        $header = base64_decode($parts[0]);
        // ok: AIK_php_unsigned_jwt
        $payload = base64_decode($parts[1]);
        
        $encoded_regenerated_signature = base64_encode(
            self::generate_signature($parts[0] . '.' . $parts[1], $secret)
        );

        return hash_equals($encoded_regenerated_signature, $parts[2]);
    }
    
    private static function generate_signature(string $string, string $secret) {
        return hash_hmac('sha256', $string, $secret, true);
    }
}