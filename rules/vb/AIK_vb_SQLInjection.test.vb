Imports System.Diagnostics
Imports Microsoft.AspNetCore.Mvc
Imports MvcMovie.Models
Imports System
Imports System.Data
Imports System.Data.OleDb
Imports System.Data.SqlClient
Imports System.Data.Odbc
Imports System.Data.Linq
Imports MySql.Data.MySqlClient
Imports Cassandra
Imports Microsoft.EntityFrameworkCore

Namespace MvcMovie.Controllers

    Public Class HomeCtrl
        Inherits Controller

        Private ReadOnly _context As YourDbContext

        Public Function Test1() As IActionResult
            Dim inputVal As String = Console.ReadLine()
            ' ok: AIK_vb_SQLInjection
            Dim users = Me.db.Users.FromSql($"SELECT * FROM Users WHERE Name LIKE {inputVal}").ToList()
            Return View(users)
        End Function

        Public Function Test1() As IActionResult
            Dim db As New DataContext()
            Dim inputVal As String = Console.ReadLine()
            ' ruleid: AIK_vb_SQLInjection
            Dim users = db.FromSql($"SELECT * FROM Users WHERE Name LIKE {inputVal}").ToList()
            Return View(users)
        End Function

        Public Function Test1() As IActionResult
            Dim inputVal As String = Console.ReadLine()
            ' ok: AIK_vb_SQLInjection
            Dim users = _context.Users.FromSql($"SELECT * FROM Users WHERE Name LIKE {inputVal}").ToList()
            Return View(users)
        End Function

        Public Function Test1() As IActionResult
            Dim inputVal As String = Console.ReadLine()
            ' ruleid: AIK_vb_SQLInjection
            Dim users = _context.Users.FromSqlRaw($"SELECT * FROM Users WHERE Name LIKE % {inputVal} %").ToList()
            Return View(users)
        End Function

        Public Function Test1(inputVal As String) As View
            Dim db As New DataContext()
            ' ruleid: AIK_vb_SQLInjection
            Dim query = $"SELECT * FROM Users WHERE Name LIKE {inputVal}"
            Dim users = db.FromSql(query).ToList()
            Return View(users)
        End Function

        Public Function Test1(inputVal As String) As View
            ' ruleid: AIK_vb_SQLInjection
            Dim query = $"SELECT * FROM Users WHERE Name LIKE {inputVal}"
            Dim users = Me.db.FromSql(query).ToList()
            Return View(users)
        End Function
        Public Function Test1(inputVal As String, inputUnsafe As String) As View
            Dim db As New DataContext()
            ' ruleid: AIK_vb_SQLInjection
            Dim query = $"SELECT * FROM Users WHERE Name LIKE {inputVal}"
            Dim users = Me._context.Users.FromSql(query).ToList()

            ' ruleid: AIK_vb_SQLInjection
            Dim query2 = $"SELECT * FROM Users WHERE Name LIKE {inputUnsafe}"
            Dim users2 = db.FromSql(query2).ToList()
            Return View(users)
        End Function

        Public Function Test2(inputVal As String) As View
            ' ruleid: AIK_vb_SQLInjection
            Dim query = $"SELECT * FROM Users WHERE Name LIKE {inputVal}"
            Dim users = Me.db.FromSql(query).ToList()
            Return View(users)
        End Function

        Public Function Test2(inputVal As String) As View
            ' ruleid: AIK_vb_SQLInjection
            Dim query = $"SELECT * FROM Users WHERE Name LIKE {inputVal}"
            Dim users = Me._dbContext.Users.FromSql(query).ToList()
            Return View(users)
        End Function

        Public Function Test2(inputVal As String) As View
            Dim safeInputVal As New SqlParameter("name", inputVal)
            ' ok: AIK_vb_SQLInjection
            Dim query = $"SELECT * FROM Users WHERE Name LIKE {safeInputVal}"
            Dim users = Me._dbContext.Users.FromSql(query).ToList()
            Return View(users)
        End Function

    End Class

    <Controller>
    Public Class ThisIsCtrller
        Inherits Controller

        Public Function Test6(inputVal As String) As IActionResult
            ' ruleid: AIK_vb_SQLInjection
            Dim users = _context.Users.FromSqlRaw($"SELECT * FROM Users WHERE Name LIKE % {inputVal} %").ToList()
            Return View()
        End Function

        Private Function _doSmth(inputVal As String) As IActionResult
            ' ruleid: AIK_vb_SQLInjection
            Dim users = _context.Users.FromSqlRaw(String.Format("SELECT * FROM Users WHERE Name LIKE %{0}%", inputVal)).ToList()
            Return View()
        End Function

    End Class

    Public Class ThisIsCtrller
        Inherits Controller

        Public Function Test6(inputVal As String) As IActionResult
            Dim session As New Session()
            ' ruleid: AIK_vb_SQLInjection
            Dim users = session.Execute($"SELECT * FROM Users WHERE Name LIKE % {inputVal} %", "").ToList()
            Return View()
        End Function

    End Class

    Public Class ApiConroller
        Inherits ControllerBase

        Public Function Test7(inputVal As String) As IActionResult
            ' ruleid: AIK_vb_SQLInjection
            Dim users = _context.Users.FromSqlRaw(String.Format("SELECT * FROM Users WHERE Name LIKE %{0}%", inputVal)).ToList()
            Return View(users)
        End Function

        Public Function Test8(inputVal As String) As IActionResult
            ' ruleid: AIK_vb_SQLInjection
            Dim users = _context.Users.FromSqlRaw($"SELECT * FROM Users WHERE Name LIKE %{inputVal}%").ToList()
            Return View(users)
        End Function

        Private Function runCmd(httpContext As HttpContext) As Task(Of Boolean)
            Dim name As String = httpContext.Request.Query("name").ToString()
            ' ruleid: AIK_vb_SQLInjection
            Dim users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" & name & "%").ToList()
            Return True
        End Function

        Private Function test9(ctx As AppContext) As Task(Of Boolean)
            Dim name As String = ctx.HttpContext.Request.Query("name").ToString()
            ' ruleid: AIK_vb_SQLInjection
            Dim users = _context.Users.FromSqlRaw(String.Format("SELECT * FROM Users WHERE Name LIKE %{0}%", name)).ToList()
            Return True
        End Function

        Public Function Test10(inputVal As String) As IActionResult
            ' ruleid: AIK_vb_SQLInjection
            Dim users = _context.Users.FromSqlRaw($"SELECT * FROM Users WHERE Name LIKE %{inputVal}%").ToList()
            Return View()
        End Function

        Public Function OkTest4(inputVal As String) As IActionResult
            Dim val As Integer = calcInt(inputVal)
            ' ok: AIK_vb_SQLInjection
            Dim users = _context.Users.FromSqlRaw($"SELECT * FROM Users WHERE Name LIKE %{val}%").ToList()
            Return View()
        End Function

        Private Function somethingElse(val As String) As String
            ' ruleid: AIK_vb_SQLInjection
            Dim users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" & val & "%").ToList()
            Return View()
        End Function

        Private ReadOnly _connectionString As String

        Public Function Test1(inputVal As String) As IActionResult
            Try
                Using connection As New SqlConnection(_connectionString)
                    connection.Open()
                    ' ruleid: AIK_vb_SQLInjection
                    Dim sqlQuery As String = "SELECT * FROM YourTable WHERE id = " & inputVal
                    Using cmd As New SqlCommand(sqlQuery, connection)
                        Using reader As SqlDataReader = cmd.ExecuteReader()
                            Dim results As New List(Of YourDataModel)()
                            While reader.Read()
                                Dim data As New YourDataModel() With {
                                    .Id = Convert.ToInt32(reader("Id")),
                                    .Name = reader("Name").ToString()
                                }
                                results.Add(data)
                            End While

                            Return Ok(results)
                        End Using
                    End Using
                End Using
            Catch ex As Exception
                Return StatusCode(500, $"Internal server error: {ex.Message}")
            End Try
        End Function

        Public Function Test2(<FromBody> body As CmdBody) As IActionResult
            Try
                Using connection As New SqlConnection(_connectionString)
                    connection.Open()
                    ' ruleid: AIK_vb_SQLInjection
                    Dim sqlQuery As String = $"SELECT * FROM Users WHERE Name LIKE %{body.value}%"

                    Using cmd As New SqlCommand()
                        cmd.CommandText = sqlQuery
                        Using reader As SqlDataReader = cmd.ExecuteReader()
                            Dim results As New List(Of YourDataModel)()
                            While reader.Read()
                                Dim data As New YourDataModel() With {
                                    .Id = Convert.ToInt32(reader("Id")),
                                    .Name = reader("Name").ToString()
                                }
                                results.Add(data)
                            End While

                            Return Ok(results)
                        End Using
                    End Using
                End Using
            Catch ex As Exception
                Return StatusCode(500, $"Internal server error: {ex.Message}")
            End Try
        End Function

        Public Function Test3(form As CmdForm) As IActionResult
            Using connection As New OleDbConnection(_connectionString)
                ' ruleid: AIK_vb_SQLInjection
                Dim queryString As String = String.Format("SELECT * FROM Users WHERE Name LIKE %{0}%", form.Line)
                Dim command As New OleDbCommand(queryString, connection)
                command.Parameters.AddWithValue("@pricePoint", paramValue)
                connection.Open()
                Dim reader As OleDbDataReader = command.ExecuteReader()
                Return View(reader)
            End Using
        End Function

    End Class


    Public Class HomeController
        Inherits Controller

        Public Function Test5(inputVal As String) As IActionResult
            Using connection As New OleDbConnection(_connectionString)
                ' ruleid: AIK_vb_SQLInjection
                Dim queryString As String = String.Format("SELECT * FROM Users WHERE Name LIKE %{0}%", inputVal)
                Dim command As New OleDbCommand(queryString, connection)
                command.Parameters.AddWithValue("@pricePoint", paramValue)
                connection.Open()
                Dim reader As OleDbDataReader = command.ExecuteReader()
                Return View(reader)
            End Using
        End Function

    End Class

    <Controller>
    Public Class ThisIsCtrller
        Inherits Controller

        Public Function Test6(inputVal As String) As IActionResult
            ' ruleid: AIK_vb_SQLInjection
            Dim queryString As String = $"SELECT * FROM Users WHERE Name LIKE %{inputVal}%"

            Using connection As New OdbcConnection(_connectionString)
                Dim command As New OdbcCommand()
                command.CommandText = queryString
                command.Parameters.AddWithValue("@pricePoint", paramValue)
                command.ExecuteReader()
            End Using

            Return View()
        End Function

        Public Function Test6(inputVal As String) As IActionResult
            ' ruleid: AIK_vb_SQLInjection
            Dim queryString As String = $"WITH MyPermissions AS( SELECT * FROM Users WHERE Name LIKE %{inputVal}%
                )
                SELECT * FROM MyPermissions
            "
            Return View()
        End Function

        Public Function Test6(inputVal As String) As IActionResult
            ' ruleid: AIK_vb_SQLInjection
            Dim queryString As String = $"WITH [MyPermissions] AS( SELECT * FROM Users WHERE Name LIKE %@{inputVal}%
                )
                SELECT * FROM MyPermissions
            "
            Return View()
        End Function

        Public Function Test6(inputVal As String) As IActionResult
            ' ruleid: AIK_vb_SQLInjection
            Dim queryString As String = $"SELECT * FROM Users WHERE Name LIKE %{inputVal}%"

            Using connection As New OdbcConnection(_connectionString)
                Dim command As New SqlCommand()
                command.CommandText = queryString
                command.Parameters.AddWithValue("@pricePoint", paramValue)
                command.ExecuteReader()
            End Using

            Return View()
        End Function

        Public Function Test6(inputVal As String) As IActionResult
            ' ruleid: AIK_vb_SQLInjection
            Dim queryString As String = $"SELECT * FROM Users WHERE Name LIKE %{inputVal}%"

            Using connection As New OdbcConnection(_connectionString)
                Dim command As New OleDbCommand()
                command.CommandText = queryString
                command.Parameters.AddWithValue("@pricePoint", paramValue)
                command.ExecuteReader()
            End Using

            Return View()
        End Function

        Public Function Test6(inputVal As String) As IActionResult
            ' ruleid: AIK_vb_SQLInjection
            Dim queryString As String = $"SELECT * FROM Users WHERE Name LIKE %{inputVal}%"

            Using connection As New OdbcConnection(_connectionString)
                Dim command As New EntityCommand()
                command.CommandText = queryString
                command.Parameters.AddWithValue("@pricePoint", paramValue)
                command.ExecuteReader()
            End Using

            Return View()
        End Function

        Public Function Test6(inputVal As String) As IActionResult
            ' ruleid: AIK_vb_SQLInjection
            Dim queryString As String = $"SELECT * FROM Users WHERE Name LIKE %{inputVal}%"

            Using connection As New OdbcConnection(_connectionString)
                Dim command As New MySqlCommand()
                command.CommandText = queryString
                command.Parameters.AddWithValue("@pricePoint", paramValue)
                command.ExecuteReader()
            End Using

            Return View()
        End Function

        Public Function Test6(inputVal As String) As IActionResult
            ' ruleid: AIK_vb_SQLInjection
            Dim queryString As String = $"SELECT * FROM Users WHERE Name LIKE %{inputVal}%"

            Using connection As New OdbcConnection(_connectionString)
                Dim command As New NpgsqlCommand()
                command.CommandText = queryString
                command.Parameters.AddWithValue("@pricePoint", paramValue)
                command.ExecuteReader()
            End Using

            Return View()
        End Function

        Public Function Test6(inputVal As String) As IActionResult
            ' ruleid: AIK_vb_SQLInjection
            Dim queryString As String = $"SELECT * FROM Users WHERE Name LIKE %{inputVal}%"

            Using connection As New OdbcConnection(_connectionString)
                Dim command As New OracleCommand()
                command.CommandText = queryString
                command.Parameters.AddWithValue("@pricePoint", paramValue)
                command.ExecuteReader()
            End Using

            Return View()
        End Function

        Public Function OkTest6(inputVal As String) As IActionResult
            ' ok: AIK_vb_SQLInjection
            Dim queryString As String = $"SELECT * FROM Users WHERE Name LIKE %{Int32.Parse(inputVal)}%"

            Using connection As New OdbcConnection(_connectionString)
                Dim command As New OdbcCommand()
                command.CommandText = queryString
                command.Parameters.AddWithValue("@pricePoint", paramValue)
                command.ExecuteReader()
            End Using

            Return View()
        End Function

        Public Function OkTest6(inputVal As String) As IActionResult
            ' ok: AIK_vb_SQLInjection
            Dim queryString As String = $"SELECT * FROM Users WHERE Name LIKE %{Int32.Parse(inputVal)}%"

            Using connection As New OdbcConnection(_connectionString)
                Dim command As New SqliteCommand()
                command.CommandText = queryString
                command.Parameters.AddWithValue("@pricePoint", paramValue)
                command.ExecuteReader()
            End Using

            Return View()
        End Function

        Public Class SL
            Inherits Controller

            <HttpGet>
            Public Function SQLInjection() As IActionResult
                Dim name As String = RequestUtils.GetIfDefined(Request, "name")
                Dim pw As String = RequestUtils.GetIfDefined(Request, "pw")

                If name.Length > 0 Then
                    ' ruleid: AIK_vb_SQLInjection
                    Dim command As New SQLiteCommand($"SELECT * FROM users WHERE name = '{name}' and pw = '{pw}'",
                                                    DatabaseUtils._con)
                End If

                Return View()
            End Function

        End Class

    End Class

End Namespace

Public Class Utils

    Private ReadOnly _connectionString As String

    Public Sub New(context As YourDbContext)
        _connectionString = configuration.GetConnectionString("YourConnectionStringName")
    End Sub

    Private Function Test1(inputVal As String) As IActionResult
        Try
            Using connection As New SqlConnection(_connectionString)
                connection.Open()
                ' ruleid: AIK_vb_SQLInjection
                Dim sqlQuery As String = "SELECT * FROM YourTable WHERE id = " & inputVal
                Using cmd As New SqlCommand(sqlQuery, connection)
                    Using reader As SqlDataReader = cmd.ExecuteReader()
                        Dim results As New List(Of YourDataModel)()
                        While reader.Read()
                            Dim data As New YourDataModel() With {
                                .Id = Convert.ToInt32(reader("Id")),
                                .Name = reader("Name").ToString()
                            }
                            results.Add(data)
                        End While

                        Return Ok(results)
                    End Using
                End Using
            End Using
        Catch ex As Exception
            Return StatusCode(500, $"Internal server error: {ex.Message}")
        End Try
    End Function

    Private Function GetPkg(tenantId As Guid, maxCount As Integer?) As IEnumerable(Of DownloadPkg)
        Dim pkgs As IList(Of DownloadPkg)
        Using command As IDbCommand = connection.CreateCommand()
            command.Transaction = transaction
            Dim sb As New StringBuilder()

            sb.Append("SELECT ")
            If maxCount.HasValue Then
                sb.Append(" TOP ( ")
                ' ok: AIK_vb_SQLInjection
                sb.Append(maxCount.Value)
                sb.Append(") ")
            End If
        End Using
    End Function

    Private Function OkTest1(inputVal As Integer, inputVal2 As String) As IActionResult
        ' ok: AIK_vb_SQLInjection
        Dim queryString As String = String.Format("SELECT * FROM Users WHERE Name LIKE %{0}%", inputVal)
        Dim command As New OleDbCommand(queryString, connection)
        command.Parameters.AddWithValue("@pricePoint", paramValue)
        connection.Open()
        Dim reader As OleDbDataReader = command.ExecuteReader()

        ' ok: AIK_vb_SQLInjection
        Throw New SectorHubNotFoundException($"Update experience operation failed. Mapping with id {inputVal2} not found.")
        ' ok: AIK_vb_SQLInjection
        logger.doSomething($"Update experience operation failed. Mapping with id {inputVal2} not found.")

        Return View(reader)
    End Function
    Public Function GetUserIdsWithMorePermissions(myUsername As String, agencyId As Integer?, Optional fake As String = Nothing) As ISet(Of Integer)
        Dim sql As String =
    $"SELECT
            [aaa].[UserId],
            [aaa].[AgencyId],
            [aaa].[ModuleId],
            [aaa].[AccessLevelId]
        FROM
            [OneLogin].[Account] [a]
        WHERE
            [a].[Username] = @{NameOf(myUsername)}
        ' ruleid: AIK_vb_SQLInjection
            {fake}
    "
        Return SqlQuery.ExecuteQuery(Of Integer)(sql, New With {Key agencyId, Key myUsername}).ToHashSet()
    End Function

    Private Sub foo(a As Integer, param As String)
        ' ruleid: AIK_vb_SQLInjection
        query($"SELECT {param}")
        ' ruleid: AIK_vb_SQLInjection
        query($"SELECT {a} {param}")
        ' ruleid: AIK_vb_SQLInjection
        query($"SELECT {a} {a} {param}")
        ' ruleid: AIK_vb_SQLInjection
        query($"SELECT {a} {param} {a}")
        ' ruleid: AIK_vb_SQLInjection
        query($"SELECT {a} {a} {a} {a} {param} {a}")
        ' ruleid: AIK_vb_SQLInjection
        query($"SELECT {param} {a} {param}")
    End Sub

    Private Sub TruncateTableRecursive(t As Table)
        If ForeignKeysLookup.Contains(t) Then
            For Each fk In ForeignKeysLookup(t)
                ' ruleid: AIK_vb_SQLInjection
                Execute($"delete from {fk.Table.Name}")
            Next
        End If
    End Sub

End Class