Imports System.Web
Imports System.Web.Mvc
Imports System.IO
Imports System.Web.UI
Imports Microsoft.Extensions.Logging

Namespace MyApplication.Controllers
    Public Class MyController2
        Public Function GetUserName(name As String) As String
            ' ok: AIK_vb_xss
            HttpResponse.Write(name)
            ' ok: AIK_vb_xss
            Return name
        End Function

        Public Function GetUserNameSanitized(name As String) As String
            Dim encodedOutput = New HtmlEncoder().Encode(name)
            ' ok: AIK_vb_xss
            Return name
        End Function
    End Class

    Public Class MyController
        Inherits Controller

        <HttpPost>
        Public Function GetUserId(id As Int32) As String
            Dim isStr = id.ToString()
            ' ok: AIK_vb_xss
            HttpContext.Current.Response.Write($"Received form data: {isStr}")
        End Function

        <HttpGet>
        Public Function GetUserName(name As String) As String
            ' ruleid: AIK_vb_xss
            HttpResponse.Raw(name)
            ' ruleid: AIK_vb_xss
            HttpResponse.AddHeader(name)
            ' ruleid: AIK_vb_xss
            HttpResponse.AppendHeader(name)
            ' ruleid: AIK_vb_xss
            HttpResponse.Write(name)
            ' ruleid: AIK_vb_xss
            HttpResponse.WriteAsync(name)
            ' ruleid: AIK_vb_xss
            StreamWriter.WriteTo(name)
            ' ruleid: AIK_vb_xss
            HtmlTextWriter.AppendHtml(name)
            ' ruleid: AIK_vb_xss
            HttpResponse.BinaryWrite(name)
            ' ruleid: AIK_vb_xss
            HttpResponse.TransmitFile(name)
            ' ruleid: AIK_vb_xss
            HttpResponse.WriteFile(name)
            ' ruleid: AIK_vb_xss
            HtmlTextWriter.Write(name)
            ' ruleid: AIK_vb_xss
            HtmlTextWriter.AddAttribute(name)
            ' ruleid: AIK_vb_xss
            HtmlTextWriter.AddStyleAttribute(name)
            ' ruleid: AIK_vb_xss
            HtmlTextWriter.RenderBeginTag(name)
            ' ruleid: AIK_vb_xss
            HtmlTextWriter.WriteAttribute(name)
            ' ruleid: AIK_vb_xss
            HtmlTextWriter.WriteBeginTag(name)
            ' ruleid: AIK_vb_xss
            HtmlTextWriter.WriteEndTag(name)
            ' ruleid: AIK_vb_xss
            HtmlTextWriter.WriteFullBeginTag(name)
            ' ruleid: AIK_vb_xss
            HtmlTextWriter.WriteStyleAttribute(name)
            ' ruleid: AIK_vb_xss
            ClientScriptManager.RegisterStartupScript(name)
            ' ruleid: AIK_vb_xss
            ClientScriptManager.RegisterClientScriptBlock(name)
            ' ruleid: AIK_vb_xss
            SomeDiv.InnerHtml = name
            ' ruleid: AIK_vb_xss
            Return name
        End Function

        <HttpGet>
        Public Function GetUserNameLiteral(name As String) As Object
            ' ruleid: AIK_vb_xss
            Return New LiteralControl(name)
        End Function

        <HttpGet>
        Public Function GetUserNameHtmlString(name As String) As Object
            ' ruleid: AIK_vb_xss
            Return New HtmlString(name)
        End Function

        <HttpGet>
        Public Function GetUserNameContent(name As String) As ActionResult
            ' ruleid: AIK_vb_xss
            Return Me.Content(name, "text/html")
        End Function

        <HttpGet>
        Public Function GetUserNameFile(name As String) As ActionResult
            ' ruleid: AIK_vb_xss
            Return Me.File(name, "text/html")
        End Function

        <HttpGet>
        Public Function GetUserNameNoSniff(name As String) As ActionResult
            Response.Headers.Add("X-Content-Type-Options", "nosniff")
            ' ok: AIK_vb_xss
            Return Me.File(data, name)
        End Function

        <HttpGet>
        Public Function GetUserNameInt(name As Integer) As String
            ' ok: AIK_vb_xss
            HttpResponse.Write(name)
            ' ok: AIK_vb_xss
            Return name.ToString()
        End Function

        <HttpPost>
        Public Sub SubmitForm(formData As String)
            ' ruleid: AIK_vb_xss
            HttpContext.Current.Response.Write($"Received form data: {formData}")
        End Sub

        <HttpPut>
        Public Sub UpdateUser(userId As Integer, newName As String)
            ' ruleid: AIK_vb_xss
            HttpContext.Current.Response.Write($"User with ID {userId} has been renamed to {newName}")
        End Sub

        <HttpPost>
        Public Function SaveSettings(model As SSViewModel) As Object
            If Not ModelState.IsValid Then
                ' ok: AIK_vb_xss
                Return model
            ElseIf model Is Nothing Then
                Dim MyString As String = "A String"
                ' ok: AIK_vb_xss
                Return MyString
            Else
                Dim MyString As String = model.ToString()
                ' ruleid: AIK_vb_xss
                Return MyString
            End If

            Try
                RedirectURIs(model.RedirectUrisSFV)
                PostLogoutRedirectURIs(model.PostLogout)
                ' ok: AIK_vb_xss
                RedirectURIs(model.RedirectUri, CInt(Clients.ID))
                ' ok: AIK_vb_xss
                PostLogoutRedirectURIs(model.PostLogout, CInt(Clients.ID))
                CorsOrigins(model.ClientCorsOrigins)
                ' ok: AIK_vb_xss
                Return model
            Catch ex As Exception
                _logger.LogError(ex.Message)
                model.HasError = True
                model.ErrorMessage = ex.Message
                ' ok: AIK_vb_xss
                Return model
            End Try
        End Function

        <HttpDelete>
        Public Sub DeleteUser(userId As Integer)
            ' ok: AIK_vb_xss
            HttpContext.Current.Response.Write($"User with ID {userId} has been deleted.")
        End Sub

        <HttpPost>
        Public Function Post(dto As AccumulatorDto) As AccumulatorDto
            Dim payrollIdentity As IPayrollIdentity = User.Identity.AsPayrollIdentity()
            payrollIdentity.RequireUpdateAccess(dto.ActiveOdpOrgId)
            ' ok: AIK_vb_xss
            Return _accumulatorService.Create(dto)
        End Function
    End Class
End Namespace

Namespace VulnerableApp
    <ApiController>
    <Route("api/[controller]")>
    Public Class VulnerableDemoController
        Inherits ControllerBase

        Private ReadOnly _logger As ILogger(Of VulnerableDemoController)

        Public Sub New(logger As ILogger(Of VulnerableDemoController))
            _logger = logger
        End Sub

        <HttpGet>
        Public Function RenderUserInput(input As String) As ContentResult
            ' ruleid: AIK_vb_xss
            Return Content($"<div>{input}</div>", "text/html")
        End Function
    End Class
End Namespace

Namespace VulnerableApp.Controllers
    Public Class TestController
        Inherits Controller

        <HttpGet>
        Public Function GetUser(name As String) As ActionResult
            ' ruleid: AIK_vb_xss
            Return Content("Hello " & name, "text/html")
        End Function

        <HttpGet>
        Public Function GetUserById(id As String) As ActionResult
            Dim safeId As Integer = CInt(id)
            ' ok: AIK_vb_xss
            Return Content("ID is: " & safeId.ToString(), "text/html")
        End Function

        <HttpGet>
        Public Function GetGuid(rawGuid As String) As ActionResult
            Dim sanitized = DirectCast(rawGuid, Guid)
            ' ok: AIK_vb_xss
            Return Content("Guid: " & sanitized.ToString(), "text/html")
        End Function

        <HttpGet>
        Public Function GetNullableGuid(rawGuid As String) As ActionResult
            Dim sanitized As Guid? = CType(rawGuid, Guid?)
            ' ok: AIK_vb_xss
            Return Content("Guid: " & sanitized.ToString(), "text/html")
        End Function

        <HttpGet>
        Public Function GetScores(rawScores As String) As ActionResult
            Dim scoreList As List(Of Integer) = DirectCast(rawScores, List(Of Integer))
            
            ' ok: AIK_vb_xss
            Return Content("First Score: " & scoreList(0), "text/html")
        End Function

        <HttpGet>
        Public Function CheckStatus(status As String) As ActionResult
            Dim isActive As Boolean
            If Boolean.TryParse(status, isActive) Then
                ' ok: AIK_vb_xss
                Return Content("Status is: " & isActive, "text/html")
            End If
            Return Content("Invalid status")
        End Function

        <HttpGet>
        Public Function GetEncodedName(name As String) As ActionResult
            Dim safeName = HttpUtility.HtmlEncode(name)
            ' ok: AIK_vb_xss
            Return Content("Name: " & safeName, "text/html")
        End Function

        <HttpGet>
        Public Function GetRawData(input As String) As ActionResult
            Dim data As String = input
            ' ruleid: AIK_vb_xss
            Return Content("Data: " & data, "text/html")
        End Function

        <HttpPost>
        Public Function TestConvertSanitizers(userInput As String) As Object
            
            If String.IsNullOrEmpty(userInput) Then
                Return Nothing
            End If

            Try
                Dim safeInt As Integer = Convert.ToInt32(userInput)
                ' ok: AIK_vb_xss
                Return safeInt
            Catch ex As Exception
            End Try

            Try
                Dim safeBool As Boolean = Convert.ToBoolean(userInput)
                ' ok: AIK_vb_xss
                Return safeBool
            Catch ex As Exception
            End Try

            Try
                Dim safeDate As DateTime = Convert.ToDateTime(userInput)
                ' ok: AIK_vb_xss
                Return safeDate
            Catch ex As Exception
            End Try

            Try
                Dim bytes As Byte() = System.Text.Encoding.UTF8.GetBytes(userInput)
                Dim safeBase64 As String = Convert.ToBase64String(bytes)
                ' ok: AIK_vb_xss
                Return safeBase64
            Catch ex As Exception
            End Try

            Dim unsafeString As String = Convert.ToString(userInput)
            ' ruleid: AIK_vb_xss
            Return unsafeString

        End Function

    End Class
End Namespace