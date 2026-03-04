Imports System.Net

Public Class SecurityProtocolExamples

    Public Sub InsecureTls11Only()
        ' ruleid: AIK_vb_deprecated_ssl_protocol_usage
        ServicePointManager.SecurityProtocol = SecurityProtocolType.Tls11
    End Sub

    Public Sub InsecureMixedDeprecatedProtocols()
        ' ruleid: AIK_vb_deprecated_ssl_protocol_usage
        ServicePointManager.SecurityProtocol = SecurityProtocolType.Ssl3 Or SecurityProtocolType.Tls Or SecurityProtocolType.Tls13
    End Sub

    Public Sub SecureTls12Only()
        ' ok: AIK_vb_deprecated_ssl_protocol_usage
        ServicePointManager.SecurityProtocol = SecurityProtocolType.Tls12
    End Sub

    Public Sub SecureModernProtocols()
        ' ok: AIK_vb_deprecated_ssl_protocol_usage
        ServicePointManager.SecurityProtocol = SecurityProtocolType.Tls12 Or CType(12288, SecurityProtocolType)
    End Sub

    Public Sub InsecureUsingNumericValues()
        ' ruleid: AIK_vb_deprecated_ssl_protocol_usage
        ServicePointManager.SecurityProtocol = CType(48, SecurityProtocolType) Or SecurityProtocolType.Tls12 Or SecurityProtocolType.Tls13
    End Sub

    Public Sub MixedProtocolsTransitional()
        ' ruleid: AIK_vb_deprecated_ssl_protocol_usage
        ServicePointManager.SecurityProtocol = SecurityProtocolType.Tls Or SecurityProtocolType.Tls11 Or SecurityProtocolType.Tls12
    End Sub

    Public Sub MultipleDeprecated()
        ' ruleid: AIK_vb_deprecated_ssl_protocol_usage
        ServicePointManager.SecurityProtocol = SecurityProtocolType.Ssl3 Or CType(768, SecurityProtocolType) Or SecurityProtocolType.Tls11 Or SecurityProtocolType.Tls10
    End Sub

    Public Sub SetSystemDefault()
        ' ok: AIK_vb_deprecated_ssl_protocol_usage
        ServicePointManager.SecurityProtocol = 0
    End Sub

    Public Sub AddTls12ToCurrent()
        ' ok: AIK_vb_deprecated_ssl_protocol_usage
        ServicePointManager.SecurityProtocol = SecurityProtocolType.Tls12
    End Sub

    Public Sub InsecureUsingDirectCast()
        ' ruleid: AIK_vb_deprecated_ssl_protocol_usage
        ServicePointManager.SecurityProtocol = DirectCast(48, SecurityProtocolType)
    End Sub

    Public Sub InsecureDirectCastInCompound()
        ' ruleid: AIK_vb_deprecated_ssl_protocol_usage
        ServicePointManager.SecurityProtocol = DirectCast(768, SecurityProtocolType) Or SecurityProtocolType.Tls12
    End Sub

    Public Sub SecureDirectCastOnly()
        ' ok: AIK_vb_deprecated_ssl_protocol_usage
        ServicePointManager.SecurityProtocol = DirectCast(3072, SecurityProtocolType)
    End Sub

End Class
