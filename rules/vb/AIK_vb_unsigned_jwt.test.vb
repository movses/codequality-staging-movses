Imports System
Imports System.Collections.Generic
Imports System.Security.Claims
Imports System.Text
Imports System.IdentityModel.Tokens.Jwt
Imports Microsoft.IdentityModel.Tokens

Namespace TestCases
    Public Class UnsignedJwtTestCases
        Private ReadOnly signingCredentials As New SigningCredentials(
            New SymmetricSecurityKey(Encoding.UTF8.GetBytes("test-secret-key-value-1234567890")),
            SecurityAlgorithms.HmacSha256)

        Private ReadOnly signingKey As SecurityKey = New SymmetricSecurityKey(
            Encoding.UTF8.GetBytes("test-secret-key-value-1234567890"))

        Public Function BuildUnsignedToken(subject As String) As String
            ' ruleid: AIK_vb_unsigned_jwt
            Dim token = New JwtSecurityToken(
                issuer:="foobar",
                audience:="foobar-clients",
                claims:=New List(Of Claim) From {New Claim(ClaimTypes.Name, subject)},
                expires:=DateTime.UtcNow.AddMinutes(30))
            Return New JwtSecurityTokenHandler().WriteToken(token)
        End Function

        Public Function BuildUnsignedTokenDescriptor(subject As String) As String
            ' ruleid: AIK_vb_unsigned_jwt
            Dim descriptor = New SecurityTokenDescriptor With {
                .Subject = New ClaimsIdentity({New Claim(ClaimTypes.Name, subject)}),
                .Expires = DateTime.UtcNow.AddMinutes(30),
                .Issuer = "foobar"
            }
            Dim handler = New JwtSecurityTokenHandler()
            Dim token = handler.CreateToken(descriptor)
            Return handler.WriteToken(token)
        End Function

        Public Sub ConfigureValidationWithoutSignatureRequirement(parameters As TokenValidationParameters)
            ' ruleid: AIK_vb_unsigned_jwt
            parameters.RequireSignedTokens = False
        End Sub

        Public Sub ConfigureValidationSkippingSigningKeyCheck(parameters As TokenValidationParameters)
            ' ruleid: AIK_vb_unsigned_jwt
            parameters.ValidateIssuerSigningKey = False
        End Sub

        Public Sub ConfigureValidationWithBypassValidator(parameters As TokenValidationParameters)
            ' ruleid: AIK_vb_unsigned_jwt
            parameters.SignatureValidator = Function(token, validationParameters) New JwtSecurityToken(token)
        End Sub

        Public Function BuildManualNoneHeaderToken() As String
            ' ruleid: AIK_vb_unsigned_jwt
            Dim header = Base64UrlEncoder.Encode("{""alg"":""none"",""typ"":""JWT""}")
            Dim payload = Base64UrlEncoder.Encode("{""sub"":""alice""}")
            Return header & "." & payload & "."
        End Function

        Public Function BuildManualNoneHeaderWithSpacingAndCase() As String
            ' ruleid: AIK_vb_unsigned_jwt
            Dim header = Base64UrlEncoder.Encode("{ ""ALG""  :  ""NONE"" , ""typ"":""JWT"" }")
            Dim payload = Base64UrlEncoder.Encode("{""sub"":""alice""}")
            Return header & "." & payload & "."
        End Function

        Public Function BuildManualNoneHeaderSingleQuoted() As String
            ' ruleid: AIK_vb_unsigned_jwt
            Dim header = Base64UrlEncoder.Encode("{'alg':'none','typ':'JWT'}")
            Dim payload = Base64UrlEncoder.Encode("{'sub':'alice'}")
            Return header & "." & payload & "."
        End Function

        Public Function BuildSignedTokenWithPositionalArgs(audience As String) As String
            ' ok: AIK_vb_unsigned_jwt
            Dim token As JwtSecurityToken = New JwtSecurityToken(
                "foobar",
                audience,
                New List(Of Claim)(),
                DateTime.Now,
                DateTime.Now.AddDays(1),
                signingCredentials)
            Return New JwtSecurityTokenHandler().WriteToken(token)
        End Function

        Public Function ReferenceToUnrelatedAlgorithmField() As String
            ' ok: AIK_vb_unsigned_jwt
            Return "{""algorithm"":""none-standard"",""typ"":""JWT""}"
        End Function

        Public Function BuildSignedToken(subject As String) As String
            ' ok: AIK_vb_unsigned_jwt
            Dim token = New JwtSecurityToken(
                issuer:="foobar",
                audience:="foobar-clients",
                claims:=New List(Of Claim) From {New Claim(ClaimTypes.Name, subject)},
                expires:=DateTime.UtcNow.AddMinutes(30),
                signingCredentials:=signingCredentials)
            Return New JwtSecurityTokenHandler().WriteToken(token)
        End Function

        Public Function BuildSignedTokenDescriptor(subject As String) As String
            ' ok: AIK_vb_unsigned_jwt
            Dim descriptor = New SecurityTokenDescriptor With {
                .Subject = New ClaimsIdentity({New Claim(ClaimTypes.Name, subject)}),
                .Expires = DateTime.UtcNow.AddMinutes(30),
                .Issuer = "foobar",
                .SigningCredentials = signingCredentials
            }
            Dim handler = New JwtSecurityTokenHandler()
            Dim token = handler.CreateToken(descriptor)
            Return handler.WriteToken(token)
        End Function

        Public Function ValidateTokenProperly(token As String, parameters As TokenValidationParameters) As ClaimsPrincipal
            ' ok: AIK_vb_unsigned_jwt
            parameters.RequireSignedTokens = True
            parameters.ValidateIssuerSigningKey = True
            parameters.IssuerSigningKey = signingKey
            Dim handler = New JwtSecurityTokenHandler()
            Dim outToken As SecurityToken = Nothing
            Return handler.ValidateToken(token, parameters, outToken)
        End Function

        Public Function ParseExistingToken(tokenString As String) As JwtSecurityToken
            ' ok: AIK_vb_unsigned_jwt
            Return New JwtSecurityToken(tokenString)
        End Function

        Public Function BuildNoneAlgorithmCredentials() As SigningCredentials
            ' ruleid: AIK_vb_unsigned_jwt
            Return New SigningCredentials(signingKey, SecurityAlgorithms.None)
        End Function

        Public Function BuildTokenWithNoneAlgorithmCredentials(subject As String) As String
            ' ruleid: AIK_vb_unsigned_jwt
            Dim noneCredentials = New SigningCredentials(signingKey, SecurityAlgorithms.None)
            Dim token = New JwtSecurityToken(
                issuer:="foobar",
                audience:="foobar-clients",
                claims:=New List(Of Claim) From {New Claim(ClaimTypes.Name, subject)},
                expires:=DateTime.UtcNow.AddMinutes(30),
                signingCredentials:=noneCredentials)
            Return New JwtSecurityTokenHandler().WriteToken(token)
        End Function

        Public Function ReadTokenWithoutValidating(tokenString As String) As JwtSecurityToken
            ' ruleid: AIK_vb_unsigned_jwt
            Return New JwtSecurityTokenHandler().ReadJwtToken(tokenString)
        End Function

        Public Function ReadTokenDirectly(tokenString As String) As JwtSecurityToken
            ' ruleid: AIK_vb_unsigned_jwt
            Return CType(New JwtSecurityTokenHandler().ReadToken(tokenString), JwtSecurityToken)
        End Function

        Public Function ReadTokenViaVariable(tokenString As String) As JwtSecurityToken
            Dim handler = New JwtSecurityTokenHandler()
            ' ruleid: AIK_vb_unsigned_jwt
            Return CType(handler.ReadToken(tokenString), JwtSecurityToken)
        End Function

        Public Function ReadTokenViaHandlerParameter(handler As JwtSecurityTokenHandler, tokenString As String) As JwtSecurityToken
            ' ruleid: AIK_vb_unsigned_jwt
            Return CType(handler.ReadToken(tokenString), JwtSecurityToken)
        End Function

        Public Function BuildParametersWithSigningKeyResolver(validAudiences As String()) As TokenValidationParameters
            ' ok: AIK_vb_unsigned_jwt
            Dim validationParameters = New TokenValidationParameters With {
                .ValidateAudience = True,
                .ValidAudiences = validAudiences,
                .IssuerSigningKeyResolver = Function(tokenStr, securityToken, kid, vp)
                                                Dim jwt = TryCast(securityToken, JwtSecurityToken)
                                                If jwt Is Nothing Then
                                                    jwt = New JwtSecurityTokenHandler().ReadJwtToken(tokenStr)
                                                End If
                                                Return New List(Of SecurityKey) From {signingKey}
                                            End Function
            }
            Return validationParameters
        End Function

        Public Function ReadTokenOnUnrelatedType(handler As SomeOtherHandler, tokenString As String) As Object
            ' ok: AIK_vb_unsigned_jwt
            Return handler.ReadToken(tokenString)
        End Function

        Public Function BuildHmacAlgorithmCredentials() As SigningCredentials
            ' ok: AIK_vb_unsigned_jwt
            Return New SigningCredentials(signingKey, SecurityAlgorithms.HmacSha256)
        End Function

        Public Function ReadTokenSafely(tokenString As String, parameters As TokenValidationParameters) As ClaimsPrincipal
            ' ok: AIK_vb_unsigned_jwt
            Dim handler = New JwtSecurityTokenHandler()
            Dim outToken As SecurityToken = Nothing
            Return handler.ValidateToken(tokenString, parameters, outToken)
        End Function
    End Class

    Public Class SomeOtherHandler
        Public Function ReadToken(tokenString As String) As Object
            Return Nothing
        End Function
    End Class
End Namespace