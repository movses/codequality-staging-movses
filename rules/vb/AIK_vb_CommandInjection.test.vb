Imports System.Diagnostics
Imports System.IO
Imports System.Threading.Tasks

Public Class Home

    Public Sub Test1(inputVal As String)
        ' ruleid: AIK_vb_CommandInjection
        Process.Start(inputVal)
        ' ruleid: AIK_vb_CommandInjection
        Process.Start(inputVal, "/c dir ")
        ' ruleid: AIK_vb_CommandInjection
        Process.Start("fileName", inputVal)
        ' ruleid: AIK_vb_CommandInjection
        Process.Start("fileName", inputVal, "else")
        ' ok: AIK_vb_CommandInjection
        Process.Start("fileName", "arguments", inputVal)
    End Sub

    Public Sub Test7(inputVal As String)
        Dim pi As New ProcessStartInfo()
        pi.FileName = inputVal
        ' ruleid: AIK_vb_CommandInjection
        Process.Start(pi)
    End Sub

    Public Sub Test9(inputVal As String)
        Dim file As New DirectoryInfo(inputVal)
        Dim pi As New ProcessStartInfo()
        ' ok: AIK_vb_CommandInjection
        pi.FileName = file.FullName
        Process.Start(pi)
    End Sub

    Public Sub Test10(inputVal As String)
        Dim pi As New ProcessStartInfo()
        ' ok: AIK_vb_CommandInjection
        pi.FileName = Path.GetFileName(inputVal)
        Process.Start(pi)
    End Sub

    Public Sub Test11(inputVal As String)
        Dim file As String = Path.GetFileName(inputVal)
        Dim pi As New ProcessStartInfo()
        ' ok: AIK_vb_CommandInjection
        pi.FileName = Path.GetFullPath(file)
        Process.Start(pi)
    End Sub

    Public Sub Test12(inputVal As String)
        If File.Exists(inputVal) Then
            ' ok: AIK_vb_CommandInjection
            Process.Start(inputVal)
        End If
    End Sub

    Public Sub Test8(inputVal As String)
        Dim pi As New ProcessStartInfo()
        pi.Arguments = "dssgd" & inputVal
        ' ruleid: AIK_vb_CommandInjection
        Process.Start(pi)
    End Sub

    Public Sub Test2(body As String)
        ' ok: AIK_vb_CommandInjection
        Process.Start("body")
        Dim val As Integer = CInt(body)
        ' ok: AIK_vb_CommandInjection
        Process.Start(val.ToString())
        Dim val2 As String = "tests"
        ' ok: AIK_vb_CommandInjection
        Process.Start(val2)
    End Sub

    Public Sub Test4(body As String)
        Dim process As New Process()
        ' ruleid: AIK_vb_CommandInjection
        process.StartInfo.FileName = body
        process.StartInfo.WindowStyle = ProcessWindowStyle.Maximized
        process.Start()
        process.WaitForExit()
    End Sub

    Public Sub Test5(body As String)
        Dim process As New Process()
        ' ok: AIK_vb_CommandInjection
        process.StartInfo.FileName = "body"
        process.StartInfo.WindowStyle = ProcessWindowStyle.Maximized
        process.Start()
        process.WaitForExit()
    End Sub

    Public Sub Test6(body As String)
        Dim process As New Process()
        ' ruleid: AIK_vb_CommandInjection
        process.StartInfo.Arguments = body
        process.StartInfo.WindowStyle = ProcessWindowStyle.Maximized
        process.Start()
        process.WaitForExit()
    End Sub

    Public Shared Function CallProcess(what As String, args As String) As Boolean
        Dim processStartInfo As New ProcessStartInfo With {
            .FileName = what,
            .Arguments = args,
            .RedirectStandardOutput = True,
            .CreateNoWindow = True,
            .UseShellExecute = False
        }

        Dim process As New Process With {
            ' ruleid: AIK_vb_CommandInjection
            .StartInfo = processStartInfo
        }
        process.Start()

        Return True
    End Function

    Private Async Function ConnectToVpnUsingRasdial(connectionName As String, phonebookPath As String) As Task
        Dim rasdialCommand As String = $"rasdial ""{connectionName}"" /phonebook:""{phonebookPath}"""

        Dim startInfo As New ProcessStartInfo With {
            .FileName = "cmd.exe",
            .Arguments = $"/c {rasdialCommand}"
        }

        ' ruleid: AIK_vb_CommandInjection
        Using process As New Process With {.StartInfo = startInfo}
            process.Start()
        End Using
    End Function

    Private Async Function test(connectionName As String, phonebookPath As String) As Task
        Dim rasdialCommand As String = $"rasdial ""{connectionName}"" /phonebook:""{phonebookPath}"""

        Dim startInfo As New ProcessStartInfo With {
            .FileName = "cmd.exe",
            .Arguments = $"/c {rasdialCommand}"
        }

        ' ruleid: AIK_vb_CommandInjection
        Using process As New Process With {.StartInfo = startInfo}
            process.Start()
        End Using
    End Function

    Private Function Execute(exe As Executable, arguments As String) As Integer
        Dim process As Process = Nothing
        Try
            process = New Process With {
                .EnableRaisingEvents = True,
                ' ruleid: AIK_vb_CommandInjection
                .StartInfo = New ProcessStartInfo With {
                    .FileName = exe.ToString(),
                    .Arguments = arguments
                }
            }
            process.Start()
        Catch e As Exception
        End Try
        Return 0
    End Function

    Public Shared Function test(fileName As String, Optional arguments As String = Nothing) As Task
        Try
            Dim process As New Process With {
                ' ruleid: AIK_vb_CommandInjection
                .StartInfo = New ProcessStartInfo With {.FileName = fileName, .Arguments = arguments},
                .EnableRaisingEvents = True
            }
            process.Start()
        Catch e As Exception
        End Try
        Return Task.CompletedTask
    End Function

    Public Shared Function Update(CheckOnly As Boolean, UpdaterPath As String, UpdaterName As String, ApplicationName As String, showUpdateDialog As Boolean, subFolder As String, appPath As String) As Boolean
        subFolder = subFolder.Trim()
        Try
            Dim UpdateProcess As New Process()
            ' ok: AIK_vb_CommandInjection
            UpdateProcess.StartInfo.FileName = Path.Combine(UpdaterPath, UpdaterName)
            UpdateProcess.StartInfo.WindowStyle = ProcessWindowStyle.Normal

            If CheckOnly Then
                ' ruleid: AIK_vb_CommandInjection
                UpdateProcess.StartInfo.Arguments = "CheckOnly Silent" & If(subFolder.Length > 0, " /folder:" & subFolder, "") & If(appPath.Length > 0, " /appPath:""" & appPath & """", "")
            End If

            UpdateProcess.Start()
        Catch e As Exception
        End Try
        Return True
    End Function
End Class