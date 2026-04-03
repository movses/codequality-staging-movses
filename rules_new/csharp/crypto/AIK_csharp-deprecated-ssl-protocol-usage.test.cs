using System.Net;

public class SecurityProtocolExamples
{
    public void InsecureTls11Only()
    {
        // ruleid: AIK_csharp-deprecated-ssl-protocol-usage
        ServicePointManager.SecurityProtocol = SecurityProtocolType.Tls11;
    }

    public void InsecureMixedDeprecatedProtocols()
    {
        // ruleid: AIK_csharp-deprecated-ssl-protocol-usage
        ServicePointManager.SecurityProtocol = SecurityProtocolType.Ssl3 | SecurityProtocolType.Tls | SecurityProtocolType.Tls13;
    }

    public void SecureTls12Only()
    {
        // ok: AIK_csharp-deprecated-ssl-protocol-usage
        ServicePointManager.SecurityProtocol = SecurityProtocolType.Tls12;
    }

    public void SecureModernProtocols()
    {
        // ok: AIK_csharp-deprecated-ssl-protocol-usage
        ServicePointManager.SecurityProtocol = SecurityProtocolType.Tls12 | (SecurityProtocolType)12288;
    }

    public void InsecureUsingNumericValues()
    {
        // ruleid: AIK_csharp-deprecated-ssl-protocol-usage
        ServicePointManager.SecurityProtocol = (SecurityProtocolType)48 | SecurityProtocolType.Tls12 | SecurityProtocolType.Tls13
    }

    public void MixedProtocolsTransitional()
    {
        // ruleid: AIK_csharp-deprecated-ssl-protocol-usage
        ServicePointManager.SecurityProtocol = SecurityProtocolType.Tls | SecurityProtocolType.Tls11 | SecurityProtocolType.Tls12;
    }

    public void MultipleDeprecated()
    {
        // ruleid: AIK_csharp-deprecated-ssl-protocol-usage
        ServicePointManager.SecurityProtocol = SecurityProtocolType.Ssl3 | (SecurityProtocolType) 768 | SecurityProtocolType.Tls11 | SecurityProtocolType.Tls10;
    }

    public void SetSystemDefault()
    {
        // ok: AIK_csharp-deprecated-ssl-protocol-usage
        ServicePointManager.SecurityProtocol = 0;
    }

    public void AddTls12ToCurrent()
    {
        // ok: AIK_csharp-deprecated-ssl-protocol-usage
        ServicePointManager.SecurityProtocol = SecurityProtocolType.Tls12;
    }

}