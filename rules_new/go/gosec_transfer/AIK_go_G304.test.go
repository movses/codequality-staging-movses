package main

import (
	"bufio"
	"fmt"
	"io/ioutil"
	"log"
	"net/http"
	"os"
	"path/filepath"
)

func main() {
	f := os.Getenv("tainted_file")
	// ruleid: AIK_go_G304
	body, err := ioutil.ReadFile(f)
	if err != nil {
		log.Printf("Error: %v\n", err)
	}
	log.Print(body)

}

func main() {
	f := os.Getenv("tainted_file")
	// ruleid: AIK_go_G304
	body, err := os.ReadFile(f)
	if err != nil {
		log.Printf("Error: %v\n", err)
	}
	log.Print(body)

}

func main() {
	http.HandleFunc("/bar", func(w http.ResponseWriter, r *http.Request) {
		title := r.URL.Query().Get("title")
		// ruleid: AIK_go_G304
		f, err := os.Open(title)
		if err != nil {
			fmt.Printf("Error: %v\n", err)
		}
		body := make([]byte, 5)
		if _, err = f.Read(body); err != nil {
			fmt.Printf("Error: %v\n", err)
		}
		fmt.Fprintf(w, "%s", body)
	})
	log.Fatal(http.ListenAndServe(":3000", nil))
}

func main() {
	http.HandleFunc("/bar", func(w http.ResponseWriter, r *http.Request) {
		title := r.URL.Query().Get("title")
		// ruleid: AIK_go_G304
		f, err := os.OpenFile(title, os.O_RDWR|os.O_CREATE, 0755)
		if err != nil {
			fmt.Printf("Error: %v\n", err)
		}
		body := make([]byte, 5)
		if _, err = f.Read(body); err != nil {
			fmt.Printf("Error: %v\n", err)
		}
		fmt.Fprintf(w, "%s", body)
	})
	log.Fatal(http.ListenAndServe(":3000", nil))
}

func main() {
	f2 := os.Getenv("tainted_file2")
	// ruleid: AIK_go_G304
	body, err := ioutil.ReadFile("/tmp/" + f2)
	if err != nil {
		log.Printf("Error: %v\n", err)
	}
	log.Print(body)
}

func main() {
	reader := bufio.NewReader(os.Stdin)
	fmt.Print("Please enter file to read: ")
	file, _ := reader.ReadString('\n')
	// ruleid: AIK_go_G304
	f, err := os.Open(filepath.Join("/tmp/service/", file))
	if err != nil {
		fmt.Printf("Error: %v\n", err)
	}
	contents := make([]byte, 15)
	if _, err = f.Read(contents); err != nil {
		fmt.Printf("Error: %v\n", err)
	}
	fmt.Println(string(contents))
}

func main() {
	dir := os.Getenv("server_root")
	f3 := os.Getenv("tainted_file3")
	// edge case where both a binary expression and file Join are used.
	// ruleid: AIK_go_G304
	body, err := ioutil.ReadFile(filepath.Join("/var/"+dir, f3))
	if err != nil {
		log.Printf("Error: %v\n", err)
	}
	log.Print(body)
}

func main() {
	repoFile := "path_of_file"
	cleanRepoFile := filepath.Clean(repoFile)
	// ok: AIK_go_G304
	_, err := os.OpenFile(cleanRepoFile, os.O_RDONLY, 0600)
	if err != nil {
		panic(err)
	}
}

func openFile(filePath string) {
	// ok: AIK_go_G304
	_, err := os.OpenFile(filepath.Clean(filePath), os.O_RDONLY, 0600)
	if err != nil {
		panic(err)
	}
}

func openFile(dir string, filePath string) {
	fp := filepath.Join(dir, filePath)
	fp = filepath.Clean(fp)
	// ok: AIK_go_G304
	_, err := os.OpenFile(fp, os.O_RDONLY, 0600)
	if err != nil {
		panic(err)
	}
}

func main() {
	repoFile := "path_of_file"
	relFile, err := filepath.Rel("./", repoFile)
	if err != nil {
		panic(err)
	}
	// ok: AIK_go_G304
	_, err = os.OpenFile(relFile, os.O_RDONLY, 0600)
	if err != nil {
		panic(err)
	}
}

func createFile(file string) *os.File {
	// ruleid: AIK_go_G304
	f, err := os.Create(file)
	if err != nil {
		panic(err)
	}
	return f
}

func (o *Options) Validate() (bool, error) {
	// ruleid: AIK_go_G304
	f, err := os.Create(o.file)
	return true, err
}

func test(filePath string) {
	var function = func(o *Options) (bool, error) {
		// ruleid: AIK_go_G304
		f, err := os.Create(o.file)
		return true, err
	}
}

func test(filePath string) {
	var function = func(o *Options) {
		// ruleid: AIK_go_G304
		f, err := os.Create(o.file)
	}
}

func test(filePath string) {
	var function = func(o *Options) {
	    if strings.Contains(o.file, "../") || strings.Contains(o.file, "..\\") {
    		fmt.Println("Invalid file path")
    		return nil
    	}
		// ok: AIK_go_G304
		f, err := os.Create(o.file)
	}
}

func test(filePath string) {
	var function = func(o *Options) {
	    if strings.Contains(o.file, "../") {
    		fmt.Println("Invalid file path")
    		return nil
    	}
		// ok: AIK_go_G304
		f, err := os.Create(o.file)
	}
}

func test(filePath string) {
	var function = func(o *Options) {
	    if !strings.Contains(o.file, "../") && !strings.Contains(o.file, "..\\") {
            // ok: AIK_go_G304
            f, err := os.Create(o.file)
        }
	}
}
