package main

import (
	"golang.org/x/crypto/ssh"
)

func main() {
	// ruleid: AIK_go_G106
	_ = ssh.InsecureIgnoreHostKey()
}

func main() {
	// ok: AIK_go_G106
	_ = ssh.InsecureIgnoreHostKey() //#noopengrep
}
