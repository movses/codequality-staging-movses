using System.Diagnostics;

public class Home
{

    public void Test1(string inputVal)
    {
        // ruleid: AIK_csharp_CommandInjection
        Process.Start(inputVal);
    }

    public void Test7(string inputVal)
    {
        ProcessStartInfo pi = new ProcessStartInfo();
        pi.FileName = inputVal;
        // ruleid: AIK_csharp_CommandInjection
        Process.Start(pi);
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
        process.StartInfo.FileName = "body";
        process.StartInfo.WindowStyle = ProcessWindowStyle.Maximized;
        // ok: AIK_csharp_CommandInjection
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
}

