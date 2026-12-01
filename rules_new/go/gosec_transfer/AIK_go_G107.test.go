package main

import (
	"bufio"
	"crypto/tls"
	"encoding/hex"
	"fmt"
	"io/ioutil"
	"net/http"
	"os"
)

func handlerIndexFmt(w http.ResponseWriter, r *http.Request) {
	tr := &http.Transport{
		TLSClientConfig: &tls.Config{InsecureSkipVerify: true},
	}

	client := &http.Client{Transport: tr}

	if r.Method == "POST" && r.URL.Path == "/api" {
		url := fmt.Sprintf("https://%v/api", r.URL.Query().Get("proxy"))

		// ruleid: AIK_go_G107
		resp, err := client.Post(url, "application/json", r.Body)

		if err != nil {
			w.WriteHeader(http.StatusInternalServerError)
			return
		}

		defer resp.Body.Close()

		if resp.StatusCode != 200 {
			w.WriteHeader(500)
			return
		}

		w.Write([]byte(fmt.Sprintf("{\"host\":\"%v\"}", r.URL.Query().Get("proxy"))))
		return
	} else {
		proxy := r.URL.Query()["proxy"]
		secure := r.URL.Query()["secure"]

		url := ""
		if secure {
			url = fmt.Sprintf("https://%s", proxy)
		} else {
			url = fmt.Sprintf("http://%q", proxy)
		}
		// ruleid: AIK_go_G107
		resp, err := client.Post(url, "application/json", r.Body)
	}
}

func handlerOtherFmt(w http.ResponseWriter, r *http.Request) {
	tr := &http.Transport{
		TLSClientConfig: &tls.Config{InsecureSkipVerify: true},
	}

	client := &http.Client{Transport: tr}

	if r.Method == "POST" && r.URL.Path == "/api" {
		url := fmt.Printf("https://%v/api", r.URL.Query().Get("proxy"))

		// ruleid: AIK_go_G107
		resp, err := client.Post(url, "application/json", r.Body)

		if err != nil {
			w.WriteHeader(http.StatusInternalServerError)
			return
		}

		defer resp.Body.Close()

		if resp.StatusCode != 200 {
			w.WriteHeader(500)
			return
		}

		w.Write([]byte(fmt.Sprintf("{\"host\":\"%v\"}", r.URL.Query().Get("proxy"))))
		return
	} else {
		proxy := r.URL.Query()["proxy"]
		secure := r.URL.Query()["secure"]

		url := ""
		if secure {
			url = fmt.Fprintf(w, "https://%s", proxy)
		} else {
			url = fmt.Fprintf(w, "http://%q", proxy)
		}
		// ruleid: AIK_go_G107
		resp, err := client.Post(url, "application/json", r.Body)
	}
}

func (o *Options) Validate() (bool, error) {
	client := &http.Client{Transport: tr}
	// ruleid: AIK_go_G107
	resp, err := client.Post(o.url, "application/json", o.FullChainCertPath)
	return true, err
}

func test(filePath string) {
	var function = func(o *Options) (bool, error) {
		client := &http.Client{Transport: tr}
		// ruleid: AIK_go_G107
		resp, err := client.Post(o.url, "application/json", o.FullChainCertPath)
		return true, err
	}
}

func test(filePath string) {
	var function = func(o *Options) {
		client := &http.Client{Transport: tr}
		// ruleid: AIK_go_G107
		resp, err := client.Post(o.url, "application/json", o.FullChainCertPath)
	}
}

func handlerOkFmt(w http.ResponseWriter, r *http.Request) {
	tr := &http.Transport{
		TLSClientConfig: &tls.Config{InsecureSkipVerify: true},
	}

	client := &http.Client{Transport: tr}

	if r.Method == "POST" && r.URL.Path == "/api" {
		url := fmt.Printf("https://example.com/%v", r.URL.Query().Get("proxy"))

		// ok: AIK_go_G107
		resp, err := client.Post(url, "application/json", r.Body)

		if err != nil {
			w.WriteHeader(http.StatusInternalServerError)
			return
		}

		defer resp.Body.Close()

		if resp.StatusCode != 200 {
			w.WriteHeader(500)
			return
		}

		w.Write([]byte(fmt.Sprintf("{\"host\":\"%v\"}", r.URL.Query().Get("proxy"))))
		return
	} else {
		proxy := r.URL.Query()["proxy"]
		secure := r.URL.Query()["secure"]

		url := ""
		if secure {
			url = fmt.Sprintf("https://example.com/%s", proxy)
		} else {
			url = fmt.Fprintf(w, "http://example.com%q", proxy)
		}
		// ok: AIK_go_G107
		resp, err := client.Post(url, "application/json", r.Body)
	}
}

func (s *server) handlerBadFmt(w http.ResponseWriter, r *http.Request) {
	urls, ok := r.URL.Query()["url"] // extract url from query params

	if !ok {
		http.Error(w, "url missing", 500)
		return
	}

	if len(urls) != 1 {
		http.Error(w, "url missing", 500)
		return
	}

	url := fmt.Sprintf("//%s/path", urls[0])

	// ruleid: AIK_go_G107
	resp, err := http.Get(url) // sink
	if err != nil {
		http.Error(w, err.Error(), 500)
		return
	}

	client := &http.Client{}

	// ruleid: AIK_go_G107
	req2, err := http.NewRequest("GET", url, nil)
	_, err2 := client.Do(req2)
	if err2 != nil {
		http.Error(w, err.Error(), 500)
		return
	}

	// ok: AIK_go_G107
	_, err3 := http.Get("https://semgrep.dev")
	if err3 != nil {
		http.Error(w, err.Error(), 500)
		return
	}

	url4 := fmt.Sprintf("ftps://%s/path/to/%s", "test", r.URL.Path)
	// ok: AIK_go_G107
	_, err4 := http.Get("https://semgrep.dev")
	if err3 != nil {
		http.Error(w, err.Error(), 500)
		return
	}

	defer resp.Body.Close()

	bytes, err := ioutil.ReadAll(resp.Body)
	if err != nil {
		http.Error(w, err.Error(), 500)
		return
	}

	// Write out the hexdump of the bytes as plaintext.
	w.Header().Set("Content-Type", "text/plain; charset=utf-8")
	fmt.Fprint(w, hex.Dump(bytes))
}

func handlerIndexAdd(w http.ResponseWriter, r *http.Request) {
	tr := &http.Transport{
		TLSClientConfig: &tls.Config{InsecureSkipVerify: true},
	}

	client := &http.Client{Transport: tr}

	if r.Method == "POST" && r.URL.Path == "/api" {
		url := "https://" + r.URL.Query().Get("proxy") + "/api"

		// ruleid: AIK_go_G107
		resp, err := client.Post(url, "application/json", r.Body)

		if err != nil {
			w.WriteHeader(http.StatusInternalServerError)
			return
		}

		defer resp.Body.Close()

		if resp.StatusCode != 200 {
			w.WriteHeader(500)
			return
		}

		w.Write([]byte(fmt.Sprintf("{\"host\":\"%v\"}", r.URL.Query().Get("proxy"))))
		return
	} else {
		proxy := r.URL.Query()["proxy"]
		secure := r.URL.Query()["secure"]

		url := ""
		if secure {
			url = "https://" + proxy
		} else {
			url = "http://" + proxy
		}
		// ruleid: AIK_go_G107
		resp, err := client.Post(url, "application/json", r.Body)
	}
}

func handlerOtherAdd(w http.ResponseWriter, r *http.Request) {
	tr := &http.Transport{
		TLSClientConfig: &tls.Config{InsecureSkipVerify: true},
	}

	client := &http.Client{Transport: tr}

	if r.Method == "POST" && r.URL.Path == "/api" {
		url := "https://" + r.URL.Query().Get("proxy") + "/api"

		// ruleid: AIK_go_G107
		resp, err := client.Post(url, "application/json", r.Body)

		if err != nil {
			w.WriteHeader(http.StatusInternalServerError)
			return
		}

		defer resp.Body.Close()

		if resp.StatusCode != 200 {
			w.WriteHeader(500)
			return
		}

		w.Write([]byte(fmt.Sprintf("{\"host\":\"%v\"}", r.URL.Query().Get("proxy"))))
		return
	} else {
		proxy := r.URL.Query()["proxy"]
		secure := r.URL.Query()["secure"]

		url := ""
		if secure {
			url = "https://example.com/" + proxy
		} else {
			url = "http://example.com/api/test/" + proxy
		}
		// ok: AIK_go_G107
		resp, err := client.Post(url, "application/json", r.Body)
	}
}

func handlerOkAdd(w http.ResponseWriter, r *http.Request) {
	tr := &http.Transport{
		TLSClientConfig: &tls.Config{InsecureSkipVerify: true},
	}

	client := &http.Client{Transport: tr}

	if r.Method == "POST" && r.URL.Path == "/api" {
		// ok: AIK_go_G107
		resp, err := client.Post("https://example.com/"+r.URL.Query().Get("proxy"), "application/json", r.Body)

		if err != nil {
			w.WriteHeader(http.StatusInternalServerError)
			return
		}

		defer resp.Body.Close()

		if resp.StatusCode != 200 {
			w.WriteHeader(500)
			return
		}

		w.Write([]byte(fmt.Sprintf("{\"host\":\"%v\"}", r.URL.Query().Get("proxy"))))
		return
	} else {
		proxy := r.URL.Query()["proxy"]
		secure := r.URL.Query()["secure"]

		url := ""
		if secure {
			url = "https://example.com/" + proxy
		} else {
			url = "http://example.com" + proxy
		}
		// ok: AIK_go_G107
		resp, err := client.Post(url, "application/json", r.Body)
	}
}

func (s *server) handlerBadAdd(w http.ResponseWriter, r *http.Request) {
	urls, ok := r.URL.Query()["url"] // extract url from query params

	if !ok {
		http.Error(w, "url missing", 500)
		return
	}

	if len(urls) != 1 {
		http.Error(w, "url missing", 500)
		return
	}

	url := urls[0]

	// ruleid: AIK_go_G107
	resp, err := http.Get(url) // sink
	if err != nil {
		http.Error(w, err.Error(), 500)
		return
	}

	client := &http.Client{}

	// ruleid: AIK_go_G107
	req2, err := http.NewRequest("GET", r.URL.Path, nil)
	_, err2 := client.Do(req2)
	if err2 != nil {
		http.Error(w, err.Error(), 500)
		return
	}

	// ruleid: AIK_go_G107
	req3, err := http.NewRequest(http.MethodGet, r.URL.Path, nil)
	_, err2 := client.Do(req2)
	if err2 != nil {
		http.Error(w, err.Error(), 500)
		return
	}

	// ok: AIK_go_G107
	_, err3 := http.Get("https://semgrep.dev")
	if err3 != nil {
		http.Error(w, err.Error(), 500)
		return
	}

	url4 := fmt.Sprintf("ftps://%s/path/to/%s", "test", r.URL.Path)
	// ok: AIK_go_G107
	_, err4 := http.Get("https://semgrep.dev")
	if err3 != nil {
		http.Error(w, err.Error(), 500)
		return
	}

	defer resp.Body.Close()

	bytes, err := ioutil.ReadAll(resp.Body)
	if err != nil {
		http.Error(w, err.Error(), 500)
		return
	}

	// Write out the hexdump of the bytes as plaintext.
	w.Header().Set("Content-Type", "text/plain; charset=utf-8")
	fmt.Fprint(w, hex.Dump(bytes))
}

func main() {
	http.HandleFunc("/", handlerIndex)
	http.HandleFunc("/other", handleOther)
	http.HandleFunc("/ok", handleOk)
	http.HandleFunc("/bad", handlerBad)
	http.ListenAndServe(":8888", nil)
}

func get(url string) {
	// ruleid: AIK_go_G107
	resp, err := http.Get(url)
	if err != nil {
		fmt.Println(err)
	}
	fmt.Println(resp.Status)
}

func get(url string) {
	// ok: AIK_go_G107
	resp, err := http.Get(url) //#noopengrep
	if err != nil {
		fmt.Println(err)
	}
	fmt.Println(resp.Status)
}

func get(url string) {
	// ok: AIK_go_G107
	resp, err := http.Get("https://www.google.be/" + url)
	if err != nil {
		fmt.Println(err)
	}
	fmt.Println(resp.Status)
}

func get(url string) {
	// ruleid: AIK_go_G107
	resp, err := http.Get("https://" + url)
	if err != nil {
		fmt.Println(err)
	}
	fmt.Println(resp.Status)
}

func main3() {
	url := "http://127.0.0.1"
	get(url)
}

func main2() {
	in := bufio.NewReader(os.Stdin)
	url, err := in.ReadString('\n')
	if err != nil {
		panic(err)
	}
	// ruleid: AIK_go_G107
	resp, err := http.Get(url)
	if err != nil {
		panic(err)
	}
	defer resp.Body.Close()
	body, err := ioutil.ReadAll(resp.Body)
	if err != nil {
		panic(err)
	}
	fmt.Printf("%s", body)
}

const url = "http://127.0.0.1"
func main5() {
	// ok: AIK_go_G107
	resp, err := http.Get(url)
	if err != nil {
		fmt.Println(err)
	}
	fmt.Println(resp.Status)
}

func main6() {
	var url string = "http://127.0.0.1"
	// ok: AIK_go_G107
	resp, err := http.Get(url)
	if err != nil {
		fmt.Println(err)
	}
	fmt.Println(resp.Status)
}

func main7() {
	url := "http://127.0.0.1"
	// ok: AIK_go_G107
	resp, err := http.Get(url)
	if err != nil {
		fmt.Println(err)
	}
	fmt.Println(resp.Status)
}

func main8() {
	url1 := "test"
	var url2 string = "http://127.0.0.1"
	url2 = url1
	// ok: AIK_go_G107
	resp, err := http.Get(url2)
	if err != nil {
		fmt.Println(err)
	}
	fmt.Println(resp.Status)
}

func getObject(client *http.Client, bucket string, name string, offset int64) (*http.Response, error) {
	// copied from google.golang.org/cloud/storage#NewReader :
	// to set the additional "Range" header
	u := &url.URL{
		Scheme: "https",
		Host:   "storage.googleapis.com",
		Path:   fmt.Sprintf("/%s/%s", bucket, name),
	}
	// ok: AIK_go_G107
	req, err := http.NewRequest("GET", u.String(), nil)
}

func startSession(client *http.Client, bucket string, name string) (uri string, err error) {
	u := &url.URL{
		Scheme:   "https",
		Host:     "www.googleapis.com",
		Path:     fmt.Sprintf("/upload/storage/v1/b/%v/o", bucket),
		RawQuery: fmt.Sprintf("uploadType=resumable&name=%v", name),
	}
	err = retry(func() error {
		// ok: AIK_go_G107
		req, err := http.NewRequest("POST", u.String(), nil)
	}
}
// Fixed hosts whose first label contains digits other than 0/1, a hyphen, or an IPv4 literal.
func fixedHostWithDigitsOrHyphen(id string) {
	// ok: AIK_go_G107
	http.Get("https://api2.example.com/items/" + id)

	// ok: AIK_go_G107
	http.Get("https://s3.amazonaws.com/bucket/" + id)

	// ok: AIK_go_G107
	http.Get("https://my-api.example.com/items/" + id)

	// ok: AIK_go_G107
	http.Get("http://127.0.0.1:8080/items/" + id)

	// ok: AIK_go_G107
	http.Get(fmt.Sprintf("https://api2.example.com/items/%s", id))

	// ruleid: AIK_go_G107
	http.Get("https://" + id)

	// ruleid: AIK_go_G107
	http.Get(fmt.Sprintf("https://%s/items", id))
}
