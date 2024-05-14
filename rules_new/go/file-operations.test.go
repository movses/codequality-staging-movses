// Some tests are from Gosec: https://github.com/securego/gosec/blob/417a44c73be12f54ac1732daaca952f3d3a0ba9d/testutils/g304_samples.go#L19
package main

import (
	"fmt"
	"io"
	alias "os" // File likely won't compile because of this, so you need to remove this alias if you actually want to build this.
	"os" // We need both so that we can ensure that we catch issues with aliases as well.
	"path/filepath"
)

// Unsafe function of openFile()
func openFile(filePath string) {
	fp := filepath.Join("/restricted/path/", filePath)
	// ruleid: AIK_go_file_operations
	_, err := os.OpenFile(fp, os.O_RDONLY, 0600)
	if err != nil {
		panic(err)
	}
}


// Wrong use/order of Clean and Join
func openFile(filePath string) {
	fp := filepath.Join("/restricted/path/", filePath)
	fp = filepath.Clean(fp)
	
	// ruleid: AIK_go_file_operations
	_, err := os.OpenFile(fp, os.O_RDONLY, 0600)
	if err != nil {
		panic(err)
	}
}

// Safe function of openFile()
func openFile(filePath string) {
	filePath = filepath.Clean(filePath)
	fp := filepath.Join("/restricted/path/", filePath)
	
	// ok: AIK_go_file_operations
	_, err := os.OpenFile(fp, os.O_RDONLY, 0600)
	if err != nil {
		panic(err)
	}
}

// unsafe function for createFile
func createFile(file string) *os.File {
	// ruleid: AIK_go_file_operations
	f, err := os.Create(file)
	if err != nil {
		panic(err)
	}
	return f
}

func withoutParameters() {
	repoFile := "path_of_file"
	relFile, err := filepath.Rel("./", repoFile)
	if err != nil {
		panic(err)
	}
	// ok: AIK_go_file_operations
	_, err = os.OpenFile(relFile, os.O_RDONLY, 0600)
	if err != nil {
		panic(err)
	}
}

func parameterToAliasOpenFile(name string) {
	// ruleid: AIK_go_file_operations
	_, err = alias.OpenFile(name, os.O_RDONLY, 0600)
	if err != nil {
		panic(err)
	}
}

func staticValueSafe() {
	// ok: AIK_go_file_operations
	s, err := os.Open("src")
	if err != nil {
		panic(err)
	}
	defer s.Close()
}

func differentAliasButSafe(message string) {
	// ok: AIK_go_file_operations
	s, err := slack.Open(message)
	if err != nil {
		panic(err)
	}
}