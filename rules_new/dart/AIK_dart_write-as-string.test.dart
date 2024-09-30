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

  String writeFileLocal(String name) {
    // ruleid: AIK_dart_write-as-string
    var file = new File(name);
    file.doSomethingRandom();
    return file.writeAsString(name)
  }

  String writeFileLocal2(String name) {
    // ruleid: ok
    var file = new File(name);
    file.doSomethingRandom();
    return file.writeAsString("name")
  }
}
