' License: LGPL-3.0 License (c) security-code-scan
Imports System.Xml
Imports System.IO
Imports System
Imports Microsoft.AspNetCore.Mvc
Imports Microsoft.AspNetCore.Http
Imports System.Windows.Forms

Namespace consoleAppDNF4.vb.Injection

Friend Class XXEInjection
    Implements IScenarioRunner

    Private Sub TestReaderSettings(path As String)
        ' ruleid: AIK_vb_xxe_injection
        Dim reader As XmlReader = XmlReader.Create(path, settings)
    End Sub

    Private Sub TestReaderSettingsWithParse(path As String)
        Try
            Dim settings As New XmlReaderSettings()
            settings.ProhibitDtd = False
            settings.DtdProcessing = DtdProcessing.Parse

            ' ruleid: AIK_vb_xxe_injection
            Dim reader As XmlReader = XmlReader.Create(path, settings)

            While reader.Read()
                If reader.NodeType = XmlNodeType.Element Then
                    Console.WriteLine("Inner XML: " & reader.ReadInnerXml())
                End If
            End While
        Catch ex As Exception
            Console.WriteLine(ex.Message.ToString())
        End Try
    End Sub

    ' our very own, non-anonymized, case from firewall-dotnet
    Private Shared Async Function ProcessMultipartFormDataAsync(body As Stream, boundary As String, result As IDictionary(Of String, String)) As Task
        Dim reader = New MultipartReader(boundary, body)
        Dim section As MultipartSection = Nothing
        Dim sectionIndex As Integer = 0

        While (InlineAssignHelper(section, Await reader.ReadNextSectionAsync())) IsNot Nothing
            Dim contentDisposition = section.GetContentDispositionHeader()
            If contentDisposition IsNot Nothing Then
                If section.ContentType = "application/json" Then
                    Using document As JsonDocument = Await JsonDocument.ParseAsync(section.Body)
                        FlattenJson(result, document.RootElement, $"body.section.{sectionIndex}")
                    End Using
                ElseIf section.ContentType = "application/xml" OrElse section.ContentType = "text/xml" Then
                    ' ok: AIK_vb_xxe_injection
                    Using xmlReader = XmlReader.Create(section.Body, New XmlReaderSettings With {.Async = True, .DtdProcessing = DtdProcessing.Ignore})
                        Dim xmlDoc As New XmlDocument()
                        ' ok: AIK_vb_xxe_injection
                        xmlDoc.Load(xmlReader)
                        FlattenXml(result, xmlDoc.DocumentElement, $"body.section.{sectionIndex}")
                    End Using
                ElseIf contentDisposition.IsFileDisposition() Then
                    Dim fileName = contentDisposition.FileName.Value
                    Dim fileSize = section.Body.Length \ 1024 \ 1024
                    Dim fileContent = If(fileSize < 1, Await section.ReadAsStringAsync(), $"File size: {fileSize} MB")
                    result($"body.section.{sectionIndex}.file.{fileName}") = fileContent
                ElseIf contentDisposition.IsFormDisposition() Then
                    Dim formField = contentDisposition.Name.Value
                    Using formReader As New StreamReader(section.Body)
                        result($"body.section.{sectionIndex}.{formField}") = Await section.ReadAsStringAsync()
                    End Using
                End If
            End If
            sectionIndex += 1
        End While
    End Function

    ' Reader with DTD prohibited (safe example)
    Private Sub TestReaderSettingsProhibit(path As String)
        Try
            Dim settings As New XmlReaderSettings()
            settings.DtdProcessing = DtdProcessing.Prohibit

            ' ok: AIK_vb_xxe_injection
            Dim reader As XmlReader = XmlReader.Create(path, settings)

            While reader.Read()
                If reader.NodeType = XmlNodeType.Element Then
                    Console.WriteLine("Inner XML: " & reader.ReadInnerXml())
                End If
            End While
        Catch ex As Exception
            Console.WriteLine(ex.Message.ToString())
        End Try
    End Sub

    Private Sub TestReaderSettingsSafe(path As String)
        Try
            Dim settings As New XmlReaderSettings()
            settings.ProhibitDtd = False

            ' ruleid: AIK_vb_xxe_injection
            Dim reader As XmlReader = XmlReader.Create(path, settings)

            While reader.Read()
                If reader.NodeType = XmlNodeType.Element Then
                    Console.WriteLine("Inner XML: " & reader.ReadInnerXml())
                End If
            End While
        Catch ex As Exception
            Console.WriteLine(ex.Message.ToString())
        End Try
    End Sub

    Private Sub ReadOutXML2(args As String())
        Dim xmlString As String = "<?xml version=""1.0"" encoding=""UTF-8""?><text>yaddayaddayahsdkashdjakhsdjkasdkjhsakjhdkjasd</text>"
        Dim fileContent As Byte() = Encoding.UTF8.GetBytes(xmlString)

        Dim document As New XmlDocument() With {
            .PreserveWhitespace = True
        }
        Dim settings As New XmlReaderSettings() With {
            .XmlResolver = Nothing,
            .DtdProcessing = DtdProcessing.Ignore
        }

        Using ms As New MemoryStream(fileContent)
            ' ok: AIK_vb_xxe_injection
            Using reader = XmlReader.Create(ms, settings)
                ' ok: AIK_vb_xxe_injection
                document.Load(reader)
            End Using
        End Using

        Console.WriteLine("Loaded XML:")
        Console.WriteLine(document.OuterXml)
    End Sub

    ' Helper to allow inline assignment in VB
    Private Shared Function InlineAssignHelper(Of T)(ByRef target As T, value As T) As T
        target = value
        Return value
    End Function

    Private Sub ReadOutXML(args As String())
        Dim xmlString As String = "<?xml version=""1.0"" encoding=""UTF-8""?><text>yaddayaddayahsdkashdjakhsdjkasdkjhsakjhdkjasd</text>"
        Dim fileContent As Byte() = Encoding.UTF8.GetBytes(xmlString)

        Dim document As New XmlDocument() With {
            .PreserveWhitespace = True
        }
        Dim settings As New XmlReaderSettings() With {
            .DtdProcessing = DtdProcessing.Ignore
        }

        Using ms As New MemoryStream(fileContent)
            ' ok: AIK_vb_xxe_injection
            Using reader As XmlReader = XmlReader.Create(ms, settings)
                ' ok: AIK_vb_xxe_injection
                document.Load(reader)
            End Using
        End Using

        Console.WriteLine("Loaded XML:")
        Console.WriteLine(document.OuterXml)
    End Sub

    Public Sub TestReaderSettingsSafeWithXmlTextReader(path As String)
        Try
            Using reader As New XmlTextReader(path)
                reader.DtdProcessing = DtdProcessing.Prohibit

                Dim doc As New XmlDocument()
                ' ok: AIK_vb_xxe_injection
                doc.Load(reader) ' Parsing the XML using .Load() method

                Dim elements As XmlNodeList = doc.DocumentElement.GetElementsByTagName("*")
                For Each element As XmlNode In elements
                    Console.WriteLine("Inner XML: " & element.InnerXml)
                Next
            End Using
        Catch ex As Exception
            Console.WriteLine(ex.Message)
        End Try
    End Sub

    Private Sub TestReaderWithoutSettings(path As String)
        Try
            ' ruleid: AIK_vb_xxe_injection
            Dim reader As XmlReader = XmlReader.Create(path)

            While reader.Read()
                If reader.NodeType = XmlNodeType.Element Then
                    Console.WriteLine("Inner XML: " & reader.ReadInnerXml())
                End If
            End While
        Catch ex As Exception
            Console.WriteLine(ex.Message.ToString())
        End Try
    End Sub

    ' Aikido's Customer case
    Private Sub AikidoCustomerCase(args As String())
        Dim xmlString As String = "<?xml version=""1.0"" encoding=""UTF-8""?><note><to>User</to><from>user1</from><heading>Reminder</heading><body>Don't forget me this weekend!</body></note>"
        Dim fileContent As Byte() = Encoding.UTF8.GetBytes(xmlString)

        Dim document As New XmlDocument() With {
            .PreserveWhitespace = True
        }
        Dim settings As New XmlReaderSettings() With {
            .DtdProcessing = DtdProcessing.Prohibit,
            .lol = True,
            .XmlResolver = Nothing
        }

        Using ms As New MemoryStream(fileContent)
            ' ok: AIK_vb_xxe_injection
            Using reader As XmlReader = XmlReader.Create(args, settings)
                ' ok: AIK_vb_xxe_injection
                document.Load(reader)
            End Using
        End Using

        ' Example output to show the loaded document.
        Console.WriteLine("Loaded XML:")
        Console.WriteLine(document.OuterXml)
    End Sub

    Private Sub TestSourceReadLine()
        Dim path As String = Console.ReadLine()
        ' ruleid: AIK_vb_xxe_injection
        Dim reader As XmlReader = XmlReader.Create(path)
    End Sub

    Private Sub TestSourceHttpContextRequest(path As String, ctx As HttpContext)
        Dim xmlPath As String = ctx.Request.Query("xmlPath").ToString()
        ' ruleid: AIK_vb_xxe_injection
        Dim reader As XmlReader = XmlReader.Create(xmlPath)
    End Sub

    Private Sub TestSourceHttpContextRequestItem(path As String, ctx As HttpContext)
        Dim xmlPath As String = ctx.Request.Query.Item("xmlPath").ToString()
        Dim doc As New XmlDocument()
        ' ruleid: AIK_vb_xxe_injection
        doc.Load(xmlPath)
    End Sub

    Private Class ControlWithText
        Public Property Text As String
    End Class

    Private Sub TestSourceInputText(ctrl As ControlWithText)
        Dim path As String = ctrl.Text
        Dim doc As New XmlDocument()
        ' ruleid: AIK_vb_xxe_injection
        doc.LoadXml(path)
    End Sub

    Private Sub TestSourceClipboardGetText()
        Dim xmlContent As String = Clipboard.GetText()
        Dim doc As New XmlDocument()
        ' ruleid: AIK_vb_xxe_injection
        doc.LoadXml(xmlContent)
    End Sub

    Private Sub TestSourceGetCommandLineArgs()
        Dim args As String() = Environment.GetCommandLineArgs()
        If args.Length > 1 Then
            ' ruleid: AIK_vb_xxe_injection
            Dim reader As XmlReader = XmlReader.Create(args(1))
        End If
    End Sub

    Public Class XmlController
        Inherits Controller

        Public Sub TestSourceControllerRequest()
            Dim xmlPath As String = Request.Query("xmlPath").ToString()
            ' ruleid: AIK_vb_xxe_injection
            Dim reader As XmlReader = XmlReader.Create(xmlPath)
        End Sub
    End Class

    Private Sub TestSinkLoadXml(xmlString As String)
        Dim document As New XmlDocument()
        ' ruleid: AIK_vb_xxe_injection
        document.LoadXml(xmlString)
    End Sub

    Private Sub TestSinkCreateThreeArgs(stream As Stream, baseUri As String)
        Dim settings As New XmlReaderSettings()
        ' ruleid: AIK_vb_xxe_injection
        Dim reader As XmlReader = XmlReader.Create(stream, settings, baseUri)
    End Sub

    Private Sub TestSanitizerProhibitDtdTrue(path As String)
        Dim settings As New XmlReaderSettings()
        settings.ProhibitDtd = True
        ' ok: AIK_vb_xxe_injection
        Dim reader As XmlReader = XmlReader.Create(path, settings)
    End Sub

    Private Sub TestSanitizerXmlDocumentResolverNothing(path As String)
        Dim document As New XmlDocument()
        document.XmlResolver = Nothing
        ' ok: AIK_vb_xxe_injection
        document.Load(path)
    End Sub

    Private Sub TestSanitizerNewXmlDocumentWithResolverNothing(xmlString As String)
        Dim document As New XmlDocument With {.XmlResolver = Nothing}
        ' ok: AIK_vb_xxe_injection
        document.LoadXml(xmlString)
    End Sub

    Private Sub TestSanitizerXmlTextReaderDtdIgnore(path As String)
        Using reader As New XmlTextReader(path)
            reader.DtdProcessing = DtdProcessing.Ignore
            Dim doc As New XmlDocument()
            ' ok: AIK_vb_xxe_injection
            doc.Load(reader)
        End Using
    End Sub

    Private Sub TestSanitizerUsingCreateWithProhibit(path As String)
        ' ok: AIK_vb_xxe_injection
        Using reader = XmlReader.Create(path, New XmlReaderSettings With {.DtdProcessing = DtdProcessing.Prohibit})
            Dim doc As New XmlDocument()
            ' ok: AIK_vb_xxe_injection
            doc.Load(reader)
        End Using
    End Sub

End Class

End Namespace