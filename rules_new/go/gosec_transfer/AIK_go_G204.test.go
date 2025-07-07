package main

import (
	"context"
	"fmt"
	"io"
	"log"
	"os"
	"os/exec"
	aa "os/exec"
	"syscall"
)

func pingIPAddress(ipaddress string) {
	// ruleid: AIK_go_G204
	cmd := exec.Command("sh", "-c", "ping", ipaddress)
	err := cmd.Run()
	if err != nil {
		panic(err)
	}
}

func sendSlackCommand(message string) {
	// ok: AIK_go_G204
	cmd := slack.Command("Finish your work! Message: " + messsage)
	if err != nil {
		panic(err)
	}
}

// NOTE: We might want to flag this in the future, depending on whether you could achieve reliable argument injection this way? 
func pingIPAddress(ipaddress string) {
	// ruleid: AIK_go_G204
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
	  // ruleid: AIK_go_G204
	  Args: []string{"-la", folder}
	}
  }

func cmdWriteInjection(password string) {
	cmd := exec.Command("sh")
  
	writer, err := cmd.StdinPipe() 
	if err != nil {
		log.Fatal(err)
	}
	cmd.Start()
	// ruleid: AIK_go_G204
	writer.Write([]byte(password))
}

func cmdWriteInjectionAlias(password string) {
	cmd := aa.Command("sh")
  
	writer, err := cmd.StdinPipe() 
	if err != nil {
		log.Fatal(err)
	}
	cmd.Start()
	// ruleid: AIK_go_G204
	writer.Write([]byte(password))
}

func cmdStructInjection(username string) {
  
  cmd := &exec.Cmd {
    Path: "/bin/some/custom/folder/sh",
	// ruleid: AIK_go_G204
    Args: []string{"-c", username}
  }
}

func healthCheckPingIPAddress(userPath string) {
	// ruleid: AIK_go_G204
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
	// ruleid: AIK_go_G204
	return exec.CommandContext(ctx, "sh", "-c", cmd).CombinedOutput()
}

func main() {
	// ok: AIK_go_G204
	err := exec.CommandContext(context.Background(), "git", "rev-parse", "--show-toplevel").Run()
	if err != nil {
		log.Fatal(err)
	}
	log.Printf("Command finished with error: %v", err)
}

func main() {
	// ruleid: AIK_go_G204
	err := exec.CommandContext(context.Background(), os.Args[0], "5").Run()
	if err != nil {
		log.Fatal(err)
	}
	log.Printf("Command finished with error: %v", err)
}

func main() {
	run := "sleep" + os.Getenv("SOMETHING")
	// ruleid: AIK_go_G204
	cmd := exec.Command(run, "5")
	err := cmd.Start()
	if err != nil {
		log.Fatal(err)
	}
	log.Printf("Waiting for command to finish...")
	err = cmd.Wait()
	log.Printf("Command finished with error: %v", err)
}

func RunCmd(command string) {
	// ruleid: AIK_go_G204
	cmd := exec.Command(command, "5")
	err := cmd.Start()
	if err != nil {
		log.Fatal(err)
	}
	log.Printf("Waiting for command to finish...")
	err = cmd.Wait()
}

func RunCmd(a string, c string) {
	// ruleid: AIK_go_G204
	cmd := exec.Command(c)
	err := cmd.Start()
	if err != nil {
		log.Fatal(err)
	}
	log.Printf("Waiting for command to finish...")
	err = cmd.Wait()

	// ruleid: AIK_go_G204
	cmd = exec.Command(a)
	err = cmd.Start()
	if err != nil {
		log.Fatal(err)
	}
	log.Printf("Waiting for command to finish...")
	err = cmd.Wait()
}

func main() {
	// ok: AIK_go_G204
	err := syscall.Exec("/bin/cat", []string{"/etc/passwd"}, nil)
	if err != nil {
		fmt.Printf("Error: %v\n", err)
	}
}

func RunCmd(command string) {
	// ruleid: AIK_go_G204
	_, err := syscall.ForkExec(command, []string{}, nil)
	if err != nil {
		fmt.Printf("Error: %v\n", err)
	}
}

func RunCmd(command string) {
	// ruleid: AIK_go_G204
	_, _, err := syscall.StartProcess(command, []string{}, nil)
	if err != nil {
		fmt.Printf("Error: %v\n", err)
	}
}

func main() {
	run := "sleep"
	// ok: AIK_go_G204
	cmd := exec.Command(run, "5")
	err := cmd.Start()
	if err != nil {
		log.Fatal(err)
	}
	log.Printf("Waiting for command to finish...")
	err = cmd.Wait()
	log.Printf("Command finished with error: %v", err)
}

func main() {
	// ruleid: AIK_go_G204
	err := exec.CommandContext(context.Background(), os.Args[0], "5").Run()
	if err != nil {
		log.Fatal(err)
	}
	log.Printf("Command finished with error: %v", err)
}

func main() {
	var run = "sleep" + os.Getenv("SOMETHING")
	// ruleid: AIK_go_G204
	cmd := exec.Command(run, "5")
	err := cmd.Start()
	if err != nil {
		log.Fatal(err)
	}
	log.Printf("Waiting for command to finish...")
	err = cmd.Wait()
	log.Printf("Command finished with error: %v", err)
}

func main() {
	engine := html.New("./views", ".html")
	app := fiber.New(fiber.Config{
		Views: engine,
	})

	app.Use(recover.New())

	app.Get("/", func(c *fiber.Ctx) error {
		//Rendering the templates
		return c.Render("index", fiber.Map{
			"Title": "Ping Your Servers",
		})
	})

	app.Post("/", func(c *fiber.Ctx) error {
		endpoint := c.FormValue("endpoint")
// ruleid: AIK_go_G204
		cmd := exec.Command("sh", "-c", "ping -c 2 "+endpoint)

		type error interface {
			Error() string
		}
		var finalOutput string
		//run the command
		if output, err := cmd.Output(); err != nil {
			finalOutput = err.Error()
		} else {
			finalOutput = string(output)
		}

		return c.Render("index", fiber.Map{
			"Title":  "Ping Your Servers",
			"Output": finalOutput,
		})
	})

	app.Listen("0.0.0.0:80")
}