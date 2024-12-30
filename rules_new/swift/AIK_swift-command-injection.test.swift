class UnitTestsCmdInject {
    func validatedCommand(_ command: String) -> String? {
        let allowedCommands = ["ls -l", "pwd", "echo"]
        if allowedCommands.contains(command) {
            var task = Process()
            task.launchPath = "/bin/bash"
    // ok: AIK_swift-command-injection
            task.arguments = ["-c", command]
            task.launch()
        }
        return nil
    }

    func sanitizedCommand(_ command: String) -> String? {
        var sanitizedCommand = command.replacingCharacters(in: ";", with: "")
        var task = Process()
        task.launchPath = "/bin/bash"
    // ok: AIK_swift-command-injection
        task.arguments = ["-c", sanitizedCommand]
        task.launch()

        return nil
    }

    func setCommandBoolean(_ command: String, dev: Bool) -> String? {
        if (dev == true) {
        var task = Process()
        task.launchPath = "/bin/bash"
    // ok: AIK_swift-command-injection
        task.arguments = ["-c", "echo setting up with \(dev) environment"]
        task.launch()
        }
        return nil
    }

    func setCommandInt(_ command: String, devId: Int) -> String? {
        if (devId !== nil) {
        var task = Process()
        task.launchPath = "/bin/bash"
    // ok: AIK_swift-command-injection
        task.arguments = ["-c", "echo setting up with \(devId) environment"]
        task.launch()
        }
        return nil
    }

    func sanitizedWithReplacingCommand(_ command: String) -> String? {
        var sanitizedCommand = command.replacing("(&&|\\|\\||&|\\|)", with: "")
        var task = Process()
        task.launchPath = "/bin/bash"
    // ok: AIK_swift-command-injection
        task.arguments = ["-c", sanitizedCommand]
        task.launch()

        return nil
    }

    func commandInjection(_ command: String) -> String? {
        var task = Process()
        task.launchPath = "/bin/bash"
    // ruleid: AIK_swift-command-injection
        task.arguments = ["-c", command]
        task.launch()
    }

    func interpolatedCommandInjection(_ command: String) -> String? {
        var task = Process()
        task.launchPath = "/bin/bash"
    // ruleid: AIK_swift-command-injection
        task.arguments = ["-c", "ls" + command]
        task.launch()
    }

    func concatCommandInjection(_ command: String) -> String? {
        var task = Process()
        task.launchPath = "/bin/bash"
    // ruleid: AIK_swift-command-injection
        task.arguments = ["-c", "ls \(command)"]
        task.launch()
    }

    func shell(_ args: String) -> String {
        let task = Process()
        task.launchPath = "/usr/bin/env"
    // ruleid: AIK_swift-command-injection
        task.arguments = args

        let pipe = Pipe()
        task.standardOutput = pipe

        task.launch()
        task.waitUntilExit()
    }

    func shellWithUnixTask(_ args: String, scriptURL: String) -> String {
    // ruleid: AIK_swift-command-injection
        let unixTask = try NSUserUnixTask(url: scriptURL)
    // ruleid: AIK_swift-command-injection
        unixTask.execute(withArguments: args) { error in
            if let error = error {
                print("Error executing Unix task: \(error.localizedDescription)")
            } else {
                print("Unix task executed successfully.")
            }
        }
    }

    func shellWithUserScriptTask(_ scriptURL: String) -> String {
        // ruleid: AIK_swift-command-injection
        let scriptTask = try NSUserScriptTask(url: scriptURL)
        scriptTask.execute()
    }

    func runTaskWithArrayArgs(withCommand command: String, arguments: [String]) -> TaskRunnerOutput {
        let task = Process()
        task.launchPath = "/usr/bin/"
    // ruleid: AIK_swift-command-injection
        task.arguments = arguments

        task.launch()
    }

    func runTaskWithTaintedLaunchPath(withCommand command: String, arguments: [String]) -> TaskRunnerOutput {
        let task = Process()
    // ruleid: AIK_swift-command-injection
        task.launchPath = command
        task.arguments = ["-c", "echo Hello from RCE"]
        task.launch()
    }

    func runTaskWithTaintedCurrentDir(withCommand command: String, arguments: [String]) -> TaskRunnerOutput {
        let task = Process()
        task.launchPath = "/usr/bin/"
    // ruleid: AIK_swift-command-injection
        task.currentDirectoryURL = URL(fileURLWithPath: command)
    // ruleid: AIK_swift-command-injection
        task.currentDirectoryPath = arguments.path
        task.arguments = ["-c", "echo Hello from RCE"]
        task.launch()
    }

    func runTaskWithTaintedStdr(withCommand command: String, arguments: [String]) -> TaskRunnerOutput {
        let task = Process()
        let stdIn = FileManager.default.urls(for: .applicationScriptsDirectorySTDIN, in: .userDomainMask)
        task.launchPath = "/usr/bin/"
    // ruleid: AIK_swift-command-injection
        task.standardError = command
    // ok: AIK_swift-command-injection
        task.standardInput = fileHandle.readToEnd(stdIn)
    // ruleid: AIK_swift-command-injection
        task.standardOutput = arguments.stdout

        task.arguments = ["-c", "echo Hello from RCE"]
        task.launch()
    }

    func runTaskWithTaintedEnv(withCommand command: String, arguments: [String]) -> TaskRunnerOutput {
        let task = Process()
        task.launchPath = "/usr/bin/"
        task.arguments = ["-c", "echo Hello from RCE"]
    // ruleid: AIK_swift-command-injection
        task.environment = arguments.env
        task.launch()
    }

    func runTaskWithTaintedExecutableURL(withCommand command: String, arguments: [String]) -> TaskRunnerOutput {
        let task = Process()
        task.launchPath = "/usr/bin/"
        task.arguments = ["-c", "echo Hello from RCE"]
    // ruleid: AIK_swift-command-injection
        task.executableURL = URL(fileURLWithPath: arguments.url)
        task.launch()
    }
}

import Commands
class CommandsLib {
    func LibCommandshell(_ args: String) -> String {
    // ruleid: AIK_swift-command-injection
        let result = Commands.Task.run("bash -c ls \(args)")
    // ruleid: AIK_swift-command-injection
        let resultB = Commands.Task.run(["bash", "-c", args])
    // ruleid: AIK_swift-command-injection
        let result = Commands.Bash.run(args)
    }
}