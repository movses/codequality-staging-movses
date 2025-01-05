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

   



 

    func shellWithUnixTask(_ args: String, scriptURL: String) -> String {
    // ruleid: AIK_swift-command-injection
        let unixTask = try NSUserUnixTask(url: scriptURL)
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

    

    func runTaskWithTaintedLaunchPath(withCommand command: String, arguments: [String]) -> TaskRunnerOutput {
        let task = Process()
    // ruleid: AIK_swift-command-injection
        task.launchPath = command
        task.arguments = ["-c", "echo Hello from RCE"]
        task.launch()
    }

  

    func runTaskWithTaintedStdr(withCommand command: String, arguments: [String]) -> TaskRunnerOutput {
        let task = Process()
        let stdIn = FileManager.default.urls(for: .applicationScriptsDirectorySTDIN, in: .userDomainMask)
        task.launchPath = "/usr/bin/"
        task.standardError = command
    // ok: AIK_swift-command-injection
        task.standardInput = fileHandle.readToEnd(stdIn)
       task.standardOutput = arguments.stdout

        task.arguments = ["-c", "echo Hello from RCE"]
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

import Commands
class CommandsLib {
    func LibCommandshell( my_int: Int) -> String {
    // ok: AIK_swift-command-injection
        let result = Commands.Task.run("bash -c ls \(my_int)")
    // ok: AIK_swift-command-injection
        let resultB = Commands.Task.run(["bash", "-c", my_int])
    // ok: AIK_swift-command-injection
        let result = Commands.Bash.run(args)
    }
}