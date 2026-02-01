Imports System
Imports System.Collections.Generic
Imports System.Drawing
Imports System.IO
Imports System.Net
Imports System.Reflection
Imports System.Threading

Class DnsSettings
    Public Shared AllowSelfSignedCert As Boolean = False

    Private Shared Sub Run(args As IEnumerable(Of String))
        ' ruleid: AIK_vb-disable-certificate-validation
        ServicePointManager.ServerCertificateValidationCallback += Function(sender, cert, chain, sslPolicyErrors) True

        If DnsSettings.AllowSelfSignedCert Then
            ' ruleid: AIK_vb-disable-certificate-validation
            ServicePointManager.ServerCertificateValidationCallback += Function(sender, cert, chain, sslPolicyErrors) True
        End If
    End Sub

    Public Sub ExampleMethod()
        ' ruleid: AIK_vb-disable-certificate-validation
        ServicePointManager.ServerCertificateValidationCallback += Function(sender, cert, chain, [error]) True
    End Sub

    Public Sub GetHttpClient(ipAddress As String, timeoutInSeconds As Integer)
        ' ruleid: AIK_vb-disable-certificate-validation
        ServicePointManager.ServerCertificateValidationCallback += Function(sender, cert, chain, sslPolicyError) True

        Dim EndPoint As String = "https://" & ipAddress & "/api"
        Dim httpClientHandler As New HttpClientHandler()

        ' ruleid: AIK_vb-disable-certificate-validation
        httpClientHandler.ServerCertificateCustomValidationCallback =
            Function(message, cert, chain, sslPolicyErrors)
                Return True
            End Function

        _client = New HttpClient(httpClientHandler) With {
            .BaseAddress = New Uri(EndPoint),
            .Timeout = TimeSpan.FromSeconds(timeoutInSeconds)
        }
    End Sub

Public Function Create() As HttpClient
    Dim httpClientHandler As New HttpClientHandler()
' TODO: Currently, VB.NET parser keeps only the "Then" part of compiler directive if -> opengrep issue
' #If Not NET462 Then
    ' ruleid: AIK_vb-disable-certificate-validation
    httpClientHandler.ServerCertificateCustomValidationCallback = Function(message, cert, chain, errors) True
' #Else
    ' ruleid: AIK_vb-disable-certificate-validation
    ServicePointManager.ServerCertificateValidationCallback += Function(sender, cert, chain, sslPolicyErrors) True
    ServicePointManager.SecurityProtocol = ServicePointManager.SecurityProtocol Or SecurityProtocolType.Tls12
' #End If

    Dim httpClient As New HttpClient(httpClientHandler)

    httpClient.BaseAddress = _baseUri.Normalize()

    httpClient.DefaultRequestHeaders.Clear()
    httpClient.DefaultRequestHeaders.Accept.Add(New MediaTypeWithQualityHeaderValue("application/json"))
    httpClient.DefaultRequestHeaders.Add("Authorization", "Bearer " & _token)
    httpClient.DefaultRequestHeaders.Add("User-Agent", ".NET Reporter")

    Return httpClient
End Function

<System.Diagnostics.Conditional("DEBUG")>
Public Sub ExampleDebugMethod()
    ' ok: AIK_vb-disable-certificate-validation
    ServicePointManager.ServerCertificateValidationCallback += Function(sender, cert, chain, [error]) True
End Sub

Public Shared Sub ConfigureSslPolicy(config As CertificateConfig)
    If _sslPolicyConfigured Then Return
    _sslPolicyConfigured = True
    ' ok: AIK_vb-disable-certificate-validation
    ServicePointManager.ServerCertificateValidationCallback +=
        Function(sender, cert, chain, sslPolicyErrors)
            If sslPolicyErrors = SslPolicyErrors.None Then Return True

            If config.AcceptAll Then Return True

            If cert IsNot Nothing AndAlso (config.AllowList?.Any(Function(acc) acc.ToLower() = cert.GetCertHashString().ToLower()) _
                                           .GetValueOrDefault(False)) Then Return True

            Return False
        End Function
End Sub

Public Shared Sub WithDangerousAcceptAny()
    Dim httpClientHandler As New HttpClientHandler()
    ' ruleid: AIK_vb-disable-certificate-validation
    httpClientHandler.ServerCertificateCustomValidationCallback = HttpClientHandler.DangerousAcceptAnyServerCertificateValidator
    ' ruleid: AIK_vb-disable-certificate-validation
    httpClientHandler.ServerCertificateCustomValidationCallback = Function(message, cert, chain, errors) True

    Using client As New HttpClient(httpClientHandler)
        ' Make your request...
    End Using
End Sub

End Class