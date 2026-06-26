using System;
using System.Collections.Generic;
using System.Drawing;
using System.IO;
using System.Net;
using System.Reflection;
using System.Threading;

class DnsSettings
{
    public static bool AllowSelfSignedCert = false;

    private static void Run(IEnumerable<string> args)
    {
        // ruleid: AIK_csharp-disable-certificate-validation
        ServicePointManager.ServerCertificateValidationCallback += (sender, cert, chain, sslPolicyErrors) => true;

        if (DnsSettings.AllowSelfSignedCert)
        {
            // ruleid: AIK_csharp-disable-certificate-validation
            ServicePointManager.ServerCertificateValidationCallback +=
                (sender, cert, chain, sslPolicyErrors) => true;
        }

    }

    public void ExampleMethod()
    {
        // ruleid: AIK_csharp-disable-certificate-validation
        ServicePointManager.ServerCertificateValidationCallback += (sender, cert, chain, error) => { return true; };
    }

    public void GetHttpClient(string ipAddress, int timeoutInSeconds)
    {
        // ruleid: AIK_csharp-disable-certificate-validation
        ServicePointManager.ServerCertificateValidationCallback += (sender, cert, chain, sslPolicyError) => true;
        var EndPoint = "https://" + ipAddress + "/api";
        var httpClientHandler = new HttpClientHandler();
        // ruleid: AIK_csharp-disable-certificate-validation
        httpClientHandler.ServerCertificateCustomValidationCallback = (message, cert, chain, sslPolicyErrors) =>
        {
            return true;
        };

        _client = new HttpClient(httpClientHandler) { BaseAddress = new Uri(EndPoint), Timeout = TimeSpan.FromSeconds(timeoutInSeconds) };
    }

    public HttpClient Create()
    {
        var httpClientHandler = new HttpClientHandler();

#if !NET462
        // ruleid: AIK_csharp-disable-certificate-validation
        httpClientHandler.ServerCertificateCustomValidationCallback = (message, cert, chain, errors) => { return true; };
#else
// ruleid: AIK_csharp-disable-certificate-validation
    ServicePointManager.ServerCertificateValidationCallback += (sender, cert, chain, sslPolicyErrors) => true;
    ServicePointManager.SecurityProtocol |= SecurityProtocolType.Tls12;
#endif

        var httpClient = new HttpClient(httpClientHandler);

        httpClient.BaseAddress = _baseUri.Normalize();

        httpClient.DefaultRequestHeaders.Clear();
        httpClient.DefaultRequestHeaders.Accept.Add(new MediaTypeWithQualityHeaderValue("application/json"));
        httpClient.DefaultRequestHeaders.Add("Authorization", "Bearer " + _token);
        httpClient.DefaultRequestHeaders.Add("User-Agent", ".NET Reporter");

        return httpClient;
    }

    [System.Diagnostics.Conditional("DEBUG")]
    public void ExampleDebugMethod()
    {
        // ok: AIK_csharp-disable-certificate-validation
        ServicePointManager.ServerCertificateValidationCallback += (sender, cert, chain, error) => { return true; };
    }

    public static void ConfigureSslPolicy(CertificateConfig config)
    {
        if (_sslPolicyConfigured) return;
        _sslPolicyConfigured = true;
        // ok: AIK_csharp-disable-certificate-validation
        ServicePointManager.ServerCertificateValidationCallback += (sender, cert, chain, sslPolicyErrors) =>
        {
            if (sslPolicyErrors == SslPolicyErrors.None) return true;

            if (config.AcceptAll) return true;

            if (cert != null && (config.AllowList?.Any(acc => acc.ToLower() == cert.GetCertHashString().ToLower()) ?? false)) return true;

            return false;
        };
    }

    public static void WithDangerousAcceptAny()
    {
        var httpClientHandler = new HttpClientHandler()
        // ruleid: AIK_csharp-disable-certificate-validation
        httpClientHandler.ServerCertificateCustomValidationCallback = HttpClientHandler.DangerousAcceptAnyServerCertificateValidator;
        // ruleid: AIK_csharp-disable-certificate-validation
        httpClientHandler.ServerCertificateCustomValidationCallback = (message, cert, chain, errors) => { return true; };
        using (var client = new HttpClient(httpClientHandler))
        {
            // Make your request...
        }
    }

    public void DisableTlsValidation()
    {
        // ruleid: AIK_csharp-disable-certificate-validation
        ServicePointManager.ServerCertificateValidationCallback =
            (sender, cert, chain, errors) => true;
    }
}