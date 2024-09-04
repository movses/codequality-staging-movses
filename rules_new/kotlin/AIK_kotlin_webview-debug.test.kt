import android.webkit.WebView

// ruleid: AIK_kotlin_webview-debug
WebView.setWebContentsDebuggingEnabled(true)
// ruleid: AIK_kotlin_webview-debug
WebView.webContentsDebuggingEnabled = true

if (BuildConfig.BUILD_TYPE == "debug") {
    // ok: AIK_kotlin_webview-debug
    WebView.setWebContentsDebuggingEnabled(true)
}

if (BuildConfig.DEBUG) {
    // ok: AIK_kotlin_webview-debug
    WebView.setWebContentsDebuggingEnabled(true)
}