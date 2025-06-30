let prefes = WKWebpagePreferences()
// ruleid: AIK_swift-webview-allowing-js
prefes.allowsContentJavaScript = true
let config = WKWebViewConfiguration()
config.defaultWebpagePreferences = prefes

WKWebView(frame: .zero, configuration: config)

let prefes2 = WKWebpagePreferences()
// ok: AIK_swift-webview-allowing-js
prefes2.allowsContentJavaScript = false
let config = WKWebViewConfiguration()
config.defaultWebpagePreferences = prefes2

WKWebView(frame: .zero, configuration: config)


let preferences = WKPreferences()
// ruleid: AIK_swift-webview-allowing-js
preferences.javaScriptEnabled = true
preferences.javaScriptCanOpenWindowsAutomatically = false