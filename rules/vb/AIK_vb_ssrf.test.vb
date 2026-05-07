Imports System.Collections.Specialized
Imports System.IO
Imports System.Net
Imports System.Net.Http
Imports System.Runtime.CompilerServices
Imports Database
Imports Grpc.Core
Imports GrpcGreeter
Imports Microsoft.AspNetCore.Builder
Imports Microsoft.AspNetCore.Hosting
Imports Microsoft.AspNetCore.Http
Imports Microsoft.AspNetCore.Mvc
Imports Microsoft.EntityFrameworkCore
Imports Microsoft.Extensions.Logging

Namespace Api.Endpoints
    Public Module UserEndpoints
        <Extension()>
        Public Function GetPostAsync(client As HttpClient, url As String) As Task(Of HttpResponseMessage)
            ' ruleid: AIK_vb_ssrf
            Return client.PostAsync(url, Nothing)
        End Function

        <Extension()>
        Public Sub MapUserEndpoints(ByVal app As WebApplication)
            Dim group = app.MapGroup("/api/users").WithTags("Users")

            group.MapGet("/fetch-profile", Async Function(url As String)
                Using httpClient As New HttpClient()
                    ' ruleid: AIK_vb_ssrf
                    Dim response = Await httpClient.GetStringAsync(url)
                    Return Results.Ok(New With {.content = response})
                End Using
            End Function)
        End Sub
    End Module
End Namespace

Namespace GrpcGreeter.Services
    <ApiController>
    <Route("[controller]")>
    Public Class ProxyController
        Inherits ControllerBase

        Private ReadOnly _client As HttpClient

        Public Sub New(client As HttpClient)
            _client = client
        End Sub

        <HttpGet("fetch")>
        Public Async Function GetFromTarget(targetHost As String) As Task(Of IActionResult)
            
            ' ruleid: AIK_vb_ssrf
            Dim response = Await _client.GetAsync($"https://{targetHost}/yo")
            
            Return Ok("Done")
        End Function
    End Class

    Public Class LegacyProxyController
        Inherits Controller

        Private ReadOnly _client As HttpClient

        Public Sub New()
            _client = New HttpClient()
        End Sub

        <HttpPost>
        Public Async Function ForwardRequest() As Task(Of ActionResult)
            
            ' Extracting input directly from the inherited Request object's form collection
            Dim targetHost As String = Request.Form("destination_server").ToString()
            
            ' ruleid: AIK_vb_ssrf
            Await _client.GetAsync(String.Format("https://{0}/yo", targetHost))
            
            Return View()
        End Function
    End Class
    
    Public Class GreeterService
        Inherits Controller

        Private ReadOnly _logger As ILogger(Of GreeterService)
        Private ReadOnly _httpClient As HttpClient
        Private Const Resource As String = "external/siblingModeration"

        Public Sub New(logger As ILogger(Of GreeterService))
            _logger = logger
            _httpClient = New HttpClient()
        End Sub

        Private Function foobar(input As String) As String
            Return input
        End Function

        Public Overrides Async Function SayHello(request As HelloRequest, context As ServerCallContext) As Task(Of HelloReply)
            ' ruleid: AIK_vb_ssrf
            Await _httpClient.SendAsync(New HttpRequestMessage(HttpMethod.Head, request.Name))
            ' ok: AIK_vb_ssrf
            Await _httpClient.SendAsync(New HttpRequestMessage(HttpMethod.Head, "request.Name"))
            ' ruleid: AIK_vb_ssrf
            Await _httpClient.SendAsync(New HttpRequestMessage(HttpMethod.Head, "request.Name" & request.Name))
            ' ruleid: AIK_vb_ssrf
            Await _httpClient.SendAsync(New HttpRequestMessage(HttpMethod.Head, "https://google.com/" & request.Name))
            ' ruleid: AIK_vb_ssrf
            Await _httpClient.SendAsync(New HttpRequestMessage(HttpMethod.Head, "com/" & request.Name))
            ' ruleid: AIK_vb_ssrf
            Await _httpClient.SendAsync(New HttpRequestMessage(HttpMethod.Head, "/com/" & request.Name))
            ' ruleid: AIK_vb_ssrf
            Await _httpClient.SendAsync(New HttpRequestMessage(HttpMethod.Head, "//" & request.Name))
            ' ruleid: AIK_vb_ssrf
            Await _httpClient.SendAsync(New HttpRequestMessage(HttpMethod.Head, "https://" & request.Name))
            ' ok: AIK_vb_ssrf
            Await _httpClient.SendAsync(New HttpRequestMessage(HttpMethod.Head, "https://" & CBool(request.Name)))
            
            ' ok: AIK_vb_ssrf
            Await _httpClient.SendAsync(New HttpRequestMessage(HttpMethod.Head, "https://" & Double.Parse(request.Name).ToString()))
            
            ' ruleid: AIK_vb_ssrf
            Await _httpClient.SendAsync(New HttpRequestMessage(HttpMethod.Head, $"HTTPS://google.com/{request.Name}"))
            ' ruleid: AIK_vb_ssrf
            Await _httpClient.SendAsync(New HttpRequestMessage(HttpMethod.Head, $"https://{request.Name}"))
            ' ruleid: AIK_vb_ssrf
            Await _httpClient.SendAsync(New HttpRequestMessage(HttpMethod.Head, $"HTTPS://{request.Name}"))
            
            Dim notBad As String = "notBad"
            
            ' ok: AIK_vb_ssrf
            Await _httpClient.SendAsync(New HttpRequestMessage(HttpMethod.Head, $"HTTPS://{notBad}/"))
            ' ruleid: AIK_vb_ssrf
            Await _httpClient.SendAsync(New HttpRequestMessage(HttpMethod.Head, $"HTTPS/{request.Name}"))
            ' ruleid: AIK_vb_ssrf
            Await _httpClient.SendAsync(New HttpRequestMessage(HttpMethod.Head, $"/test/{request.Name}/test/{request.SirName}"))
            ' ruleid: AIK_vb_ssrf
            Await _httpClient.SendAsync(New HttpRequestMessage(HttpMethod.Head, "com/" & request.Name & "/com/" & request.Name))
            
            Dim SUT = New With { .Request = CType(Nothing, HttpRequestMessage) }
            
            ' ruleid: AIK_vb_ssrf
            SUT.Request = New HttpRequestMessage(HttpMethod.Get, New Uri($"https://localhost/search?{request.SirName}"))
            ' ruleid: AIK_vb_ssrf
            SUT.Request = New HttpRequestMessage(HttpMethod.Get, New Uri($"https://localhost/search?blabal={request.SirName}"))
            ' ok: AIK_vb_ssrf
            SUT.Request = New HttpRequestMessage(HttpMethod.Get, New Uri($"https://localhost/search?blabal=blbl&{{}}=balbla"))
            
            ' ruleid: AIK_vb_ssrf
            Await _httpClient.GetAsync($"{Resource}/children?Year={request.SirName}&Month={request.Name}")
            ' ruleid: AIK_vb_ssrf
            Await _httpClient.GetAsync($"{request.SirName}/children?Year={request.SirName}&Month={request.Name}")
            ' ruleid: AIK_vb_ssrf
            Await _httpClient.GetAsync($"/v1/services{request}")

            ' Recreated group context mapping for the remaining examples
            Dim builder = WebApplication.CreateBuilder()
            Dim app = builder.Build()
            Dim group = app.MapGroup("/api/users").WithTags("Users")

            group.MapGet("/fetch-profile", Async Function(url As String)
                Using httpClient As New HttpClient()
                    ' ruleid: AIK_vb_ssrf
                    Dim response = Await httpClient.GetStringAsync(url)
                    Return Results.Ok(New With {.content = response})
                End Using
            End Function)

            group.MapGet("/fetch-profile2", Async Function(url As String)
                Using httpClient As New HttpClient()
                    ' ruleid: AIK_vb_ssrf
                    Dim response = Await httpClient.GetAsync(url)
                    Return Results.Ok(New With {.content = response})
                End Using
            End Function)

            group.MapGet("/fetch-profile3", Async Function(url As String)
                Using httpClient As New HttpClient()
                    ' ruleid: AIK_vb_ssrf
                    Dim response = Await httpClient.GetByteArrayAsync(url)
                    Return Results.Ok(New With {.content = response})
                End Using
            End Function)

            group.MapGet("/fetch-profile4", Async Function(url As String)
                Using httpClient As New HttpClient()
                    ' ruleid: AIK_vb_ssrf
                    Dim response = Await httpClient.GetStreamAsync(url)
                    Return Results.Ok(New With {.content = response})
                End Using
            End Function)

            group.MapGet("/fetch-profile5", Async Function(url As String)
                Using httpClient As New HttpClient()
                    ' ruleid: AIK_vb_ssrf
                    Dim response = Await httpClient.PatchAsync(url, Nothing)
                    Return Results.Ok(New With {.content = response})
                End Using
            End Function)

            group.MapGet("/fetch-profile6", Async Function(url As String)
                Using httpClient As New HttpClient()
                    ' ruleid: AIK_vb_ssrf
                    Dim response = Await httpClient.GetPostAsync(url) ' Now supported by the extension method
                    Return Results.Ok(New With {.content = response})
                End Using
            End Function)

            group.MapGet("/fetch-profile7", Async Function(url As String)
                Using httpClient As New HttpClient()
                    ' ruleid: AIK_vb_ssrf
                    Dim response = Await httpClient.PutAsync(url, Nothing)
                    Return Results.Ok(New With {.content = response})
                End Using
            End Function)

            group.MapGet("/fetch-profile8", Async Function(url As String)
                Using httpClient As New HttpClient()
                    ' ruleid: AIK_vb_ssrf
                    Dim response = Await httpClient.PostAsync(url, Nothing)
                    Return Results.Ok(New With {.content = response})
                End Using
            End Function)

            Return New HelloReply With {
                .Message = "Hello " & request.Name
            }
        End Function

        Public Overrides Async Function StreamingFromServer(
            request As ExampleRequest,
            responseStream As IServerStreamWriter(Of ExampleResponse),
            context As ServerCallContext
        ) As Task
            Dim client As New HttpClient()
            ' ruleid: AIK_vb_ssrf
            Await client.GetAsync(request.Name)

            Dim inputVal123 As String = "dummyValue" 
            ' ok: AIK_vb_ssrf
            Await client.GetAsync(inputVal123)

            Return ' Task return implicit in Async Function
        End Function

        Public Overrides Async Function StreamingFromClient(
            requestStream As IAsyncStreamReader(Of ExampleRequest),
            context As ServerCallContext
        ) As Task(Of ExampleResponse)
            While Await requestStream.MoveNext()
                Dim message = requestStream.Current
                Dim client As New HttpClient()
                
                ' ruleid: AIK_vb_ssrf
                Await client.PutAsync(message, Nothing)

                ' ruleid: AIK_vb_ssrf
                Await client.PutAsync(New Uri(message), Nothing)

                ' ruleid: AIK_vb_ssrf
                Await client.PostAsync(New Uri(message), Nothing)

                ' ruleid: AIK_vb_ssrf
                Await client.GetStringAsync(foobar(message))
            End While
            
            Return New ExampleResponse()
        End Function

        Public Overloads Async Function SayHello2(request As HelloRequest, context As ServerCallContext) As Task(Of HelloReply)
            ' Renamed duplicate method from SayHello to SayHello2 for VB compiler
            ' ruleid: AIK_vb_ssrf
            Await _httpClient.SendAsync(New HttpRequestMessage(HttpMethod.Head, String.Format("https://{0}/yo", request.Name)))
            ' ruleid: AIK_vb_ssrf
            Await _httpClient.SendAsync(New HttpRequestMessage(HttpMethod.Head, String.Format("https://google.com/yo", request.Name)))

            Return New HelloReply With {
                .Message = "Hello " & request.Name
            }
        End Function

        Public Overloads Async Function StreamingFromServer2(
            request As ExampleRequest,
            responseStream As IServerStreamWriter(Of ExampleResponse),
            context As ServerCallContext
        ) As Task
            Dim client As New HttpClient()
            ' ruleid: AIK_vb_ssrf
            Await client.GetAsync(String.Format("https://{0}/yo", request.Name))

            Dim inputVal123 As String = "dummyValue" 
            ' ok: AIK_vb_ssrf
            Await client.GetAsync(String.Format("https://{0}/yo", inputVal123))
            ' ruleid: AIK_vb_ssrf
            Await client.GetAsync(String.Format("https://www.google.com/{0}/yo", request.Name))

            Return
        End Function

        Public Overloads Async Function StreamingFromClient2(
            requestStream As IAsyncStreamReader(Of ExampleRequest),
            context As ServerCallContext
        ) As Task(Of ExampleResponse)
            While Await requestStream.MoveNext()
                Dim message = requestStream.Current
                Dim client As New HttpClient()
                
                ' ruleid: AIK_vb_ssrf
                Await client.PutAsync(String.Format("https://{0}/yo", message), Nothing)

                ' ruleid: AIK_vb_ssrf
                Await client.PutAsync(New Uri(String.Format("//{0}/yo", message)), Nothing)

                ' ruleid: AIK_vb_ssrf
                Await client.PutAsync(New Uri(String.Format("{0}/yo", message)), Nothing)

            End While
            
            Return New ExampleResponse()
        End Function
    End Class

    Public Class Utils
        Inherits Controller

        Private ReadOnly _httpClient As HttpClient

        Public Sub New(context As YourDbContext)
            _httpClient = New HttpClient()
        End Sub

        Private Async Function Test1(inputVal As String) As Task(Of IActionResult)
            ' ruleid: AIK_vb_ssrf
            Await _httpClient.SendAsync(New HttpRequestMessage(HttpMethod.Head, String.Format("https://{0}/yo", inputVal)))
            ' ruleid: AIK_vb_ssrf
            Await _httpClient.SendAsync(New HttpRequestMessage(HttpMethod.Head, String.Format("https://google.com/yo", inputVal)))
            
            Dim users As Object = Nothing 
            Return View(users)
            ' Return View() 
        End Function

        Public Async Function SetupTheApp(context As HttpContext) As Task(Of Something)
            Dim builder = WebApplication.CreateBuilder(Nothing)
            Dim app = builder.Build()

            app.MapGet("/users/{userId}/books/{bookId}", Async Function(userId As String, bookId As Integer)
                Dim client As New HttpClient()
                ' ruleid: AIK_vb_ssrf
                Await client.GetAsync(String.Format("https://{0}/yo", userId))

                Dim userId123 As String = "dummyId" 
                ' ok: AIK_vb_ssrf
                Await client.GetAsync(String.Format("https://{0}/yo", userId123))
                ' ruleid: AIK_vb_ssrf
                Await client.GetAsync(String.Format("https://www.google.com/{0}/yo", userId))

                ' ruleid: AIK_vb_ssrf
                Await client.PutAsync(String.Format("https://{0}/yo", userId), Nothing)

                ' ruleid: AIK_vb_ssrf
                Await client.PutAsync(New Uri(String.Format("//{0}/yo", userId)), Nothing)

                ' ruleid: AIK_vb_ssrf
                Await client.PutAsync(New Uri(String.Format("{0}/yo", userId)), Nothing)
            End Function)

            Dim col As NameValueCollection = context.Request.Form.AsNameValueCollection()

            Dim client As New HttpClient()
            ' ruleid: AIK_vb_ssrf
            Await client.GetAsync(String.Format("https://{0}/yo", col))

            Return Nothing
        End Function

        Public Async Function FetchExternalData() As Task
            Dim client As New HttpClient()
            
            ' Extracting input directly from the static, global context
            Dim targetHost As String = HttpContext.Current.Request.QueryString("targetNode")
            
            ' ruleid: AIK_vb_ssrf
            Await client.GetAsync(String.Format("https://{0}/yo", targetHost))
        End Function

        Private Async Function Test1Duplicate(inputVal As String) As Task(Of IActionResult)
            ' ruleid: AIK_vb_ssrf
            Await _httpClient.SendAsync(New HttpRequestMessage(HttpMethod.Head, String.Format("https://{0}/yo", inputVal)))
            ' ruleid: AIK_vb_ssrf
            Await _httpClient.SendAsync(New HttpRequestMessage(HttpMethod.Head, String.Format("https://google.com/yo", inputVal)))
            
            Dim users As Object = Nothing
            Return View(users)
            ' Return View() 
        End Function

        Public Function SetupTheAppDuplicate() As Something
            Dim builder = WebApplication.CreateBuilder(Nothing)
            Dim app = builder.Build()

            app.MapGet("/users/{userId}/books/{bookId}", Async Function(userId As String, bookId As Integer)
                Dim client As New HttpClient()
                ' ruleid: AIK_vb_ssrf
                Await client.GetAsync(String.Format("https://{0}/yo", userId))

                Dim userId123 As String = "dummy"
                ' ok: AIK_vb_ssrf
                Await client.GetAsync(String.Format("https://{0}/yo", userId123))
                ' ruleid: AIK_vb_ssrf
                Await client.GetAsync(String.Format("https://www.google.com/{0}/yo", userId))
                ' ruleid: AIK_vb_ssrf
                Await client.GetAsync(String.Format("https://www.google.com{0}/yo", userId))

                ' ruleid: AIK_vb_ssrf
                Await client.PutAsync(String.Format("https://{0}/yo", userId), Nothing)

                ' ruleid: AIK_vb_ssrf
                Await client.PutAsync(New Uri(String.Format("//{0}/yo", userId)), Nothing)

                ' ruleid: AIK_vb_ssrf
                Await client.PutAsync(New Uri(String.Format("{0}/yo", userId)), Nothing)
            End Function)
            
            Return Nothing
        End Function
    End Class

    Public Class Utils2
        Inherits Controller

        Private ReadOnly _httpClient As HttpClient

        Public Sub New(context As YourDbContext)
            _httpClient = New HttpClient()
        End Sub

        Private Function foobar(input As String) As String
            Return input
        End Function

        Public Function SetupTheApp() As Something
            Dim builder = WebApplication.CreateBuilder(Nothing)
            Dim app = builder.Build()

            app.MapGet("/users/{userId}/books/{bookId}", Async Function(userId As String, bookId As Integer)
                Dim client As New HttpClient()
                ' ruleid: AIK_vb_ssrf
                Await client.GetAsync(userId)

                Dim userId123 As String = "dummy"
                ' ok: AIK_vb_ssrf
                Await client.GetAsync(userId123)

                ' ruleid: AIK_vb_ssrf
                Await client.PutAsync(userId, Nothing)

                ' ruleid: AIK_vb_ssrf
                Await client.PutAsync(New Uri(userId), Nothing)

                ' ruleid: AIK_vb_ssrf
                Await client.GetStringAsync(foobar(userId))
            End Function)
            
            Return Nothing
        End Function

        Private Async Function Test1(inputVal As String) As Task(Of IActionResult)
            ' ruleid: AIK_vb_ssrf
            Await _httpClient.SendAsync(New HttpRequestMessage(HttpMethod.Head, String.Format("https://{0}/yo", inputVal)))
            ' ruleid: AIK_vb_ssrf
            Await _httpClient.SendAsync(New HttpRequestMessage(HttpMethod.Head, String.Format("https://google.com/yo", inputVal)))
            
            Dim users As Object = Nothing
            Return View(users)
            ' Return View()
        End Function

        Public Function SetupTheApp2() As Something
            Dim builder = WebApplication.CreateBuilder(Nothing)
            Dim app = builder.Build()

            app.MapGet("/users/{userId}/books/{bookId}", Async Function(userId As String, bookId As Integer)
                Dim client As New HttpClient()
                ' ruleid: AIK_vb_ssrf
                Await client.GetAsync(String.Format("https://{0}/yo", userId))

                Dim userId123 As String = "dummy"
                ' ok: AIK_vb_ssrf
                Await client.GetAsync(String.Format("https://{0}/yo", userId123))
                ' ruleid: AIK_vb_ssrf
                Await client.GetAsync(String.Format("https://www.google.com/{0}/yo", userId))

                ' ruleid: AIK_vb_ssrf
                Await client.PutAsync(String.Format("https://{0}/yo", userId), Nothing)

                ' ruleid: AIK_vb_ssrf
                Await client.PutAsync(New Uri(String.Format("//{0}/yo", userId)), Nothing)

                ' ruleid: AIK_vb_ssrf
                Await client.PutAsync(New Uri(String.Format("{0}/yo", userId)), Nothing)
            End Function)
            Return Nothing
        End Function
    End Class

    Public Class HomeCtrl
        Inherits Controller

        Private ReadOnly _httpClient As HttpClient

        Public Sub New(context As YourDbContext)
            _httpClient = New HttpClient()
        End Sub

        Public Async Function Test0(inputVal As String) As Task(Of IActionResult)
            ' ruleid: AIK_vb_ssrf
            Await _httpClient.SendAsync(New HttpRequestMessage(HttpMethod.Head, inputVal))
            Dim users As Object = Nothing
            Return View(users)
        End Function

        Public Async Function Test1(inputVal As String) As Task(Of IActionResult)
            Dim client As New HttpClient()
            ' ruleid: AIK_vb_ssrf
            Await client.GetAsync(inputVal)

            Dim inputVal123 As String = "dummy"
            ' ok: AIK_vb_ssrf
            Await client.GetAsync(inputVal123)
            
            Dim users As Object = Nothing
            Return View(users)
        End Function

        Public Async Function Test0Duplicate(inputVal As String) As Task(Of IActionResult)
            ' ruleid: AIK_vb_ssrf
            Await _httpClient.SendAsync(New HttpRequestMessage(HttpMethod.Head, String.Format("https://{0}/yo", inputVal)))
            ' ruleid: AIK_vb_ssrf
            Await _httpClient.SendAsync(New HttpRequestMessage(HttpMethod.Head, String.Format("https://google.com/yo", inputVal)))
            
            Dim users As Object = Nothing
            Return View(users)
        End Function

        Public Async Function Test1Duplicate(inputVal As String) As Task(Of IActionResult)
            Dim client As New HttpClient()
            ' ruleid: AIK_vb_ssrf
            Await client.GetAsync(String.Format("https://{0}/yo", inputVal))

            Dim inputVal123 As String = "dummy"
            ' ok: AIK_vb_ssrf
            Await client.GetAsync(String.Format("https://{0}/yo", inputVal123))
            ' ruleid: AIK_vb_ssrf
            Await client.GetAsync(String.Format("https://www.google.com/{0}/yo", inputVal))
            
            Dim users As Object = Nothing
            Return View(users)
        End Function
    End Class

    <ApiController>
    Public Class ApiControllerClass
        Inherits ControllerBase

        Private Function foobar(input As String) As String
            Return input
        End Function

        Public Async Function Test2(<FromBody> body As CmdBody) As Task(Of IActionResult)
            Dim client As New HttpClient()
            ' ruleid: AIK_vb_ssrf
            Await client.PutAsync(body.url, Nothing)

            ' ruleid: AIK_vb_ssrf
            Await client.PutAsync(New Uri(body.url), Nothing)

            ' ruleid: AIK_vb_ssrf
            Await client.GetStringAsync(foobar(body.url))

            Return Ok(True)
        End Function

        Public Async Function Test2Duplicate(<FromBody> body As CmdBody) As Task(Of IActionResult)
            Dim client As New HttpClient()
            ' ruleid: AIK_vb_ssrf
            Await client.PutAsync(String.Format("https://{0}/yo", body.url), Nothing)

            ' ruleid: AIK_vb_ssrf
            Await client.PutAsync(New Uri(String.Format("//{0}/yo", body.url)), Nothing)

            ' ruleid: AIK_vb_ssrf
            Await client.PutAsync(New Uri(String.Format("{0}/yo", body.url)), Nothing)

            ' ruleid: AIK_vb_ssrf
            Await client.PutAsync(New Uri(String.Format("{0}", body.url)), Nothing)

            ' ruleid: AIK_vb_ssrf
            Await client.GetStringAsync(foobar(String.Format("path/{0}/yo", body.url)))

            ' ruleid: AIK_vb_ssrf
            Await client.GetStringAsync(foobar(String.Format("path/{0}", body.url)))
            ' ruleid: AIK_vb_ssrf
            Await client.GetStringAsync(foobar(String.Format("https://google.be/search?{0}", body.url)))
            ' ruleid: AIK_vb_ssrf
            Await client.GetStringAsync(String.Format("https://google.be/search?blbla={0}", body.url))
            ' ruleid: AIK_vb_ssrf
            Await client.GetStringAsync(String.Format("https://google.be/search?blbla=hlhl&{0}=sqd", body.url))

            Return Ok(True)
        End Function
    End Class
End Namespace

<ApiController>
<Route("api/ssrf")>
Public Class Api07SsrfController
    Inherits ControllerBase

    Private ReadOnly _context As AppDbContext
    Private ReadOnly _logger As ILogger(Of Api07SsrfController)
    Private ReadOnly _httpClient As HttpClient
    Private ReadOnly _env As IWebHostEnvironment

    Public Sub New(
        context As AppDbContext,
        logger As ILogger(Of Api07SsrfController),
        httpClientFactory As IHttpClientFactory,
        env As IWebHostEnvironment)
        
        _context = context
        _logger = logger
        _httpClient = httpClientFactory.CreateClient()
        _env = env
    End Sub

#Region "Import d'images depuis URL"
    <HttpPost("image/import")>
    Public Async Function ImportImageFromUrl(<FromBody> request As ImageImportRequest) As Task(Of IActionResult)
        Try
            ' ruleid: AIK_vb_ssrf
            Dim response = Await _httpClient.GetAsync(request.ImageUrl)
            Dim imageBytes = Await response.Content.ReadAsByteArrayAsync()

            Dim fileName = $"imported_{Guid.NewGuid()}.jpg"
            Dim filePath = Path.Combine(_env.WebRootPath, "uploads", fileName)

            Await System.IO.File.WriteAllBytesAsync(filePath, imageBytes)

            Return Ok(New With {
                .message = "Image imported successfully"
            })
        Catch ex As Exception
            ' VULNÉRABLE: Message d'erreur détaillé révélant la structure interne
            Return BadRequest(New With {
                .error = "Failed to import image",
                .details = ex.Message
            })
        End Try
    End Function
#End Region
End Class

Namespace VulnerableApp
    <ApiController>
    <Route("api/[controller]")>
    Public Class VulnerableDemoController
        Inherits ControllerBase

        <HttpGet("fetch")>
        Public Function FetchUrl(url As String) As IActionResult
            Using client As New WebClient()
                ' ruleid: AIK_vb_ssrf
                Dim data = client.DownloadString(url)
                Return Ok(data)
            End Using
        End Function
    End Class
End Namespace

Public Class SsrfTests

    Private readonly _httpClient As HttpClient

    Public Sub New()
        _httpClient = New HttpClient()
    End Sub

    Public Sub Source_QueryString_To_HttpClient(request As HttpRequest)
        Dim targetUrl As String = request.Query("url")
        ' ruleid: AIK_vb_ssrf
        _httpClient.GetAsync(targetUrl) ' SINK
    End Sub

    Public Sub Source_Headers_To_WebClient(request As HttpRequest)
        Dim targetUrl As String = request.Headers("X-Forwarded-Url")
        Dim client As New WebClient()
        ' ruleid: AIK_vb_ssrf
        client.DownloadString(targetUrl) ' SINK
    End Sub

    Public Sub Sink_WebRequest(request As HttpRequest)
        Dim url As String = request.Query("url")
        
        ' ruleid: AIK_vb_ssrf
        Dim req As WebRequest = WebRequest.Create(url) 
        req.GetResponse()
        ' ruleid: AIK_vb_ssrf
        Dim httpReq As HttpWebRequest = CType(WebRequest.Create(url), HttpWebRequest)
    End Sub

    Public Sub Sink_TcpClient(request As HttpRequest)
        Dim targetIp As String = request.Query("ip")
        ' ruleid: AIK_vb_ssrf
        Dim client As New System.Net.Sockets.TcpClient(targetIp, 80)
    End Sub

    Public Sub Sanitizer_TypeCast(request As HttpRequest)
        Dim idString As String = request.Query("id")
        
        Dim id As Integer = CInt(idString)
        ' ok: AIK_vb_ssrf
        _httpClient.GetAsync("https://api.internal/data/" & id.ToString())
    End Sub

    Public Sub Sanitizer_SafeTypeParse(request As HttpRequest)
        Dim input As String = request.Query("guid")
        
        Dim safeGuid As Guid
        If Guid.TryParse(input, safeGuid) Then
            ' ok: AIK_vb_ssrf
            _httpClient.GetAsync("https://api.internal/users/" & safeGuid.ToString())
        End If
    End Sub

    Public Sub Sanitizer_PathGetFileName(request As HttpRequest)
        Dim dirtyPath As String = request.Query("file")
        
        Dim safeFilename As String = Path.GetFileName(dirtyPath)
        ' ok: AIK_vb_ssrf
        _httpClient.GetAsync("https://api.internal/downloads/" & safeFilename)
    End Sub

    Public Sub Sanitizer_Hashing(request As HttpRequest)
        Dim dirtyInput As String = request.Query("token")

        Using sha256Hash As SHA256 = SHA256.Create()
            Dim bytes As Byte() = sha256Hash.ComputeHash(Encoding.UTF8.GetBytes(dirtyInput))
            Dim hashBuilder As New StringBuilder()
            For Each b As Byte In bytes
                hashBuilder.Append(b.ToString("x2"))
            Next
            ' ok: AIK_vb_ssrf
            _httpClient.GetAsync("https://api.internal/verify/" & hashBuilder.ToString())
        End Using
    End Sub

    Public Sub Test_Direct_String_To_Sink(request As HttpRequest)
        Dim directUrl As String = request.Query("url")
        ' ruleid: AIK_vb_ssrf
        _httpClient.GetAsync(directUrl)
    End Sub

End Class


Public Class SsrfSanitizerTests
    Dim client As New WebClient()

    Public Sub TestCastingSanitizers(untrustedInput As Object)

        Dim safeInt = DirectCast(untrustedInput, Integer)
        ' ok: AIK_vb_ssrf
        client.DownloadString("https://internal.api/data/" & safeInt.ToString())

        Dim safeNullableGuid = TryCast(untrustedInput, Guid?)
        ' ok: AIK_vb_ssrf
        client.DownloadString("https://internal.api/data/" & safeNullableGuid.ToString())

        Dim safeList = CType(untrustedInput, List(Of DateTime))
        ' ok: AIK_vb_ssrf
        client.DownloadString("https://internal.api/data/" & safeList(0).ToString("yyyyMMdd"))

        Dim safeNullableDecimal = DirectCast(untrustedInput, Decimal?)
        ' ok: AIK_vb_ssrf
        client.DownloadString("https://internal.api/data/" & safeNullableDecimal.ToString())

        Dim unsafeString = DirectCast(untrustedInput, String)
        ' ruleid: AIK_vb_ssrf
        client.DownloadString("https://internal.api/data/" & unsafeString)

        Dim unsafeObject = CType(untrustedInput, Object)
        ' ruleid: AIK_vb_ssrf
        client.DownloadString("https://internal.api/data/" & unsafeObject.ToString())

        Dim unsafeListString = TryCast(untrustedInput, List(Of String))
        ' ruleid: AIK_vb_ssrf
        client.DownloadString("https://internal.api/data/" & unsafeListString(0))
        
    End Sub


    Public Sub TestListDeclarationSanitizers(untrustedInput As Object)

        Dim safeIds As List(Of Long) = CType(untrustedInput, List(Of Long))
        ' ok: AIK_vb_ssrf
        client.DownloadString("https://internal.api/users?id=" & safeIds(0).ToString())

        Dim safeBools As List(Of Boolean?) = GetUntrustedList(untrustedInput)
        ' ok: AIK_vb_ssrf
        client.DownloadString("https://internal.api/status?flag=" & safeBools(0).ToString())

        Dim unsafeUrls As List(Of String) = GetUntrustedList(untrustedInput)
        ' ruleid: AIK_vb_ssrf
        client.DownloadString("https://internal.api/proxy?target=" & unsafeUrls(0))

    End Sub

    Private Function GetUntrustedList(data as Object) As Object
        Return Nothing
    End Function

    Private Function TestEllipsis(ByVal url As String, ByVal port As Int32) As Boolean
        Try
            sb.Length = 0
            ' ruleid: AIK_vb_ssrf
            client = New TcpClient(url, port) With {.ReceiveTimeout = 1000}
            End Try
    End Function

End Class