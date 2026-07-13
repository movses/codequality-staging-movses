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