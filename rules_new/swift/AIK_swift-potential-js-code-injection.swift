import WebKit

func test() {
    let webview: WKWebView
    let remoteData = try String(contentsOf: URL(string: "http://example.com/evil.json")!)

    // ruleid: AIK_swift-potential-js-code-injection
    _ = try await webview.evaluateJavaScript("console.log(" + remoteData + ")")
}

func testVar() {
    var webview: WKWebView
    let remoteData = try String(contentsOf: URL(string: "http://example.com/evil.json")!)

    // ruleid: AIK_swift-potential-js-code-injection
    _ = try await webview.evaluateJavaScript("console.log(" + remoteData + ")")
}

func testInit() {
    let webview = WKWebView()
    let remoteData = try String(contentsOf: URL(string: "http://example.com/evil.json")!)

    // ruleid: AIK_swift-potential-js-code-injection
    _ = try await webview.evaluateJavaScript("console.log(" + remoteData + ")")
}

func testVarInit() {
    var webview = WKWebView()
    let remoteData = try String(contentsOf: URL(string: "http://example.com/evil.json")!)

    // ruleid: AIK_swift-potential-js-code-injection
    _ = try await webview.evaluateJavaScript("console.log(" + remoteData + ")")
    
    // ok: AIK_swift-potential-js-code-injection
    _ = try await webview.evaluateJavaScript("console.log('Hello world')")
}

func testGood() {
    let webview: WKWebView
    let remoteData = try String(contentsOf: URL(string: "http://example.com/evil.json")!)
    // ok: AIK_swift-potential-js-code-injection
    _ = try await webview.callAsyncJavaScript(
        "console.log(data)",
        arguments: ["data": remoteData], // GOOD
        contentWorld: .page
    )
}
