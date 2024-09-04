import android.webkit.WebView

val webView: WebView = findViewById(R.id.webview)
// ruleid: AIK_kotlin_webview-file-access
webView.getSettings().setAllowFileAccess(true)
// ruleid: AIK_kotlin_webview-file-access
webView.getSettings().setAllowContentAccess(true)
// ok: AIK_kotlin_webview-file-access
webView.getSettings().setAllowFileAccess(false)
// ok: AIK_kotlin_webview-file-access
webView.getSettings().setAllowContentAccess(false)
// ruleid: AIK_kotlin_webview-file-access
webView.settings.allowFileAccess = true
// ruleid: AIK_kotlin_webview-file-access
webView.settings.allowContentAccess = true
// ok: AIK_kotlin_webview-file-access
webView.settings.allowFileAccess = false
// ok: AIK_kotlin_webview-file-access
webView.settings.allowContentAccess = false
// ruleid: AIK_kotlin_webview-file-access
allowFileAccess = true
// ruleid: AIK_kotlin_webview-file-access
allowContentAccess = true
// ok: AIK_kotlin_webview-file-access
allowFileAccess = false
// ok: AIK_kotlin_webview-file-access
allowContentAccess = false