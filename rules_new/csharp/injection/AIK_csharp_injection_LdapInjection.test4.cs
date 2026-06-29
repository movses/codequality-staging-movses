using System;
using System.Collections.Generic;
using System.Text;
using System.Text.RegularExpressions;
using Microsoft.AspNetCore.Mvc;
using Microsoft.Security.Application; 

namespace Fixtures.Security.LdapInjection
{
    public record LoginDto(string Username, string Department);

    public class LdapStringTruePositives : Controller
    {
        [HttpGet("tp1")]
        public string Tp1([FromQuery] string username)
        {
            // ruleid: AIK_csharp_injection_LdapInjection
            return "(&(objectClass=user)(uid=" + username + "))";
        }

        [HttpGet("tp2")]
        public string Tp2([FromHeader(Name = "X-User")] string user)
        {
            // ruleid: AIK_csharp_injection_LdapInjection
            var filter = $"(sAMAccountName={user})";
            return filter;
        }

        [HttpPost("tp3")]
        public string Tp3([FromForm] string cn)
        {
            // ruleid: AIK_csharp_injection_LdapInjection
            return string.Format("(&(objectClass=person)(cn={0}))", cn);
        }

        [HttpGet("tp4/{group}")]
        public string Tp4([FromRoute] string group)
        {
            // ruleid: AIK_csharp_injection_LdapInjection
            return string.Concat("(&(objectClass=group)(memberOf=", group, "))");
        }

        [HttpGet("tp5")]
        public string Tp5([FromQuery] string mail)
        {
            StringBuilder sb = new StringBuilder();
            sb.Append("(&(objectClass=user)(mail=");
            // ruleid: AIK_csharp_injection_LdapInjection
            sb.Append(mail);
            sb.Append("))");
            return sb.ToString();
        }

        private static string BuildSurnameFilter(string surname)
        {
            // ruleid: AIK_csharp_injection_LdapInjection
            return "(&(objectClass=user)(sn=" + surname + "))";
        }

        [HttpGet("tp9")]
        public string Tp9()
        {
            var token = Request.Cookies["sso"];
            // ruleid: AIK_csharp_injection_LdapInjection
            return $@"(&(objectClass=user)(employeeID={token}))";
        }

        [HttpPost("tp10")]
        public string Tp10([FromBody] LoginDto dto)
        {
            // ruleid: AIK_csharp_injection_LdapInjection
            return "(|(uid=" + dto.Username + ")(mail=" + dto.Username + "))";
        }

        [HttpGet("tp12")]
        public string Tp12([FromQuery] string username)
        {
            var NotSafe = Encoder.LdapFilterEncode(username);
            NotSafe = username; 
            // ruleid: AIK_csharp_injection_LdapInjection
            return "(uid=" + NotSafe + ")";
        }

        [HttpGet("tp13")]
        public string Tp13([FromQuery] string username, [FromQuery] string note)
        {
            var encodedNote = Encoder.LdapFilterEncode(note);
            // ruleid: AIK_csharp_injection_LdapInjection
            return "(uid=" + username + ")";
        }
    }

    public static class MinimalApiBuilder
    {
        public static string BuildSearchFilter(string q)
        {
            // ruleid: AIK_csharp_injection_LdapInjection
            return $"(|(cn={q})(mail={q}))";
        }
    }

    public class LdapStringTrueNegatives : Controller
    {
        public string Tn1()
        {
            // ok: AIK_csharp_injection_LdapInjection
            return "(&(objectClass=user)(uid=service-account))";
        }

        [HttpGet("tn2")]
        public string Tn2([FromQuery] string username)
        {
            var safe = Encoder.LdapFilterEncode(username);
            // ok: AIK_csharp_injection_LdapInjection
            return "(uid=" + safe + ")";
        }

        [HttpGet("tn3")]
        public string Tn3([FromQuery] string cn)
        {
            var safe = EscapeLdapFilter(cn);
            // ok: AIK_csharp_injection_LdapInjection
            return $"(cn={safe})";
        }

        [HttpGet("tn4")]
        public string Tn4([FromQuery] string ou)
        {
            var safeOu = Encoder.LdapDistinguishedNameEncode(ou);
            // ok: AIK_csharp_injection_LdapInjection
            return "OU=" + safeOu + ",DC=corp,DC=local";
        }

        public string Tn5()
        {
            const string objectClass = "user";
            // ok: AIK_csharp_injection_LdapInjection
            return "(&(objectClass=" + objectClass + ")(uid=admin))";
        }

        [HttpGet("tn6")]
        public string Tn6([FromQuery] string employeeId)
        {
            int id = int.Parse(employeeId);
            // ok: AIK_csharp_injection_LdapInjection
            return "(employeeNumber=" + id + ")";
        }

        [HttpGet("tn8")]
        public string Tn8([FromQuery] string role)
        {
            string filter = role switch
            {
                "admin" => "(memberOf=CN=Admins,DC=corp,DC=local)",
                "audit" => "(memberOf=CN=Auditors,DC=corp,DC=local)",
                _       => "(memberOf=CN=Users,DC=corp,DC=local)",
            };
            // ok: AIK_csharp_injection_LdapInjection
            return filter;
        }

        // A1 — three-arg Concat, [FromQuery]
        [HttpGet("a1")]
        public string A1([FromQuery] string username)
        {
            // ruleid: AIK_csharp_injection_LdapInjection
            return string.Concat("(uid=", username, ")");
        }
 
        // A2 — params overload (4+ args), two tainted holes
        [HttpGet("a2")]
        public string A2([FromQuery] string cn, [FromQuery] string mail)
        {
            // ruleid: AIK_csharp_injection_LdapInjection
            return string.Concat("(&(cn=", cn, ")(mail=", mail, "))");
        }
 
        // A3 — LDAP head held in a variable ($LDAP); tainted value concatenated
        [HttpGet("a3")]
        public string A3([FromHeader(Name = "X-User")] string user)
        {
            var ldap = "(&(objectClass=user)(sAMAccountName=";
            // ruleid: AIK_csharp_injection_LdapInjection
            return string.Concat(ldap, user, "))");
        }
 
        // A4 — nested Concat
        [HttpPost("a4")]
        public string A4([FromForm] string surname)
        {
            // ruleid: AIK_csharp_injection_LdapInjection
            return string.Concat("(sn=", string.Concat(surname, "*"), ")");
        }

        // A-TN1 — constants only, no taint
        public string ATn1()
        {
            // ok: AIK_csharp_injection_LdapInjection
            return string.Concat("(uid=", "service-account", ")");
        }
 
        // A-TN2 — tainted value encoded before concat
        [HttpGet("a-tn2")]
        public string ATn2([FromQuery] string username)
        {
            // ok: AIK_csharp_injection_LdapInjection
            return string.Concat("(uid=", Encoder.LdapFilterEncode(username), ")");
        }
    }

    public class FormatCases : Controller
    {
        [HttpGet("b1")]
        public string B1([FromQuery] string username)
        {
            // ruleid: AIK_csharp_injection_LdapInjection
            return string.Format("(uid={0})", username);
        }
 
        [HttpGet("b2/{cn}")]
        public string B2([FromRoute] string cn)
        {
            var mail = Request.Cookies["mail"];
            // ruleid: AIK_csharp_injection_LdapInjection
            return string.Format("(&(cn={0})(mail={1}))", cn, mail);
        }
 
        [HttpGet("b3")]
        public string B3([FromQuery] string q)
        {
            // ruleid: AIK_csharp_injection_LdapInjection
            return string.Format("(|(uid={0})(mail={0}))", q);
        }

        [HttpPost("b5")]
        public string B5([FromBody] LoginDto dto)
        {
            var tmpl = "(&(objectClass=user)(department={0}))";
            // ruleid: AIK_csharp_injection_LdapInjection
            return string.Format(tmpl, dto.Department);
        }

        private static string FormatSurname(string surname)
        {
            // ruleid: AIK_csharp_injection_LdapInjection
            return string.Format("(sn={0})", surname);
        }
 
        public string BTn1()
        {
            // ok: AIK_csharp_injection_LdapInjection
            return string.Format("(uid={0})", "service-account");
        }

        [HttpGet("b-tn2")]
        public string BTn2([FromQuery] string username)
        {
            // ok: AIK_csharp_injection_LdapInjection
            return string.Format("(uid={0})", Encoder.LdapFilterEncode(username));
        }
    }

    public class InterpolationCases : Controller
    {

        [HttpGet("c1")]
        public string C1([FromQuery] string username)
        {
            // ruleid: AIK_csharp_injection_LdapInjection
            return $"(uid={username})";
        }

        [HttpGet("c2")]
        public string C2([FromQuery] string cn, [FromQuery] string mail)
        {
            // ruleid: AIK_csharp_injection_LdapInjection
            return $"(&(cn={cn})(mail={mail}))";
        }

        [HttpGet("c3")]
        public string C3([FromHeader(Name = "X-User")] string user)
        {
            var head = "(&(objectClass=user)(uid=";
            // ruleid: AIK_csharp_injection_LdapInjection
            return $"{head}{user}))";
        }

        [HttpGet("c4")]
        public string C4([FromQuery] string username)
        {
            // ruleid: AIK_csharp_injection_LdapInjection
            return $"(uid={username,-16})";
        }

        [HttpGet("c5")]
        public string C5([FromQuery] string username)
        {
            // ruleid: AIK_csharp_injection_LdapInjection
            return $"(uid={username.Trim().ToLowerInvariant()})";
        }

        [HttpPost("c6")]
        public string C6([FromForm] string group)
        {
            // ruleid: AIK_csharp_injection_LdapInjection
            return $@"(&(objectClass=group)(memberOf={group}))";
        }

        [HttpGet("c-tn1")]
        public string CTn1([FromQuery] string username)
        {
            // ok: AIK_csharp_injection_LdapInjection
            return $"(uid={Encoder.LdapFilterEncode(username)})";
        }

        [HttpGet("c-tn2")]
        public string CTn2([FromQuery] string employeeId)
        {
            int id = int.Parse(employeeId);
            // ok: AIK_csharp_injection_LdapInjection
            return $"(employeeNumber={id})";
        }

        private static string EscapeLdapFilter(string input)
        {
            if (string.IsNullOrEmpty(input)) return input;
            var sb = new StringBuilder(input.Length);
            foreach (char c in input)
            {
                switch (c)
                {
                    case '\\': sb.Append("\\5c"); break;
                    case '*':  sb.Append("\\2a"); break;
                    case '(':  sb.Append("\\28"); break;
                    case ')':  sb.Append("\\29"); break;
                    case '\0': sb.Append("\\00"); break;
                    default:   sb.Append(c);      break;
                }
            }
            return sb.ToString();
        }
    }
}