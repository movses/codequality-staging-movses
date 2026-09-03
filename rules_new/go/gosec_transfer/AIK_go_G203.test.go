package main

import (
	"html/template"
	"os"
)

const tmpl = ""

func main() {
	t := template.Must(template.New("ex").Parse(tmpl))
	v := map[string]interface{}{
		"Title": "Test <b>World</b>",
		// ok: AIK_go_G203
		"Body": template.HTML("<script>alert(1)</script>"),
	}
	t.Execute(os.Stdout, v)
}

func main(a string) {
	t := template.Must(template.New("ex").Parse(tmpl))
	v := map[string]interface{}{
		"Title": "Test <b>World</b>",
		// ruleid: AIK_go_G203
		"Body": template.HTML(a),
	}
	t.Execute(os.Stdout, v)
}

func main(a string) {
	t := template.Must(template.New("ex").Parse(tmpl))
	v := map[string]interface{}{
		"Title": "Test <b>World</b>",
		// ruleid: AIK_go_G203
		"Body": template.JS(a),
	}
	t.Execute(os.Stdout, v)
}

func main(a string) {
	t := template.Must(template.New("ex").Parse(tmpl))
	v := map[string]interface{}{
		"Title": "Test <b>World</b>",
		// ruleid: AIK_go_G203
		"Body": template.URL(a),
	}
	t.Execute(os.Stdout, v)
}

func main(a string) {
	t := template.Must(template.New("ex").Parse(tmpl))
	v := map[string]interface{}{
		"Title": "Test <b>World</b>",
		// ruleid: AIK_go_G203
		"Body": template.CSS(a),
	}
	t.Execute(os.Stdout, v)
}

func main(a string) {
	t := template.Must(template.New("ex").Parse(tmpl))
	v := map[string]interface{}{
		"Title": "Test <b>World</b>",
		// ruleid: AIK_go_G203
		"Body": template.Srcset(a),
	}
	t.Execute(os.Stdout, v)
}

func main(a string) {
	t := template.Must(template.New("ex").Parse(tmpl))
	v := map[string]interface{}{
		"Title": "Test <b>World</b>",
		// ruleid: AIK_go_G203
		"Body": template.JSStr(a),
	}
	t.Execute(os.Stdout, v)
}

func main(a string) {
	t := template.Must(template.New("ex").Parse(tmpl))
	v := map[string]interface{}{
		"Title": "Test <b>World</b>",
		// ruleid: AIK_go_G203
		"Body": template.HTMLAttr(a),
	}
	t.Execute(os.Stdout, v)
}

func main(a string) {
	t := template.Must(template.New("ex").Parse(tmpl))
	v := map[string]interface{}{
		"Title": "Test <b>World</b>",
		// ok: AIK_go_G203
		"Body": template.URL(a), //#noopengrep
	}
	t.Execute(os.Stdout, v)
}
