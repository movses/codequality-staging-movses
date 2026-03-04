Imports System.Web.Mvc
Imports Microsoft.AspNetCore.Mvc
Imports random 

' ok: AIK_vb_authorization_bypass
<Authorize>
Public Class AdminController
    Inherits Controller

    Public Function Index() As ActionResult
        Return View()
    End Function

End Class

' ok: AIK_vb_authorization_bypass
<AllowAnonymous>
Public Class PublicController
    Inherits Controller

    Public Function Index() As ActionResult
        Return View()
    End Function

End Class



' ruleid: AIK_vb_authorization_bypass
Public Class HomeController
    Inherits Controller

    Public Function Index() As IActionResult
        Return View()
    End Function

End Class

' ok: AIK_vb_authorization_bypass
<Authorize(Roles:="Administrators")>
Public Class AdminController
    Inherits Controller

    Public Function ManageUsers() As IActionResult
        Return View()
    End Function

End Class

' ruleid: AIK_vb_authorization_bypass
<Route("[controller]")>
<ApiController>
<Produces("application/json")>
Public Class CustomersController
    Inherits BaseController

    Public Sub New(sessionIdentityService As ISessionIdentityService)
        MyBase.New(sessionIdentityService)
    End Sub

    <HttpGet("{id}")>
    Public Function [Get](id As Guid) As IActionResult
        Return Ok()
    End Function

    <HttpGet>
    Public Function [Get]() As IActionResult
        Return Ok()
    End Function

End Class


' ruleid: AIK_vb_authorization_bypass
Public Class HomeCtrl
    Inherits Controller

    Private ReadOnly _context As YourDbContext

    Public Sub New(context As YourDbContext)
        _context = context
    End Sub

    Public Function Test1(inputVal As String) As IActionResult
        Dim users = _context.Users.FromSqlRaw("SELECT * FROM Users WHERE Name LIKE %" & inputVal & "%").ToList()
        Return View(users)
    End Function

End Class


' ok: AIK_vb_authorization_bypass
<Authorize(Roles:=BusUsers.ADMIN_ROLES)>
Public Class AdminController
    Inherits Controller

    Public Function Index() As ActionResult
        Return View()
    End Function

End Class

' ok: AIK_vb_authorization_bypass
<Authorize(Roles:=BusUsers.ADMIN_ROLES), AuthCheckMvc>
Public Class AdminController
    Inherits Controller

    Public Function Index() As ActionResult
        Return View()
    End Function

End Class