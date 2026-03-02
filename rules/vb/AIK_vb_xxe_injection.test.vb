' License: LGPL-3.0 License (c) security-code-scan
Imports System.Xml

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
                    Using xmlReader = XmlReader.Create(section.Body, New XmlReaderSettings With {.Async = True, .DtdProcessing = DtdProcessing.Ignore})
                        Dim xmlDoc As New XmlDocument()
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

    ' <HttpPost("rss/aggregate")>
    Private Sub TestReaderSettings2_Aggregate(path As String)
        ' ruleid: AIK_vb_xxe_injection
        Dim reader As XmlReader = XmlReader.Create(path, settings)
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

End Class

End Namespace