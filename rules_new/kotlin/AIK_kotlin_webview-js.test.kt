import android.webkit.WebView

val webView: WebView = findViewById(R.id.webview)
// ruleid: AIK_kotlin_webview-js
webView.getSettings().setJavaScriptEnabled(true)
// ruleid: AIK_kotlin_webview-js
webView.settings.javaScriptEnabled = true
with(webView.settings) {
    // ruleid: AIK_kotlin_webview-js
    javaScriptEnabled = true
}
// ok: AIK_kotlin_webview-js
webView.getSettings().setJavaScriptEnabled(false)