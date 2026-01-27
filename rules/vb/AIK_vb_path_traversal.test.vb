Imports Microsoft.AspNetCore.Mvc
Imports System
Imports System.IO
Imports System.Threading.Tasks
Imports System.Xml

Namespace YourNamespace.Controllers
    <ApiController>
    <Route("[controller]")>
    Public Class YourController
        Inherits Controller

        Private ReadOnly _blobService As IBlobService

        ' Inject your blob service through constructor
        Public Sub New(blobService As IBlobService)
            _blobService = blobService
        End Sub

        <HttpGet>
        <Route("testFileController")>
        <HasPermission(Permissions.PROFILE_SPEEDTEST)>
        Public Function DownloadFile(filePath As String) As String
            ' Check if the file exists
            If Not System.IO.File.Exists(filePath) Then
                Return NotFound("File not found.")
            End If

            ' ruleid: AIK_vb_path_traversal
            Dim stream As New FileStream(filePath, FileMode.Open, FileAccess.Read, FileShare.Read)
            Return "hello"
        End Function

        <HttpPost("parse")>
        Public Function ParseXml3(xmlContent As String) As IActionResult
            ' ok: AIK_vb_path_traversal
            Dim reader As XmlReader = XmlReader.Create(New System.IO.StringReader(xmlContent))
            ' ok: AIK_vb_path_traversal
            Directory.Delete(New System.IO.TextReader(xmlContent))
            ' ok: AIK_vb_path_traversal
            Directory.Delete(New System.IO.Stream(xmlContent))
            ' ok: AIK_vb_path_traversal
            Directory.Delete(System.IO.Path.GetFileName(xmlContent))

            Dim prov As New Microsoft.Extensions.FileProviders.PhysicalFileProvider()
            Dim res = prov.GetFileInfo(xmlContent)
            ' ok: AIK_vb_path_traversal
            Directory.Delete(res)

            Dim ut As New System.Web.HttpServerUtility()
            Dim res1 = ut.MapPath(xmlContent)
            ' ok: AIK_vb_path_traversal
            Directory.Delete(res1)

            Dim ut1 As New System.Web.HttpServerUtilityBase()
            Dim res2 = ut1.MapPath(xmlContent)
            ' ok: AIK_vb_path_traversal
            Directory.Delete(res2)

            Dim ut2 As New System.Web.HttpRequest("", "", "")
            Dim res3 = ut2.MapPath(xmlContent)
            ' ok: AIK_vb_path_traversal
            Directory.Delete(res3)

            Return Ok()
        End Function
        
        <HttpPost("parse")>
        Public Function ParseXml3(xmlContent As String) As IActionResult
                ' ruleid: AIK_vb_path_traversal
                System.IO.Directory.Delete(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                System.IO.Directory.GetFiles(xmlContent)
                Dim file = new System.IO.FileInfo()
                ' ruleid: AIK_vb_path_traversal
                file.CopyTo(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                file.MoveTo(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                file.Replace(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                System.IO.File.AppendAllLines(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                System.IO.File.AppendAllLinesAsync(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                System.IO.File.AppendAllText(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                System.IO.File.AppendAllTextAsync(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                System.IO.File.Create(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                System.IO.File.Open(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                System.IO.File.ReadAllLines(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                System.IO.File.ReadAllLinesAsync(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                System.IO.File.ReadAllText(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                System.IO.File.ReadAllTextAsync(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                System.IO.File.ReadLines(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                System.IO.File.WriteAllBytes(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                System.IO.File.WriteAllBytesAsync(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                System.IO.File.WriteAllLines(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                System.IO.File.WriteAllLinesAsync(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                System.IO.File.WriteAllText(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                System.IO.File.WriteAllTextAsync(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                System.IO.File.SetAccessControl(xmlContent)

                ' ruleid: AIK_vb_path_traversal
                System.Reflection.Assembly.LoadFrom(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                System.Reflection.Assembly.LoadFile(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                System.Reflection.Assembly.ReflectionOnlyLoadFrom(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                System.Reflection.Assembly.UnsafeLoadFrom(xmlContent)


                ' ruleid: AIK_vb_path_traversal
                System.IO.File.AppendText(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                System.IO.File.Copy(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                System.IO.File.CreateText(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                System.IO.File.Delete(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                System.IO.File.Move(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                System.IO.File.OpenRead(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                System.IO.File.OpenText(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                System.IO.File.OpenWrite(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                System.IO.File.ReadAllBytes(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                System.IO.File.ReadAllBytesAsync(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                System.IO.File.Replace(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                System.IO.StreamReader.ctor(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                System.IO.StreamWriter.ctor(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                System.IO.FileStream.ctor(xmlContent)

                Dim client = new System.Net.WebClient()
                ' ruleid: AIK_vb_path_traversal
                client.DownloadFile(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                client.DownloadFileAsync(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                client.DownloadFileTaskAsync(xmlContent)

                Dim ext = new System.IO.Compression.ZipFileExtensions()
                ' ruleid: AIK_vb_path_traversal
                ext.CreateEntryFromFile(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                ext.ExtractToFile(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                ext.ExtractToDirectory(xmlContent)

                ' ruleid: AIK_vb_path_traversal
                System.IO.Directory.Move(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                new System.IO.FileInfo(xmlContent)

                ' ruleid: AIK_vb_path_traversal
                System.AppDomain.AppendPrivatePath(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                new System.Web.Mvc.FilePathResult(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                new Microsoft.AspNetCore.Mvc.PhysicalFileResult(xmlContent)

                Dim [mod] = new Microsoft.AspNetCore.Mvc.RazorPages.PageModel()
                ' ruleid: AIK_vb_path_traversal
                [mod].PhysicalFile(xmlContent)
                Dim f = new System.Web.UI.WebControls.FileUpload()
                ' ruleid: AIK_vb_path_traversal
                f.SaveAs(xmlContent)
                Dim res = new System.Web.HttpResponse()
                ' ruleid: AIK_vb_path_traversal
                res.TransmitFile(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                res.WriteFile(xmlContent)
                Dim resb = new System.Web.HttpResponseBase()
                ' ruleid: AIK_vb_path_traversal
                resb.TransmitFile(xmlContent)
                ' ruleid: AIK_vb_path_traversal
                resb.WriteFile(xmlContent)
        End Function
        
        <HttpPost("parse")>
Public Function ParseXml3(xmlContent As String) As IActionResult
    ' From the original C# test:
    '
    ' """
    ' Typed metavariables to catch these cases don't work in our version of semgrep at the moment.
    ' e.g., the following pattern should've caught such cases in taint mode:
    '
    ' - pattern: XmlReader.Create(System.IO.StringReader $PARAM, ...)
    ' - pattern: $PARAM
    '
    ' Even with the following constructor as a sanitizer + symbolic propagation turned on,
    ' it doesn't recognize what is passed to XmlReader.Create(...)
    ' """
    '
    ' Update: It seems to be working fine with the current version of Opengrep

    Dim reader1 As New StringReader(xmlContent)
    ' ruleid: AIK_vb_path_traversal
    Dim reader2 As XmlReader = XmlReader.Create(xmlContent)

    Return Ok()
End Function

<HttpPost("parse")>
Public Function ParseXml2(xmlContent As String) As IActionResult
    ' ruleid: AIK_vb_path_traversal
    Dim reader As XmlReader = XmlReader.Create(xmlContent)

    Return Ok()
End Function


<HttpGet>
<Route("testFileController")>
<TestCase("hello.xml", TestName:="Hello")>
<HasPermission(Permissions.PROFILE_SPEEDTEST)>
Public Function DownloadFile2(filePath As String) As String
    ' Check if the file exists
    If Not System.IO.File.Exists(filePath) Then
        Return NotFound("File not found.")
    End If

    ' ok: AIK_vb_path_traversal
    Dim stream As New FileStream(filePath, FileMode.Open, FileAccess.Read, FileShare.Read)
    Return "hello"
End Function

<HttpGet>
<Route("testFileController")>
<HasPermission(Permissions.PROFILE_SPEEDTEST)>
Public Async Function DownloadFile(filePath As String) As Task(Of FileStreamResult)
    ' Check if the file exists
    If Not System.IO.File.Exists(filePath) Then
        Return NotFound("File not found.")
    End If

    ' ruleid: AIK_vb_path_traversal
    Dim stream As New FileStream(filePath, FileMode.Open, FileAccess.Read, FileShare.Read)
    Return File(stream, "application/octet-stream", Path.GetFileName(filePath))
End Function

Public Async Function DownloadFile(filePath As String) As Task(Of FileStreamResult)
    ' Check if the file exists
    If Not System.IO.File.Exists(filePath) Then
        Return NotFound("File not found.")
    End If

    ' ruleid: AIK_vb_path_traversal
    Dim stream As New FileStream(filePath, FileMode.Open, FileAccess.Read, FileShare.Read)
    Return File(stream, "application/octet-stream", Path.GetFileName(filePath))
End Function

Public Async Function DownloadFile2(filePath As String, fileContent As String) As Task(Of FileStreamResult)
    ' Check if the file exists
    If Not System.IO.File.Exists(filePath) Then
        Return NotFound("File not found.")
    End If

    ' ok: AIK_vb_path_traversal
    Dim stream = System.IO.File.WriteAllText("C:\static\partial_read.json", fileContent)

    Return File(stream, "application/octet-stream", Path.GetFileName(filePath))
End Function

Public Async Function DownloadFile2333(filePath As String, fileContent As String) As Task(Of FileStreamResult)
    ' Check if the file exists
    If Not System.IO.File.Exists(filePath) Then
        Return NotFound("File not found.")
    End If

    ' ruleid: AIK_vb_path_traversal
    Dim stream = System.IO.File.WriteAllText(filePath, fileContent)

    Return File(stream, "application/octet-stream", Path.GetFileName(filePath))
End Function

Public Async Function DownloadFile2(filePath As String) As Task(Of FileStreamResult)
    ' Check if the file exists
    If Not System.IO.File.Exists(filePath) Then
        Return NotFound("File not found.")
    End If

    ' ok: AIK_vb_path_traversal
    Dim stream As New FileStream("/etc/passwd", FileMode.Open, FileAccess.Read, FileShare.Read)
    Return File(stream, "application/octet-stream", Path.GetFileName(filePath))
End Function

Public Async Function DownloadFile3(filePath As String) As Task(Of FileStreamResult)
    ' Check if the file exists
    If Not System.IO.File.Exists(filePath) Then
        Return NotFound("File not found.")
    End If

    ' ruleid: AIK_vb_path_traversal
    Dim stream As New FileStream("/etc/" & filePath, FileMode.Open, FileAccess.Read, FileShare.Read)
    Return File(stream, "application/octet-stream", Path.GetFileName(filePath))
End Function

Public Async Function DownloadFile4(filePath As String) As Task(Of FileStreamResult)
    ' Check if the file exists
    If Not System.IO.File.Exists(filePath) Then
        Return NotFound("File not found.")
    End If

    ' ok: AIK_vb_path_traversal
    Dim reader As XmlReader = reader.Create(New StringReader(filePath), settings, context)

    Return File(stream, "application/octet-stream", Path.GetFileName(filePath))
End Function

Public Async Function DownloadFile5(filePath As String) As Task(Of FileStreamResult)
    ' Check if the file exists
    If Not System.IO.File.Exists(filePath) Then
        Return NotFound("File not found.")
    End If

    ' ruleid: AIK_vb_path_traversal
    Dim reader As XmlReader = XmlReader.Create(filePath, settings, context)

    Return File(stream, "application/octet-stream", Path.GetFileName(filePath))
End Function

Public Shared Function GetNameTest(file As String) As String
    ' ruleid: AIK_vb_path_traversal
    Dim stream = System.IO.File.WriteAllText(file, fileContent)
    ' ok: AIK_vb_path_traversal
    Dim stream2 = System.IO.File.WriteAllText(Path.GetFileName(file), fileContent)
    Return "Added new sanitizer"
End Function

Public Shared Function GetNameTest2(file As String) As String
    Dim resolvedFile As String = Path.GetFileName(file)
    ' ok: AIK_vb_path_traversal
    Dim stream = System.IO.File.WriteAllText(resolvedFile, fileContent)
    ' ruleid: AIK_vb_path_traversal
    Dim stream2 = System.IO.File.WriteAllText(file, fileContent)
    Return "Added new sanitizer"
End Function

Public Function ReadFile(Path As String) As String
    If Path Is Nothing OrElse Path.Contains("../") OrElse Path.Contains("..\") Then
        Throw New ArgumentException("Invalid file path")
    End If

    ' ok: AIK_vb_path_traversal
    Return System.IO.File.ReadAllText(Path)

    If Path IsNot Nothing AndAlso Not Path.Contains("../") AndAlso Not Path.Contains("..\") Then
        ' ok: AIK_vb_path_traversal
        Return System.IO.File.ReadAllText(Path)
    End If
End Function


        
    End Class
End Namespace

Imports System.IO
Imports System.Reflection
Imports Microsoft.EntityFrameworkCore.Migrations
Imports System.Diagnostics.CodeAnalysis

Namespace Services.Dataroom.EntityFramework.Migrations.Scripts
    <ExcludeFromCodeCoverage>
    Public NotInheritable Class CustomScript
        Private Sub New()
        End Sub

        Public Shared Sub Run(fileName As String, migrationBuilder As MigrationBuilder)
            Dim rootPath As String = Path.GetDirectoryName(Assembly.GetExecutingAssembly().Location)
            Dim scriptPath As String = Path.Combine(rootPath, "Migrations", "Scripts", fileName)

            ' ruleid: AIK_vb_path_traversal
            migrationBuilder.Sql(File.ReadAllText(scriptPath))
        End Sub
    End Class
End Namespace