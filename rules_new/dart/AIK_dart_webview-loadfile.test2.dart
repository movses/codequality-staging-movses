
import 'package:webview_flutter/webview_flutter.dart';

class WebViewFlutterOnlyExample extends StatefulWidget {
  @override
  State<WebViewFlutterOnlyExample> createState() =>
      _WebViewFlutterOnlyExampleState();
}

class _WebViewFlutterOnlyExampleState extends State<WebViewFlutterOnlyExample> {
  late final WebViewController controller;

  @override
  void initState() {
    super.initState();
    // ruleid: AIK_dart_webview-loadfile
    controller = WebViewController().loadFile('assets/www/index.html');
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: WebViewWidget(controller: controller),
    );
  }
}

class WebViewLoadFileAwaitExample {
  Future<void> openLocalPage(WebViewController controller, String path) async {
    // ruleid: AIK_dart_webview-loadfile
    await controller.loadFile(path);
  }
}

class WebViewLoadFileCastExample {
  void openLocalPage(WebViewController controller) {
    // ruleid: AIK_dart_webview-loadfile
    (controller as AndroidWebViewController).loadFile('assets/www/index.html');
  }
}

class WebViewLoadFileMethodExample {
  void openLocalPage(WebViewController controller, String absoluteFilePath) {
    // ruleid: AIK_dart_webview-loadfile
    controller.loadFile(absoluteFilePath);
  }
}

class WebViewSafeAlternativesExample {
  void loadTrustedContent(WebViewController controller) {
    // ok: AIK_dart_webview-loadfile
    controller.loadFlutterAsset('assets/www/index.html');
    // ok: AIK_dart_webview-loadfile
    controller.loadHtmlString('<html><body>Hello</body></html>');
    // ok: AIK_dart_webview-loadfile
    controller.loadRequest(Uri.parse('https://example.com'));
  }

  Future<void> _onLoadLocalFileExample() async {
    final String pathToIndex = await _prepareLocalFile();
    // ruleid: AIK_dart_webview-loadfile
    await webViewController.loadFile(pathToIndex);
  }
}