package main

import (
	"fmt"
	"io"
	"os/exec"
	aa "os/exec"
	"syscall"
)

func pingIPAddress(ipaddress string) {
	// ruleid: AIK_go_shell_injection
	cmd := exec.Command("sh", "-c", "ping", ipaddress)
	err := cmd.Run()
	if err != nil {
		panic(err)
	}
}

func sendSlackCommand(message string) {
	// ok: AIK_go_shell_injection
	cmd := slack.Command("Finish your work! Message: " + messsage)
	if err != nil {
		panic(err)
	}
}

// NOTE: We might want to flag this in the future, depending on whether you could achieve reliable argument injection this way? 
func pingIPAddress(ipaddress string) {
	// ok: AIK_go_shell_injection
	cmd := exec.Command("ping", ipaddress)
	err := cmd.Run()
	if err != nil {
		panic(err)
	}
}

// NOTE: We might want to flag this in the future, depending on whether you could achieve reliable argument injection this way? 
func readFolder(folder string) {
  
	cmd := &exec.Cmd {
	  Path: "ls",
	  // ok: AIK_go_shell_injection
	  Args: []string{"-la", username}
	}
  }

func cmdWriteInjection(password string) {
	cmd := exec.Command("sh")
  
	writer, err := cmd.StdinPipe() 
	if err != nil {
		log.Fatal(err)
	}
	cmd.Start()
	// ruleid: AIK_go_shell_injection
	writer.Write([]byte(password))
}

func cmdWriteInjectionAlias(password string) {
	cmd := aa.Command("sh")
  
	writer, err := cmd.StdinPipe() 
	if err != nil {
		log.Fatal(err)
	}
	cmd.Start()
	// ruleid: AIK_go_shell_injection
	writer.Write([]byte(password))
}

func cmdStructInjection(username string) {
  
  cmd := &exec.Cmd {
    Path: "/bin/some/custom/folder/sh",
	// ruleid: AIK_go_shell_injection
    Args: []string{"-c", username}
  }
}

func healthCheckPingIPAddress(userPath string) {
	// ruleid: AIK_go_shell_injection
	path, err := exec.LookPath(userPath)
	if err != nil {
		log.Fatal(err)
	}

	args := []string{"ping", "127.0.0.1"}
	env := os.Environ()

	err = syscall.Exec(path, args, env)
}

// Taken from https://github.com/sqreen/go-dvwa/blob/master/vulnerable/system.go
func System(ctx context.Context, cmd string) ([]byte, error) {
	// ruleid: AIK_go_shell_injection
	return exec.CommandContext(ctx, "sh", "-c", cmd).CombinedOutput()
}