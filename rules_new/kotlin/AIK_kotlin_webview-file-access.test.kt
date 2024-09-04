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
webView.settings.setAllowFileAccess = true
// ruleid: AIK_kotlin_webview-file-access
webView.settings.setAllowContentAccess = true
// ok: AIK_kotlin_webview-file-access
webView.settings.setAllowFileAccess = false
// ok: AIK_kotlin_webview-file-access
webView.settings.setAllowContentAccess = false
// ruleid: AIK_kotlin_webview-file-access
setAllowFileAccess = true
// ruleid: AIK_kotlin_webview-file-access
setAllowContentAccess = true
// ok: AIK_kotlin_webview-file-access
setAllowFileAccess = false
// ok: AIK_kotlin_webview-file-access
setAllowContentAccess = false