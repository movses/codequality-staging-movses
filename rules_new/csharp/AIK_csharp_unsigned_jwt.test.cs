using System;
using System.Collections.Generic;
using System.Security.Claims;
using System.Text;
using System.IdentityModel.Tokens.Jwt;
using Microsoft.IdentityModel.Tokens;

namespace TestCases
{
    public class UnsignedJwtTestCases
    {
        private readonly SigningCredentials signingCredentials = new SigningCredentials(
            new SymmetricSecurityKey(Encoding.UTF8.GetBytes("test-secret-key-value-1234567890")),
            SecurityAlgorithms.HmacSha256);

        private readonly SecurityKey signingKey = new SymmetricSecurityKey(
            Encoding.UTF8.GetBytes("test-secret-key-value-1234567890"));

        public string BuildUnsignedToken(string subject)
        {
            // ruleid: AIK_csharp_unsigned_jwt
            var token = new JwtSecurityToken(
                issuer: "foobar",
                audience: "foobar-clients",
                claims: new List<Claim> { new Claim(ClaimTypes.Name, subject) },
                expires: DateTime.UtcNow.AddMinutes(30));
            return new JwtSecurityTokenHandler().WriteToken(token);
        }

        public string BuildUnsignedTokenDescriptor(string subject)
        {
            // ruleid: AIK_csharp_unsigned_jwt
            var descriptor = new SecurityTokenDescriptor
            {
                Subject = new ClaimsIdentity(new[] { new Claim(ClaimTypes.Name, subject) }),
                Expires = DateTime.UtcNow.AddMinutes(30),
                Issuer = "foobar"
            };
            var handler = new JwtSecurityTokenHandler();
            var token = handler.CreateToken(descriptor);
            return handler.WriteToken(token);
        }

        public void ConfigureValidationWithoutSignatureRequirement(TokenValidationParameters parameters)
        {
            // ruleid: AIK_csharp_unsigned_jwt
            parameters.RequireSignedTokens = false;
        }

        public void ConfigureValidationSkippingSigningKeyCheck(TokenValidationParameters parameters)
        {
            // ruleid: AIK_csharp_unsigned_jwt
            parameters.ValidateIssuerSigningKey = false;
        }

        public void ConfigureValidationWithBypassValidator(TokenValidationParameters parameters)
        {
            // ruleid: AIK_csharp_unsigned_jwt
            parameters.SignatureValidator = (token, validationParameters) => new JwtSecurityToken(token);
        }

        public string BuildManualNoneHeaderToken()
        {
            // ruleid: AIK_csharp_unsigned_jwt
            var header = Base64UrlEncoder.Encode("{\"alg\":\"none\",\"typ\":\"JWT\"}");
            var payload = Base64UrlEncoder.Encode("{\"sub\":\"alice\"}");
            return header + "." + payload + ".";
        }

        public string BuildManualNoneHeaderWithSpacingAndCase()
        {
            // ruleid: AIK_csharp_unsigned_jwt
            var header = Base64UrlEncoder.Encode("{ \"ALG\"  :  \"NONE\" , \"typ\":\"JWT\" }");
            var payload = Base64UrlEncoder.Encode("{\"sub\":\"alice\"}");
            return header + "." + payload + ".";
        }

        public string BuildManualNoneHeaderRawString()
        {
            // ruleid: AIK_csharp_unsigned_jwt
            var header = Base64UrlEncoder.Encode("""{"alg":"none","typ":"JWT"}""");
            var payload = Base64UrlEncoder.Encode("""{"sub":"alice"}""");
            return header + "." + payload + ".";
        }

        public string BuildManualNoneHeaderSingleQuoted()
        {
            // ruleid: AIK_csharp_unsigned_jwt
            var header = Base64UrlEncoder.Encode("{'alg':'none','typ':'JWT'}");
            var payload = Base64UrlEncoder.Encode("{'sub':'alice'}");
            return header + "." + payload + ".";
        }

        public string BuildSignedTokenWithPositionalArgs(string audience)
        {
            // ok: AIK_csharp_unsigned_jwt
            JwtSecurityToken token = new JwtSecurityToken(
                "foobar",
                audience,
                new List<Claim>(),
                DateTime.Now,
                DateTime.Now.AddDays(1),
                signingCredentials);
            return new JwtSecurityTokenHandler().WriteToken(token);
        }

        public string ReferenceToUnrelatedAlgorithmField()
        {
            // ok: AIK_csharp_unsigned_jwt
            return "{\"algorithm\":\"none-standard\",\"typ\":\"JWT\"}";
        }

        public string BuildSignedToken(string subject)
        {
            // ok: AIK_csharp_unsigned_jwt
            var token = new JwtSecurityToken(
                issuer: "foobar",
                audience: "foobar-clients",
                claims: new List<Claim> { new Claim(ClaimTypes.Name, subject) },
                expires: DateTime.UtcNow.AddMinutes(30),
                signingCredentials: signingCredentials);
            return new JwtSecurityTokenHandler().WriteToken(token);
        }

        public string BuildSignedTokenDescriptor(string subject)
        {
            // ok: AIK_csharp_unsigned_jwt
            var descriptor = new SecurityTokenDescriptor
            {
                Subject = new ClaimsIdentity(new[] { new Claim(ClaimTypes.Name, subject) }),
                Expires = DateTime.UtcNow.AddMinutes(30),
                Issuer = "foobar",
                SigningCredentials = signingCredentials
            };
            var handler = new JwtSecurityTokenHandler();
            var token = handler.CreateToken(descriptor);
            return handler.WriteToken(token);
        }

        public ClaimsPrincipal ValidateTokenProperly(string token, TokenValidationParameters parameters)
        {
            // ok: AIK_csharp_unsigned_jwt
            parameters.RequireSignedTokens = true;
            parameters.ValidateIssuerSigningKey = true;
            parameters.IssuerSigningKey = signingKey;
            var handler = new JwtSecurityTokenHandler();
            return handler.ValidateToken(token, parameters, out _);
        }

        public JwtSecurityToken ParseExistingToken(string tokenString)
        {
            // ok: AIK_csharp_unsigned_jwt
            return new JwtSecurityToken(tokenString);
        }

        public SigningCredentials BuildNoneAlgorithmCredentials()
        {
            // ruleid: AIK_csharp_unsigned_jwt
            return new SigningCredentials(signingKey, SecurityAlgorithms.None);
        }

        public string BuildTokenWithNoneAlgorithmCredentials(string subject)
        {
            // ruleid: AIK_csharp_unsigned_jwt
            var noneCredentials = new SigningCredentials(signingKey, SecurityAlgorithms.None);
            var token = new JwtSecurityToken(
                issuer: "foobar",
                audience: "foobar-clients",
                claims: new List<Claim> { new Claim(ClaimTypes.Name, subject) },
                expires: DateTime.UtcNow.AddMinutes(30),
                signingCredentials: noneCredentials);
            return new JwtSecurityTokenHandler().WriteToken(token);
        }

        public JwtSecurityToken ReadTokenWithoutValidating(string tokenString)
        {
            // ruleid: AIK_csharp_unsigned_jwt
            return new JwtSecurityTokenHandler().ReadJwtToken(tokenString);
        }

        public JwtSecurityToken ReadTokenDirectly(string tokenString)
        {
            // ruleid: AIK_csharp_unsigned_jwt
            return (JwtSecurityToken)new JwtSecurityTokenHandler().ReadToken(tokenString);
        }

        public JwtSecurityToken ReadTokenViaVariable(string tokenString)
        {
            var handler = new JwtSecurityTokenHandler();
            // ruleid: AIK_csharp_unsigned_jwt
            return (JwtSecurityToken)handler.ReadToken(tokenString);
        }

        public JwtSecurityToken ReadTokenViaHandlerParameter(JwtSecurityTokenHandler handler, string tokenString)
        {
            // ruleid: AIK_csharp_unsigned_jwt
            return (JwtSecurityToken)handler.ReadToken(tokenString);
        }

        public TokenValidationParameters BuildParametersWithSigningKeyResolver(string[] validAudiences)
        {
            // ok: AIK_csharp_unsigned_jwt
            var validationParameters = new TokenValidationParameters
            {
                ValidateAudience = true,
                ValidAudiences = validAudiences,
                IssuerSigningKeyResolver = (tokenStr, securityToken, kid, vp) =>
                {
                    var jwt = securityToken as JwtSecurityToken
                        ?? new JwtSecurityTokenHandler().ReadJwtToken(tokenStr);
                    return new List<SecurityKey> { signingKey };
                }
            };
            return validationParameters;
        }

        public object ReadTokenOnUnrelatedType(SomeOtherHandler handler, string tokenString)
        {
            // ok: AIK_csharp_unsigned_jwt
            return handler.ReadToken(tokenString);
        }

        public SigningCredentials BuildHmacAlgorithmCredentials()
        {
            // ok: AIK_csharp_unsigned_jwt
            return new SigningCredentials(signingKey, SecurityAlgorithms.HmacSha256);
        }

        public ClaimsPrincipal ReadTokenSafely(string tokenString, TokenValidationParameters parameters)
        {
            // ok: AIK_csharp_unsigned_jwt
            var handler = new JwtSecurityTokenHandler();
            return handler.ValidateToken(tokenString, parameters, out _);
        }

        public string SerializeWithFormatting(object payload)
        {
            // ok: AIK_csharp_unsigned_jwt
            return JsonConvert.SerializeObject(payload, Formatting.None);
        }
    }

    public class SomeOtherHandler
    {
        // ok: AIK_csharp_unsigned_jwt
        public object ReadToken(string tokenString) => null;
    }
}