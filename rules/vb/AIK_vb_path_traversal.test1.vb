Imports System.IO
Imports System.Reflection
Imports Microsoft.AspNetCore.Mvc
Imports Microsoft.EntityFrameworkCore.Migrations
Imports System.Diagnostics.CodeAnalysis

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
            If Not File.Exists(filePath) Then
                Return NotFound("File not found.")
            End If

            ' ruleid: AIK_vb_path_traversal
            Dim stream As New FileStream(filePath, FileMode.Open, FileAccess.Read, FileShare.Read)
            Return "hello"
        End Function


        <HttpPost("parse")>
        Public Function ParseXml3(xmlContent As String) As IActionResult
            ' ok: AIK_vb_path_traversal
            Dim reader As XmlReader = XmlReader.Create(New StringReader(xmlContent))
            ' ok: AIK_vb_path_traversal
            Directory.Delete(New TextReader(xmlContent))
            ' ok: AIK_vb_path_traversal
            Directory.Delete(New Stream(xmlContent))
            ' ok: AIK_vb_path_traversal
            Directory.Delete(Path.GetFileName(xmlContent))

            Return Ok()
        End Function

        <HttpPost("parse")>
        Public Function ParseXml3(xmlContent As String) As IActionResult
            ' ruleid: AIK_vb_path_traversal
            Directory.Delete(xmlContent)
            ' ruleid: AIK_vb_path_traversal
            Directory.GetFiles(xmlContent)

            Dim file As New FileInfo()
            ' ruleid: AIK_vb_path_traversal
            file.CopyTo(xmlContent)
            ' ruleid: AIK_vb_path_traversal
            file.MoveTo(xmlContent)
            ' ruleid: AIK_vb_path_traversal
            file.Replace(xmlContent)

            ' ruleid: AIK_vb_path_traversal
            File.AppendAllLines(xmlContent)
            ' ruleid: AIK_vb_path_traversal
            File.AppendAllLinesAsync(xmlContent)
            ' ruleid: AIK_vb_path_traversal
            File.AppendAllText(xmlContent)
            ' ruleid: AIK_vb_path_traversal
            File.AppendAllTextAsync(xmlContent)
            ' ruleid: AIK_vb_path_traversal
            File.Create(xmlContent)
            ' ruleid: AIK_vb_path_traversal
            File.Open(xmlContent)
            ' ruleid: AIK_vb_path_traversal
            File.ReadAllLines(xmlContent)
            ' ruleid: AIK_vb_path_traversal
            File.ReadAllLinesAsync(xmlContent)
            ' ruleid: AIK_vb_path_traversal
            File.ReadAllText(xmlContent)
            ' ruleid: AIK_vb_path_traversal
            File.ReadAllTextAsync(xmlContent)
            ' ruleid: AIK_vb_path_traversal
            File.ReadLines(xmlContent)
            ' ruleid: AIK_vb_path_traversal
            File.WriteAllBytes(xmlContent)
            ' ruleid: AIK_vb_path_traversal
            File.WriteAllBytesAsync(xmlContent)
            ' ruleid: AIK_vb_path_traversal
            File.WriteAllLines(xmlContent)
            ' ruleid: AIK_vb_path_traversal
            File.WriteAllLinesAsync(xmlContent)
            ' ruleid: AIK_vb_path_traversal
            File.WriteAllText(xmlContent)
            ' ruleid: AIK_vb_path_traversal
            File.WriteAllTextAsync(xmlContent)
            ' ruleid: AIK_vb_path_traversal
            File.SetAccessControl(xmlContent)
            ' ruleid: AIK_vb_path_traversal
            System.Reflection.Assembly.LoadFrom(xmlContent)

            ' ruleid: AIK_vb_path_traversal
            File.AppendText(xmlContent)
            ' ruleid: AIK_vb_path_traversal
            File.Copy(xmlContent)
            ' ruleid: AIK_vb_path_traversal
            File.CreateText(xmlContent)
            ' ruleid: AIK_vb_path_traversal
            File.Delete(xmlContent)
            ' ruleid: AIK_vb_path_traversal
            File.Move(xmlContent)
            ' ruleid: AIK_vb_path_traversal
            File.OpenRead(xmlContent)
            ' ruleid: AIK_vb_path_traversal
            File.OpenText(xmlContent)
            ' ruleid: AIK_vb_path_traversal
            File.OpenWrite(xmlContent)
            ' ruleid: AIK_vb_path_traversal
            File.ReadAllBytes(xmlContent)
            ' ruleid: AIK_vb_path_traversal
            File.ReadAllBytesAsync(xmlContent)
            ' ruleid: AIK_vb_path_traversal
            File.Replace(xmlContent)
            ' ruleid: AIK_vb_path_traversal
            Dim sr As New StreamReader(xmlContent)
            ' ruleid: AIK_vb_path_traversal
            Dim sw As New StreamWriter(xmlContent)
            ' ruleid: AIK_vb_path_traversal
            Dim fs As New FileStream(xmlContent, FileMode.Open)

            ' ruleid: AIK_vb_path_traversal
            Directory.Move(xmlContent)
            ' ruleid: AIK_vb_path_traversal
            Dim fi As New FileInfo(xmlContent)
            fi.Open()
            ' ok: AIK_vb_path_traversal
            Dim length As Long = New FileInfo(xmlContent).Length

            Return Ok()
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
            ' ok: AIK_vb_path_traversal
            Dim reader2 As XmlReader = XmlReader.Create(xmlContent)

            Return Ok()
        End Function


        <HttpGet>
        <Route("testFileController")>
        <HasPermission(Permissions.PROFILE_SPEEDTEST)>
        Public Async Function DownloadFile(filePath As String) As Task(Of FileStreamResult)
            ' Check if the file exists
            If Not File.Exists(filePath) Then
                Return NotFound("File not found.")
            End If

            ' ruleid: AIK_vb_path_traversal
            Dim stream As New FileStream(filePath, FileMode.Open, FileAccess.Read, FileShare.Read)
            Return File(stream, "application/octet-stream", Path.GetFileName(filePath))
        End Function

        Public Async Function DownloadFile2(filePath As String, fileContent As String) As Task(Of FileStreamResult)
            ' Check if the file exists
            If Not File.Exists(filePath) Then
                Return NotFound("File not found.")
            End If

            ' ok: AIK_vb_path_traversal
            Dim stream = File.WriteAllText("C:\static\partial_read.json", fileContent)
            Return File(stream, "application/octet-stream", Path.GetFileName(filePath))
        End Function


        Public Async Function DownloadFile2333(filePath As String, fileContent As String) As Task(Of FileStreamResult)
            ' Check if the file exists
            If Not File.Exists(filePath) Then
                Return NotFound("File not found.")
            End If

            ' ruleid: AIK_vb_path_traversal
            Dim stream = File.WriteAllText(filePath, fileContent)
            Return File(stream, "application/octet-stream", Path.GetFileName(filePath))
        End Function


        Public Async Function DownloadFile2(filePath As String) As Task(Of FileStreamResult)
            ' Check if the file exists
            If Not File.Exists(filePath) Then
                Return NotFound("File not found.")
            End If

            ' ok: AIK_vb_path_traversal
            Dim stream As New FileStream("/etc/passwd", FileMode.Open, FileAccess.Read, FileShare.Read)
            Return File(stream, "application/octet-stream", Path.GetFileName(filePath))
        End Function


        Public Async Function DownloadFile3(filePath As String) As Task(Of FileStreamResult)
            ' Check if the file exists
            If Not File.Exists(filePath) Then
                Return NotFound("File not found.")
            End If

            ' ruleid: AIK_vb_path_traversal
            Dim stream As New FileStream("/etc/" & filePath, FileMode.Open, FileAccess.Read, FileShare.Read)
            Return File(stream, "application/octet-stream", Path.GetFileName(filePath))
        End Function

        Public Async Function DownloadFile4(filePath As String) As Task(Of FileStreamResult)
            ' Check if the file exists
            If Not File.Exists(filePath) Then
                Return NotFound("File not found.")
            End If

            ' ok: AIK_vb_path_traversal
            Dim reader As XmlReader = reader.Create(New StringReader(filePath), settings, context)
            Return File(stream, "application/octet-stream", Path.GetFileName(filePath))
        End Function


        Public Shared Function GetNameTest(file As String) As String
            ' ruleid: AIK_vb_path_traversal
            Dim stream = File.WriteAllText(file, fileContent)
            ' ok: AIK_vb_path_traversal
            Dim stream2 = File.WriteAllText(Path.GetFileName(file), fileContent)
            Return "Added new sanitizer"
        End Function


        Public Shared Function GetNameTest2(file As String) As String
            Dim resolvedFile As String = Path.GetFileName(file)
            ' ok: AIK_vb_path_traversal
            Dim stream = File.WriteAllText(resolvedFile, fileContent)
            ' ruleid: AIK_vb_path_traversal
            Dim stream2 = File.WriteAllText(file, fileContent)
            Return "Added new sanitizer"
        End Function

    End Class

End Namespace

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

        Public Function Read(ByVal stream As Stream, encoding As Text.Encoding) As Boolean
            ' ok: AIK_vb_path_traversal
            Dim reader As New StreamReader(stream)
        End Function

        Public Function GetReportHTMLTemplate(template As String) As String

            Dim stream As Stream = Assembly.GetExecutingAssembly.GetManifestResourceStream("IBA.iQ.Core." & template & ".html")
            ' ok: AIK_vb_path_traversal
            Dim reader As New StreamReader(stream)
        End Function

        Public Function ReadStream(ByVal url As String, unsafeString As String) As Task(Of String)
            Dim request As WebRequest = WebRequest.Create(url)
            Dim dataStream As Stream = Nothing
            Dim response As WebResponse = Nothing

            response = request.GetResponse()
            dataStream = response.GetResponseStream()
            ' ok: AIK_vb_path_traversal
            Dim reader As StreamReader = New StreamReader(dataStream)
            ' ruleid: AIK_vb_path_traversal
            Dim reader2 As New StreamReader(unsafeString)
        End Function

        Public Function ReadInlineResponseStream(ByVal url As String) As String
            Dim request As WebRequest = WebRequest.Create(url)

            ' ok: AIK_vb_path_traversal
            Dim reader As New StreamReader(request.GetResponse().GetResponseStream())
            ' ok: AIK_vb_path_traversal
            Dim reader2 As New System.IO.StreamReader(request.GetResponse().GetResponseStream())
        End Function

    End Class

End Namespace
