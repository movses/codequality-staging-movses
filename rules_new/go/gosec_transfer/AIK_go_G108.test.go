package main

// ruleid: AIK_go_G108
import (
	"fmt"
	"log"
	"net/http"
	_ "net/http/pprof"
)

func main() {
	http.HandleFunc("/", func(w http.ResponseWriter, r *http.Request) {
		fmt.Fprintf(w, "Hello World!")
	})
	log.Fatal(http.ListenAndServe(":8080", nil))
}

// ok: AIK_go_G108
import (
"fmt/debug"
"log"
"net/http"
)

// ok: AIK_go_G108
import ( //#nosec
"fmt/debug"
"log"
"net/http/pprof"
)

// ok: AIK_go_G108
import (
"fmt"
"log"
"net/http"
)