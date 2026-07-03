import 'package:flutter/material.dart';
import 'package:webview_flutter_android/webview_flutter_android.dart';

void main() {
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      home: WebViewExample(),
    );
  }
}

class WebViewExample extends StatefulWidget {
  @override
  _WebViewExampleState createState() => _WebViewExampleState();
}

class _WebViewExampleState extends State<WebViewExample> {
  late WebViewController _controller;

  @override
  void initState() {
    super.initState();

    // Enabling debugging for WebView (only in debug mode)
    WebView.platform = SurfaceAndroidWebView();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text('WebView with Debugging')),
      body: WebView(
        initialUrl: 'https://flutter.dev',
        javascriptMode: JavascriptMode.unrestricted,
        onWebViewCreated: (WebViewController webViewController) {
          _controller = webViewController;

          // Enable debugging (for Android WebView only)
          _controller.setJavaScriptMode(JavascriptMode.unrestricted);
          // ruleid: AIK_dart_webview-debug
          AndroidWebViewController.enableDebugging(true);
        },
      ),
    );
  }
}
class WebViewDebugAwaitExample {
  Future<void> enable() async {
    // ruleid: AIK_dart_webview-debug
    await AndroidWebViewController.enableDebugging(true);
  }
}

class WebViewDebugVariableExample {
  void enable() {
    final enabled = true;
    // ruleid: AIK_dart_webview-debug
    AndroidWebViewController.enableDebugging(enabled);
  }
}


class WebViewDebugIfDebugModeExample {
  void enable() {
    if (kDebugMode) {
      // ok: AIK_dart_webview-debug
      AndroidWebViewController.enableDebugging(true);
    }
  }
}

class WebViewDebugSafeExample {
  void disableOrGuardDebug() {
    // ok: AIK_dart_webview-debug
    AndroidWebViewController.enableDebugging(false);
    // ok: AIK_dart_webview-debug
    AndroidWebViewController.enableDebugging(kDebugMode);
  }
}
