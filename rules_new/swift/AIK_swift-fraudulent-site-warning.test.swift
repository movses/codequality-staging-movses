let prefes = WKPreferences()
// ok: AIK_swift-fraudulent-site-warning
prefes.isFraudulentWebsiteWarningEnabled = true
let config = WKWebViewConfiguration()
config.defaultWebpagePreferences = prefes

WKWebView(frame: .zero, configuration: config)

let prefes2 = WKPreferences()
prefes2.isFraudulentWebsiteWarningEnabled = true
// ruleid: AIK_swift-fraudulent-site-warning
prefes2.isFraudulentWebsiteWarningEnabled = false
let config = WKWebViewConfiguration()
config.defaultWebpagePreferences = prefes2

WKWebView(frame: .zero, configuration: config)

let prefes3 = WKPreferences()
// ok: AIK_swift-fraudulent-site-warning
prefes3.isFraudulentWebsiteWarningEnabled = true
let config2 = WKWebViewConfiguration()
config2.defaultWebpagePreferences = prefes3
WKWebView(frame: .zero, configuration: config2)
