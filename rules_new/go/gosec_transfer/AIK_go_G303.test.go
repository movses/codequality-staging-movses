package main

import (
	"fmt"
	"io/ioutil"
	"os"
	"path"
	"path/filepath"
)

func main() {
	// ruleid: AIK_go_G303
	err := ioutil.WriteFile("/tmp/demo2", []byte("This is some data"), 0644)
	if err != nil {
		fmt.Println("Error while writing!")
	}
	// ruleid: AIK_go_G303
	f, err := os.Create("/tmp/demo2")
	if err != nil {
		fmt.Println("Error while writing!")
	} else if err = f.Close(); err != nil {
		fmt.Println("Error while closing!")
	}
	// ruleid: AIK_go_G303
	err = os.WriteFile("/tmp/demo2", []byte("This is some data"), 0644)
	if err != nil {
		fmt.Println("Error while writing!")
	}
	// ruleid: AIK_go_G303
	err = os.WriteFile("/usr/tmp/demo2", []byte("This is some data"), 0644)
	if err != nil {
		fmt.Println("Error while writing!")
	}
	// ruleid: AIK_go_G303
	err = os.WriteFile("/tmp/"+"demo2", []byte("This is some data"), 0644)
	if err != nil {
		fmt.Println("Error while writing!")
	}
	// ruleid: AIK_go_G303
	err = os.WriteFile(os.TempDir()+"/demo2", []byte("This is some data"), 0644)
	if err != nil {
		fmt.Println("Error while writing!")
	}
	// ruleid: AIK_go_G303
	err = os.WriteFile(os.TempDir(), []byte("This is some data"), 0644)
	if err != nil {
		fmt.Println("Error while writing!")
	}
	// ruleid: AIK_go_G303
	err = os.WriteFile(path.Join("/var/tmp", "demo2"), []byte("This is some data"), 0644)
	if err != nil {
		fmt.Println("Error while writing!")
	}
	// ruleid: AIK_go_G303
	err = os.WriteFile(path.Join(os.TempDir(), "demo2"), []byte("This is some data"), 0644)
	if err != nil {
		fmt.Println("Error while writing!")
	}
	// ruleid: AIK_go_G303
	err = os.WriteFile(filepath.Join(os.TempDir(), "demo2"), []byte("This is some data"), 0644)
	if err != nil {
		fmt.Println("Error while writing!")
	}
	// ok: AIK_go_G303
	err = os.WriteFile(filepath.Join(os.TempDir(), "demo2"), []byte("This is some data"), 0644) //#noopengrep
	if err != nil {
		fmt.Println("Error while writing!")
	}

	// ok: AIK_go_G303
	err = os.WriteFile(os.CreateTemp(), []byte("This is some data"), 0644)
	if err != nil {
		fmt.Println("Error while writing!")
	}

	// ruleid: AIK_go_G303
	Openfile, _ := os.Create("/tmp/" + name + "-" + bson.NewObjectId().Hex())
}
