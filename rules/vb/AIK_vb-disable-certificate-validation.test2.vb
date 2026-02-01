Imports Microsoft.AspNetCore.Mvc
Imports Microsoft.EntityFrameworkCore
Imports Net8_WebApi_InsecureApp.Data
Imports Net8_WebApi_InsecureApp.Models
Imports System.Net.Http.Headers
Imports System.ServiceModel.Syndication
Imports System.Text
Imports System.Text.Json
Imports System.Xml

Namespace Net8_WebApi_InsecureApp.Controllers

    ''' <summary>
    ''' Contrôleur démontrant la vulnérabilité API10:2023 - Unsafe Consumption of APIs
    ''' Ce contrôleur contient intentionnellement des vulnérabilités pour des fins éducatives
    ''' NE PAS UTILISER EN PRODUCTION
    ''' </summary>
    <ApiController>
    <Route("api/external")>
    Public Class Api10UnsafeConsumptionController
        Inherits ControllerBase

        Private ReadOnly _context As AppDbContext
        Private ReadOnly _httpClientFactory As IHttpClientFactory
        Private ReadOnly _logger As ILogger(Of Api10UnsafeConsumptionController)
        Private ReadOnly _configuration As IConfiguration
        Private ReadOnly _environment As IWebHostEnvironment

        Private Shared ReadOnly _unsafeClient As New HttpClient(New HttpClientHandler() With {
            ' VULNÉRABLE: Désactive la validation SSL
            ' ruleid: AIK_vb-disable-certificate-validation
            .ServerCertificateCustomValidationCallback = Function(sender, cert, chain, sslPolicyErrors) True,
            .AllowAutoRedirect = True,
            .MaxAutomaticRedirections = 10
        })

        <HttpPost("verify/user")>
        Public Async Function VerifyUser(<FromBody> request As UserVerification) As Task(Of IActionResult)
            ' VULNÉRABLE: Envoie des données sensibles à un service externe
            Dim verificationData = New With {
                .email = request.Email,
                .ssn = request.SocialSecurityNumber, ' VULNÉRABLE: SSN en clair
                .phone = request.Phone,
                .additionalData = request.AdditionalData
            }

            Dim apiConfig = Await _context.Set(Of ExternalApiConfig)() _
                .FirstOrDefaultAsync(Function(c) c.Name = "UserVerification")

            If apiConfig Is Nothing Then
                ' VULNÉRABLE: Utilise une URL par défaut non sécurisée
                apiConfig = New ExternalApiConfig() With {
                    .BaseUrl = "http://verification.untrusted-api.com",
                    .ValidateSsl = False
                }
            End If

            Dim url = $"{apiConfig.BaseUrl}/verify"
            Dim content As New StringContent(JsonSerializer.Serialize(verificationData), Encoding.UTF8, "application/json")

            ' VULNÉRABLE: Pas de validation du certificat SSL
            Dim handler As New HttpClientHandler() With {
                ' ruleid: AIK_vb-disable-certificate-validation
                .ServerCertificateCustomValidationCallback = Function(message, cert, chain, errors) True
            }

            Using client As New HttpClient(handler)
                Dim response = Await client.PostAsync(url, content)
                Dim responseContent = Await response.Content.ReadAsStringAsync()
                ' Problème: Lit toute la réponse en mémoire Risques:
                ' OutOfMemoryException avec grandes réponses
                ' DoS par épuisement mémoire

#Region "version corrigée"
                ' Configuration sécurisée du HttpClient
                ' ok: AIK_vb-disable-certificate-validation
                Dim handler2 As New HttpClientHandler() With {
                    .ServerCertificateCustomValidationCallback = Function(message, cert, chain, errors) False
                }

                Using client2 As New HttpClient(handler) With {
                    ' CORRECTION 3: Timeout approprié
                    .Timeout = TimeSpan.FromSeconds(30)
                }
                    ' CORRECTION 2: Validation de l'URL
                    If Not IsUrlAllowed(url) Then
                        Throw New InvalidOperationException("URL non autorisée")
                    End If

                    ' CORRECTION 4: Limite de taille pour la réponse
                    client.MaxResponseContentBufferSize = 10 * 1024 * 1024 ' 10 MB max

                    Dim response2 = Await client.PostAsync(url, content)

                    ' Vérifier la taille avant de lire
                    If response.Content.Headers.ContentLength > 10 * 1024 * 1024 Then
                        Throw New InvalidOperationException("Réponse trop grande")
                    End If

                    Dim responseContent2 = Await response.Content.ReadAsStringAsync()
                End Using
#End Region

                ' VULNÉRABLE: Parse et retourne directement la réponse
                Dim verificationResult = JsonSerializer.Deserialize(Of VerificationResponse)(responseContent)
                verificationResult.RawProviderData = responseContent

                Return Ok(verificationResult)
            End Using
        End Function
    End Class

    Public Class ExternalApiResponse
        Public Property FileUrl As String
        Public Property FileId As String
    End Class

End Namespace