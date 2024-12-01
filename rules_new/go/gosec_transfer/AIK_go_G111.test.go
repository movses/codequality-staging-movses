package main

import (
	"fmt"
	"log"
	"net/http"
	"os"
)

func main() {
	// ruleid: AIK_go_G111
	http.Handle("/bad/", http.StripPrefix("/bad/", http.FileServer(http.Dir("/"))))
	http.HandleFunc("/", HelloServer)
	log.Fatal(http.ListenAndServe(":"+os.Getenv("PORT"), nil))
	// ruleid: AIK_go_G111
	http.Handle("/fs/", http.StripPrefix("/fs/", http.FileServer(http.Dir("/"))))
}
