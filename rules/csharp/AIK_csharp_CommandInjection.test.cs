public class Home
{

    public void Test1(string inputVal)
    {
        // ruleid: AIK_csharp_CommandInjection
        Process.Start(inputVal);

        group.MapPost("/convert", async (string inputFile, string outputFormat) =>
        {
            var process = new Process
            {
                // ruleid: AIK_csharp_CommandInjection
                StartInfo = new ProcessStartInfo
                {
                    FileName = "/bin/bash",
                    Arguments = $"-c \"convert {inputFile} output.{outputFormat}\"",
                    RedirectStandardOutput = true,
                    UseShellExecute = false
                }
            };
            process.Start();
            var output = await process.StandardOutput.ReadToEndAsync();
            await process.WaitForExitAsync();
            return Results.Ok(new { output });
        });
    }

    public void Test7(string inputVal)
    {
        ProcessStartInfo pi = new ProcessStartInfo();
        pi.FileName = inputVal;
        // ruleid: AIK_csharp_CommandInjection
        Process.Start(pi);
    }

    public void ExecutePing(string host) // Command Injection
    {
// ruleid: AIK_csharp_CommandInjection
        System.Diagnostics.Process.Start("cmd.exe", "/c ping " + host);
    }

    public void Test9(string inputVal)
    {
        var file = new DirectoryInfo(inputVal);
        ProcessStartInfo pi = new ProcessStartInfo();
        // ok: AIK_csharp_CommandInjection
        pi.FileName = file.getFullPath();
        Process.Start(pi);
    }

    public void Test10(string inputVal)
    {
        ProcessStartInfo pi = new ProcessStartInfo();
        // ok: AIK_csharp_CommandInjection
        pi.FileName = Path.getFileName(inputVal);
        Process.Start(pi);
    }

    public void Test11(string inputVal)
    {
        var file = Path.getFileName(inputVal);
        ProcessStartInfo pi = new ProcessStartInfo();
        // ok: AIK_csharp_CommandInjection
        pi.FileName = file.getFullPath();
        Process.Start(pi);
    }

    public void Test12(string inputVal)
    {
        if (System.IO.File.Exists(inputVal))
            // ok: AIK_csharp_CommandInjection
            Process.Start(inputVal);
    }

    public void Test8(string inputVal)
    {
        ProcessStartInfo pi = new ProcessStartInfo();
        pi.Arguments = "dssgd" + inputVal;
        // ruleid: AIK_csharp_CommandInjection
        Process.Start(pi);
    }

    public void TestINT(int inputVal)
    {
        ProcessStartInfo pi = new ProcessStartInfo();
        pi.Arguments = inputVal;
        // ok: AIK_csharp_CommandInjection
        Process.Start(pi);
    }

    public void TestGuid(Guid inputVal)
    {
        ProcessStartInfo pi = new ProcessStartInfo();
        pi.Arguments = inputVal;
        // ok: AIK_csharp_CommandInjection
        Process.Start(pi);
    }

    public void Test2(string body)
    {
        // ok: AIK_csharp_CommandInjection
        Process.Start("body");
        int val = (int) body;
        // ok: AIK_csharp_CommandInjection
        Process.Start(val);
        int val2 = "tests";
        // ok: AIK_csharp_CommandInjection
        Process.Start(val2);
    }

    public void Test4(string body)
    {
        Process process = new Process();
        // ruleid: AIK_csharp_CommandInjection
        process.StartInfo.FileName = body;
        process.StartInfo.WindowStyle = ProcessWindowStyle.Maximized;
        process.Start();
        process.WaitForExit();
    }

    public void Test5(string body)
    {
        Process process = new Process();
        // ok: AIK_csharp_CommandInjection
        process.StartInfo.FileName = "body";
        process.StartInfo.WindowStyle = ProcessWindowStyle.Maximized;
        process.Start();
        process.WaitForExit();
    }

    public void Test6(string body)
    {
        Process process = new Process();
        // ruleid: AIK_csharp_CommandInjection
        process.StartInfo.Arguments = body;
        process.StartInfo.WindowStyle = ProcessWindowStyle.Maximized;
        process.Start();
        process.WaitForExit();
    }

    public static bool CallProcess(string what, string args)
    {
        var processStartInfo = new ProcessStartInfo
        {
            FileName = what,
            Arguments = args,
            RedirectStandardOutput = true,
            CreateNoWindow = true,
            UseShellExecute = false,
        };

        var process = new Process()
        {
            // ruleid: AIK_csharp_CommandInjection
            StartInfo = processStartInfo
        };
        process.Start();
    }

    private async Task ConnectToVpnUsingRasdial(string connectionName, string phonebookPath)
    {
        string rasdialCommand = $"rasdial \"{connectionName}\" /phonebook:\"{phonebookPath}\"";

        var startInfo = new ProcessStartInfo
        {
            FileName = "cmd.exe",
            Arguments = $"/c {rasdialCommand}",
        };

        // ruleid: AIK_csharp_CommandInjection
        using (var process = new Process { StartInfo = startInfo })
        {
            process.Start();
        }
    }

    public static bool CallProcess(string what, string args, string args2)
    {
        ProcessStartInfo processStartInfo = new ProcessStartInfo
        {
            FileName = what,
            Arguments = args,
            RedirectStandardOutput = true,
            CreateNoWindow = true,
            UseShellExecute = false,
        };

        Process process = new Process()
        {
            // ruleid: AIK_csharp_CommandInjection
            StartInfo = processStartInfo
        };
        process.Start();
    }

    private async Task test(string connectionName, string phonebookPath)
    {
        string rasdialCommand = $"rasdial \"{connectionName}\" /phonebook:\"{phonebookPath}\"";

        ProcessStartInfo startInfo = new ProcessStartInfo
        {
            FileName = "cmd.exe",
            Arguments = $"/c {rasdialCommand}",
        };

        // ruleid: AIK_csharp_CommandInjection
        using (Process process = new Process { StartInfo = startInfo })
        {
            process.Start();
        }
    }

    private int Execute(
        Executable exe,
        string arguments
    )
    {
        Process process = null;
        try
        {
            process = new Process {
                EnableRaisingEvents = true,
                // ruleid: AIK_csharp_CommandInjection
                StartInfo = new ProcessStartInfo {
                    FileName                = exe.ToString(),
                    Arguments               = arguments,
                }
            };
            // start the transcoding process
            process.Start();
        } catch (Exception e) {
        }
    }

    public static Task test2(string fileName, string arguments = null)
    {
        try
        {
            var process = new Process
            {
                // ruleid: AIK_csharp_CommandInjection
                StartInfo = { FileName = fileName, Arguments = arguments },
                EnableRaisingEvents = true
            };

            process.Start();
        } catch (Exception e) {
        }
    }

    public static bool Update(bool CheckOnly, string UpdaterPath, string UpdaterName, string ApplicationName, bool showUpdateDialog, string subFolder, string appPath)
    {
        subFolder = subFolder.Trim();
        try
        {
            Process UpdateProcess = new Process();
            // ok: AIK_csharp_CommandInjection
            UpdateProcess.StartInfo.FileName = Path.Combine(UpdaterPath, UpdaterName);
            UpdateProcess.StartInfo.WindowStyle = ProcessWindowStyle.Normal;

            if (CheckOnly)
            {
                // ruleid: AIK_csharp_CommandInjection
                UpdateProcess.StartInfo.Arguments = "CheckOnly Silent" + (subFolder.Length > 0 ? " /folder:" + subFolder : "") + (appPath.Length > 0 ? " /appPath:\"" + appPath + "\"" : "");
            }

            UpdateProcess.Start();
        } catch (Exception e) {
        }
    }
}

namespace VulnerableApp
{
    [ApiController]
    [Route("api/[controller]")]
    public class VulnerableDemoController : ControllerBase
    {

        [HttpGet("ping")]
        public IActionResult PingHost(string host)
        {
            // ruleid: AIK_csharp_CommandInjection
            Process.Start("cmd.exe", "/c ping " + host);
            return Ok();
        }
    }
}

class Program
{
    static void Main()
    {
        Console.WriteLine("Enter filename:");
        string userInput = Console.ReadLine();

            // ruleid: AIK_csharp_CommandInjection
        Process.Start(userInput);
        string userInput = HttpContext.Request.$QUERY["test"];

            // ruleid: AIK_csharp_CommandInjection
        Process.Start(userInput);
        string userInput = Clipboard.GetText();

            // ruleid: AIK_csharp_CommandInjection
        Process.Start(userInput);
        string userInput = Environment.GetCommandLineArgs();

            // ruleid: AIK_csharp_CommandInjection
        Process.Start(userInput);
        string userInput = textBox1.Text;

            // ruleid: AIK_csharp_CommandInjection
        Process.Start(userInput);
    }
}