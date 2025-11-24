package com.example.demo.controller

import org.springframework.beans.factory.annotation.Autowired
import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.PostMapping
import org.springframework.web.bind.annotation.ResponseBody
import org.springframework.web.bind.annotation.RequestBody
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController

import java.io.BufferedReader
import java.io.InputStreamReader

class CommandInjection {

  @GetMapping("/okTest1")
  fun okTest1(@RequestParam(name = "ipAddress") input: String) {
    val latlonCoords = input
    val rt = Runtime.getRuntime()
    // ok: AIK_kotlin_command_injection_runtime
    val exec = rt.exec(arrayOf(
        "path/to/latlon2utm.exe",
        latlonCoords
    ))
  }

// this test was the reason why the rule needed to be ported using labels
  @PostMapping("/test2")
  fun test2(@RequestBody input: String) {
    val stringBuilder = StringBuilder(100)
    stringBuilder.append(input)
    stringBuilder.append("test2")
    val rt = Runtime.getRuntime()
    // ruleid: AIK_kotlin_command_injection_runtime
    val exec = rt.exec(stringBuilder.toString())
  }

  @PostMapping("/test3")
  fun test3(@RequestBody input: String) {
    val test1 = "test"
    val comb = test1 + input
    val rt = Runtime.getRuntime()
    // ruleid: AIK_kotlin_command_injection_runtime
    val exec = rt.exec(comb)
  }

  @DeleteMapping("/test4/{input}")
  fun test4(@PathVariable input: String) {
    val test1 = "test"
    val comb = String.format("%s%s", test1, input)
    val rt = Runtime.getRuntime()
    // ruleid: AIK_kotlin_command_injection_runtime
    val exec = rt.exec(comb)
  }
}

class CommandExecutor {
    fun executeCommand(userInput: String) {
        val runtime = Runtime.getRuntime()
        // ruleid: AIK_kotlin_command_injection_runtime
        runtime.exec("ls " + userInput)
        // ruleid: AIK_kotlin_command_injection_runtime
        runtime.exec("/bin/sh -c ${userInput}")
        // ruleid: AIK_kotlin_command_injection_runtime
        runtime.exec(String.format("cat %s", userInput))
    }

    fun loadDynamicLibrary(libName: String) {
        val runtime = Runtime.getRuntime()
        // ruleid: AIK_kotlin_command_injection_runtime
        runtime.loadLibrary("lib" + libName)
        // ruleid: AIK_kotlin_command_injection_runtime
        runtime.loadLibrary("lib ${libName}")
        // ruleid: AIK_kotlin_command_injection_runtime
        runtime.loadLibrary(String.format("%s.dll", libName))
    }
}

class CommandExecutor {
    fun executeCommand(userInput: String) {
        val runtime = Runtime.getRuntime()
        // ok: AIK_kotlin_command_injection_runtime
        runtime.exec(arrayOf("ls", userInput))
        
        // ok: AIK_kotlin_command_injection_runtime
        ProcessBuilder("cat", userInput)
            .redirectError(ProcessBuilder.Redirect.INHERIT)
            .start()
    }

    fun loadDynamicLibrary() {
        val runtime = Runtime.getRuntime()
        // ok: AIK_kotlin_command_injection_runtime
        runtime.loadLibrary("mylib")
        
        // ok: AIK_kotlin_command_injection_runtime
        val allowedLibs = setOf("lib1", "lib2")
        if (libName in allowedLibs) {
            runtime.loadLibrary(libName)
        }
    }
}

class Cls {
    fun Cls(input: String) {
        val r: Runtime = Runtime.getRuntime()
        // ruleid: AIK_kotlin_command_injection_runtime
        r.exec("/bin/sh -c some_tool" + input)
    }

    fun test1(input: String) {
        val r: Runtime = Runtime.getRuntime()
        // ruleid: AIK_kotlin_command_injection_runtime
        r.loadLibrary(String.format("%s.dll", input))
    }

    fun test2(input: String) {
        val r: Runtime = Runtime.getRuntime()
        // ok: command-injection-formatted-runtime-call
        r.exec("echo 'blah'")
    }
}

@Controller
class ExampleController
{
    @GetMapping("/exec")
    fun exec(@RequestParam("command") command: String?) {
    // ruleid: AIK_kotlin_command_injection_runtime
        Runtime.getRuntime().exec(command)
    }
}