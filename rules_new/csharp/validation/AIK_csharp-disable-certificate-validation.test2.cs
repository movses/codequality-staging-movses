using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;
using Net8_WebApi_InsecureApp.Data;
using Net8_WebApi_InsecureApp.Models;
using System.Net.Http.Headers;
using System.ServiceModel.Syndication;
using System.Text;
using System.Text.Json;
using System.Xml;

namespace Net8_WebApi_InsecureApp.Controllers
{
    /// <summary>
    /// Contrôleur démontrant la vulnérabilité API10:2023 - Unsafe Consumption of APIs
    /// Ce contrôleur contient intentionnellement des vulnérabilités pour des fins éducatives
    /// NE PAS UTILISER EN PRODUCTION
    /// </summary>
    [ApiController]
    [Route("api/external")]
    public class Api10UnsafeConsumptionController : ControllerBase
    {
        private readonly AppDbContext _context;
        private readonly IHttpClientFactory _httpClientFactory;
        private readonly ILogger<Api10UnsafeConsumptionController> _logger;
        private readonly IConfiguration _configuration;
        private readonly IWebHostEnvironment _environment;
        private static readonly HttpClient _unsafeClient = new HttpClient(new HttpClientHandler
        {
            // VULNÉRABLE: Désactive la validation SSL
            // ruleid: AIK_csharp-disable-certificate-validation
            ServerCertificateCustomValidationCallback = (sender, cert, chain, sslPolicyErrors) => true,
            AllowAutoRedirect = true,
            MaxAutomaticRedirections = 10
        });

        [HttpPost("verify/user")]
        public async Task<IActionResult> VerifyUser([FromBody] UserVerification request)
        {
            // VULNÉRABLE: Envoie des données sensibles à un service externe
            var verificationData = new
            {
                email = request.Email,
                ssn = request.SocialSecurityNumber, // VULNÉRABLE: SSN en clair
                phone = request.Phone,
                additionalData = request.AdditionalData
            };

            var apiConfig = await _context.Set<ExternalApiConfig>()
                .FirstOrDefaultAsync(c => c.Name == "UserVerification");

            if (apiConfig == null)
            {
                // VULNÉRABLE: Utilise une URL par défaut non sécurisée
                apiConfig = new ExternalApiConfig
                {
                    BaseUrl = "http://verification.untrusted-api.com",
                    ValidateSsl = false
                };
            }

            var url = $"{apiConfig.BaseUrl}/verify";
            var content = new StringContent(JsonSerializer.Serialize(verificationData), Encoding.UTF8, "application/json");

            // VULNÉRABLE: Pas de validation du certificat SSL
            var handler = new HttpClientHandler
            { 
                // ruleid: AIK_csharp-disable-certificate-validation
                ServerCertificateCustomValidationCallback = (message, cert, chain, errors) => true
            };

            using var client = new HttpClient(handler);
            var response = await client.PostAsync(url, content);
            var responseContent = await response.Content.ReadAsStringAsync();
            //Problème: Lit toute la réponse en mémoire Risques:
            //OutOfMemoryException avec grandes réponses
            //DoS par épuisement mémoire


            #region version corrigée
            // Configuration sécurisée du HttpClient
            // ok: AIK_csharp-disable-certificate-validation
            var handler2 = new HttpClientHandler
            {
                // CORRECTION 1: Validation SSL activée (comportement par défaut)
                // ServerCertificateCustomValidationCallback reste null
            };

            using var client2 = new HttpClient(handler)
            {
                // CORRECTION 3: Timeout approprié
                Timeout = TimeSpan.FromSeconds(30)
            };

            // CORRECTION 2: Validation de l'URL
            if (!IsUrlAllowed(url))
            {
                throw new InvalidOperationException("URL non autorisée");
            }

            // CORRECTION 4: Limite de taille pour la réponse
            client.MaxResponseContentBufferSize = 10 * 1024 * 1024; // 10 MB max

            var response2 = await client.PostAsync(url, content);

            // Vérifier la taille avant de lire
            if (response.Content.Headers.ContentLength > 10 * 1024 * 1024)
            {
                throw new InvalidOperationException("Réponse trop grande");
            }

            var responseContent2 = await response.Content.ReadAsStringAsync();

            #endregion


            // VULNÉRABLE: Parse et retourne directement la réponse
            var verificationResult = JsonSerializer.Deserialize<VerificationResponse>(responseContent);
            verificationResult!.RawProviderData = responseContent;

            return Ok(verificationResult);
        }
    }

    public class ExternalApiResponse
    {
        public string? FileUrl { get; set; }
        public string? FileId { get; set; }
    }
}