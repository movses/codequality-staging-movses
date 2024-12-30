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