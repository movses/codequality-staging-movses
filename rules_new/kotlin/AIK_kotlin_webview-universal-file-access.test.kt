import android.webkit.WebView


class MyWebViewActivity : AppCompatActivity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
    

        // ruleid: AIK_kotlin_webview-file-access-universal
        webview.setAllowUniversalAccessFromFileURLs(true);

        // ruleid: AIK_kotlin_webview-file-access-universal
        webview.getSettings().setAllowUniversalAccessFromFileURLs(true)

        // Enable JavaScript
        val webSettings = webView.settings
        webSettings.javaScriptEnabled = true

        // Enable file access and universal access from file URLs
        webSettings.allowFileAccess = true
        webSettings.allowContentAccess = true
        // ruleid: AIK_kotlin_webview-file-access-universal
        webSettings.setAllowUniversalAccessFromFileURLs = true  // This enables universal access

        // Optional settings
        webSettings.domStorageEnabled = true
        webSettings.javaScriptCanOpenWindowsAutomatically = true

        // Set WebViewClient to handle redirects and links inside the WebView
        webView.webViewClient = object : WebViewClient() {
            override fun shouldOverrideUrlLoading(view: WebView?, request: WebResourceRequest?): Boolean {
                return false // Load the request inside the WebView
            }
        }

        // Set WebChromeClient to handle JavaScript dialogs, titles, etc.
        webView.webChromeClient = WebChromeClient()

        // Load a file URL (for example, a local HTML file)
        webView.loadUrl("file:///android_asset/index.html")
    }
}
