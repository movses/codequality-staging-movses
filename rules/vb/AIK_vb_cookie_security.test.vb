Imports Microsoft.AspNetCore.Builder
Imports Microsoft.AspNetCore.Http
Imports System

Namespace SastUnitTests.Samples
    Public Class CookieOptionsSamples

        Public Shared Sub MapVulnerableCookieRoute(group As RouteGroupBuilder)
            group.MapPost("/set-session", Function(context As HttpContext, sessionId As String)
                context.Response.Cookies.Append("session_id", sessionId, New CookieOptions With {
                    ' ruleid: AIK_vb_cookie_security
                    .HttpOnly = False,
                    ' ruleid: AIK_vb_cookie_security
                    .Secure = False,
                    ' ruleid: AIK_vb_cookie_security
                    .SameSite = SameSiteMode.None,
                    ' ruleid: AIK_vb_cookie_security
                    .Expires = DateTimeOffset.UtcNow.AddYears(1)
                })

                Return Results.Ok(New With { Key .message = "Session set" })
            End Function)
        End Sub

        Public Shared Sub Bad_HttpOnlyFalse_Assignment(response As HttpResponse)
            Dim opt As New CookieOptions()
            ' ruleid: AIK_vb_cookie_security
            opt.HttpOnly = False
            ' ok: AIK_vb_cookie_security
            opt.Secure = True
            ' ok: AIK_vb_cookie_security
            opt.SameSite = SameSiteMode.Lax
            ' ruleid: AIK_vb_cookie_security
            opt.Expires = DateTimeOffset.UtcNow.AddDays(365)

            response.Cookies.Append("session", "value", opt)
        End Sub

        Public Shared Sub Bad_SecureFalse_Initializer(response As HttpResponse)
            Dim opt As New CookieOptions With {
                ' ok: AIK_vb_cookie_security
                .HttpOnly = True,
                ' ruleid: AIK_vb_cookie_security
                .Secure = False,
                ' ok: AIK_vb_cookie_security
                .SameSite = SameSiteMode.Lax,
                ' ruleid: AIK_vb_cookie_security
                .Expires = New DateTimeOffset(DateTime.Now.AddMonths(12))
            }

            response.Cookies.Append("session", "value", opt)
        End Sub

        Public Shared Sub Bad_SameSiteNone_WithoutSecure(response As HttpResponse)
            Dim opt As New CookieOptions()
            ' ok: AIK_vb_cookie_security
            opt.HttpOnly = True
            ' ruleid: AIK_vb_cookie_security
            opt.Secure = False
            ' ruleid: AIK_vb_cookie_security
            opt.SameSite = SameSiteMode.None

            response.Cookies.Append("session", "value", opt)
        End Sub

        Public Shared Sub Bad_PersistentSessionCookie(response As HttpResponse)
            Dim opt As New CookieOptions With {
                ' ok: AIK_vb_cookie_security
                .HttpOnly = True,
                ' ok: AIK_vb_cookie_security
                .Secure = True,
                ' ok: AIK_vb_cookie_security
                .SameSite = SameSiteMode.Lax,
                ' ruleid: AIK_vb_cookie_security
                .Expires = DateTimeOffset.UtcNow.AddYears(5),
                .Path = "/"
            }

            response.Cookies.Append("session", "value", opt)
        End Sub

        Public Shared Sub Bad_SensitiveCookie_NotHttpOnly(response As HttpResponse)
            Dim opt As New CookieOptions With {
                ' ruleid: AIK_vb_cookie_security
                .HttpOnly = False,
                ' ok: AIK_vb_cookie_security
                .Secure = True,
                ' ok: AIK_vb_cookie_security
                .SameSite = SameSiteMode.Lax,
                .Path = "/"
            }

            response.Cookies.Append("auth_token", "value", opt)
        End Sub

        Public Shared Sub Good_HostOnly_SessionCookie(response As HttpResponse)
            Dim opt As New CookieOptions With {
                ' ok: AIK_vb_cookie_security
                .HttpOnly = True,
                ' ok: AIK_vb_cookie_security
                .Secure = True,
                ' ok: AIK_vb_cookie_security
                .SameSite = SameSiteMode.Lax,
                .Path = "/"
            }

            response.Cookies.Append("session", "value", opt)
        End Sub

        Public Shared Sub Good___Host_PrefixedCookie(response As HttpResponse)
            Dim opt As New CookieOptions With {
                ' ok: AIK_vb_cookie_security
                .HttpOnly = True,
                ' ok: AIK_vb_cookie_security
                .Secure = True,
                ' ok: AIK_vb_cookie_security
                .SameSite = SameSiteMode.Lax,
                .Path = "/"
            }

            response.Cookies.Append("__Host-session", "value", opt)
        End Sub

        Public Shared Sub Good_NarrowPath_AppScoped(response As HttpResponse)
            Dim opt As New CookieOptions With {
                ' ok: AIK_vb_cookie_security
                .HttpOnly = True,
                ' ok: AIK_vb_cookie_security
                .Secure = True,
                ' ok: AIK_vb_cookie_security
                .SameSite = SameSiteMode.Lax,
                .Path = "/app"
            }

            response.Cookies.Append("app_session", "value", opt)
        End Sub

        Public Shared Sub CrossSiteCookie_SameSiteNone_Secure(response As HttpResponse)
            Dim opt As New CookieOptions()
            ' ok: AIK_vb_cookie_security
            opt.HttpOnly = True
            ' ok: AIK_vb_cookie_security
            opt.Secure = True
            ' ruleid: AIK_vb_cookie_security
            opt.SameSite = SameSiteMode.None
            opt.Path = "/"

            response.Cookies.Append("sso_state", "value", opt)
        End Sub

        Public Shared Sub Good_SubdomainSharedCookie(response As HttpResponse)
            Dim opt As New CookieOptions With {
                ' ok: AIK_vb_cookie_security
                .HttpOnly = True,
                ' ok: AIK_vb_cookie_security
                .Secure = True,
                ' ok: AIK_vb_cookie_security
                .SameSite = SameSiteMode.Lax,
                .Domain = ".example.com",
                .Path = "/"
            }

            response.Cookies.Append("shared_session", "value", opt)
        End Sub

        Public Shared Sub Good_ShortLivedCookie(response As HttpResponse)
            Dim opt As New CookieOptions With {
                ' ok: AIK_vb_cookie_security
                .HttpOnly = True,
                ' ok: AIK_vb_cookie_security
                .Secure = True,
                ' ok: AIK_vb_cookie_security
                .SameSite = SameSiteMode.Lax,
                ' ok: AIK_vb_cookie_security
                .MaxAge = TimeSpan.FromMinutes(10)
            }

            response.Cookies.Append("one_time", "value", opt)
        End Sub

        Public Shared Sub Good_DeleteCookie_WithMatchingScope(response As HttpResponse)
            Dim opt As New CookieOptions With {
                ' ok: AIK_vb_cookie_security
                .HttpOnly = True,
                ' ok: AIK_vb_cookie_security
                .Secure = True,
                ' ok: AIK_vb_cookie_security
                .SameSite = SameSiteMode.Lax,
                ' ok: AIK_vb_cookie_security
                .Expires = New DateTimeOffset(DateTime.Now.AddDays(1))
            }

            response.Cookies.Delete("session", opt)
        End Sub

        Public Shared Sub Bad_WithBlock_Assignment(response As HttpResponse)
            Dim opt As New CookieOptions()
            With opt
                ' ok: AIK_vb_cookie_security
                .HttpOnly = True
                ' ruleid: AIK_vb_cookie_security
                .Secure = False
                ' ruleid: AIK_vb_cookie_security
                .SameSite = SameSiteMode.None
                ' ruleid: AIK_vb_cookie_security
                .MaxAge = TimeSpan.FromDays(400)
            End With

            response.Cookies.Append("session", "value", opt)
        End Sub

        Public Shared Sub Bad_Conditional_Assignment(response As HttpResponse, isLocalEnvironment As Boolean)
            Dim opt As New CookieOptions With {
                .Secure = True,
                .HttpOnly = True
            }

            If isLocalEnvironment Then
                ' ruleid: AIK_vb_cookie_security
                opt.Secure = False
                ' ruleid: AIK_vb_cookie_security
                opt.SameSite = SameSiteMode.None
            End If

            response.Cookies.Append("session", "value", opt)
        End Sub

        Public Shared Sub Bad_Expiration_Using_Constants(response As HttpResponse)
            Const EXPIRE_DAYS As Integer = 366
            Const EXPIRE_MONTHS As Integer = 24

            Dim opt As New CookieOptions()
            ' ruleid: AIK_vb_cookie_security
            opt.MaxAge = TimeSpan.FromDays(EXPIRE_DAYS)
            ' ruleid: AIK_vb_cookie_security
            opt.Expires = DateTime.Now.AddMonths(EXPIRE_MONTHS)

            response.Cookies.Append("session", "value", opt)
        End Sub


        Public Shared Sub Bad_Expiration_Math(response As HttpResponse)
            Dim opt As New CookieOptions()
            
            ' ruleid: AIK_vb_cookie_security
            opt.MaxAge = TimeSpan.FromDays(300 + 70) 
            ' ruleid: AIK_vb_cookie_security
            opt.Expires = DateTimeOffset.UtcNow.AddYears(1 + 1)

            response.Cookies.Append("session", "value", opt)
        End Sub

        Public Shared Sub Bad_Factory_Method(response As HttpResponse)
            Dim opt = CreateBaseOptions()
            
            ' ruleid: AIK_vb_cookie_security
            opt.HttpOnly = False 
            
            response.Cookies.Append("session", "value", opt)
        End Sub

        Private Shared Function CreateBaseOptions() As CookieOptions
            Return New CookieOptions With {
                .Secure = True,
                .SameSite = SameSiteMode.Lax
            }
        End Function

        Public Shared Sub Good_Complex_Config(response As HttpResponse)
            Const SAFE_DAYS As Integer = 30
            
            Dim opt As New CookieOptions()
            With opt
                ' ok: AIK_vb_cookie_security
                .Secure = True
                ' ok: AIK_vb_cookie_security
                .HttpOnly = True
                ' ok: AIK_vb_cookie_security
                .SameSite = SameSiteMode.Strict
                ' ok: AIK_vb_cookie_security
                .Expires = DateTimeOffset.UtcNow.AddDays(SAFE_DAYS)
                ' ok: AIK_vb_cookie_security
                .MaxAge = TimeSpan.FromDays(180)
            End With

            response.Cookies.Append("secure_session", "value", opt)
        End Sub

        Public Shared Sub CookieDeletion(response As HttpResponse)
            Dim cookie As HttpCookie = New HttpCookie("cookie", "")
            ' ok: AIK_vb_cookie_security
	        cookie.Expires = DateTime.Now.AddYears(-1)
        End Sub

    End Class
End Namespace


