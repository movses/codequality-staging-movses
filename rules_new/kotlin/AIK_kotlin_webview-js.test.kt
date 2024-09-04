import android.webkit.WebView

val webView: WebView = findViewById(R.id.webview)
// ruleid: AIK_kotlin_webview-js
webView.getSettings().setJavaScriptEnabled(true)
// ok: AIK_kotlin_webview-js
webView.getSettings().setJavaScriptEnabled(false)