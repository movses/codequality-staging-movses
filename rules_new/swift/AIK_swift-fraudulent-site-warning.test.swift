class UnitTestsPlaygroundCode {
    let prefs = WKPreferences()
    // ok: AIK_swift-fraudulent-site-warning
    prefs.isFraudulentWebsiteWarningEnabled  = true
    let config = WKWebViewConfiguration()
    config.defaultWebpagePreferences = prefs

    WKWebView(frame: .zero, configuration: config)

    let prefs2 = WKPreferences()
    prefs2.isFraudulentWebsiteWarningEnabled  = true
    // ruleid: AIK_swift-fraudulent-site-warning
    prefs2.isFraudulentWebsiteWarningEnabled  = false
    let config = WKWebViewConfiguration()
    config.defaultWebpagePreferences = prefs2

    WKWebView(frame: .zero, configuration: config)



    let prefs3 = WKPreferences()
    // ok: AIK_swift-fraudulent-site-warning
    prefs3.isFraudulentWebsiteWarningEnabled  = true
    let config2 = WKWebViewConfiguration()
    config2.defaultWebpagePreferences = prefs3
    WKWebView(frame: .zero, configuration: config2)
}