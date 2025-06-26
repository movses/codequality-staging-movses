import 'dart:convert';
import 'package:flutter/material.dart';
import 'package:webview_flutter/webview_flutter.dart';

class HomePage extends StatefulWidget {
  const HomePage({Key? key}) : super(key: key);

  @override
  State<HomePage> createState() => _HomePageState();
}

class _HomePageState extends State<HomePage> {
  late final WebViewController _webViewController;
  List<String> _titles = [];

  @override
  void initState() {
    super.initState();
    // ruleid: AIK_dart_webview-use-of-js-channel
    _webViewController = WebViewController()
      ..setJavaScriptMode(JavaScriptMode.unrestricted)
      ..loadRequest(Uri.parse('https://example.com'))
      ..addJavaScriptChannel('ContentChannel',
          onMessageReceived: (JavaScriptMessage message) {
            final List<dynamic> data = jsonDecode(message.message);
            _updateTitles(data);
          })
      ..setNavigationDelegate(
        NavigationDelegate(
          onPageFinished: (url) {
            _injectJavaScript();
          },
        ),
      );
  }

  void _injectJavaScript() {
    _webViewController.runJavaScript('''
      const titles = [...document.querySelectorAll(".title")];
      const result = titles.map(item => item.textContent.trim());
      ContentChannel.postMessage(JSON.stringify(result));
    ''');
  }

  void _updateTitles(List<dynamic> data) {
    setState(() {
      _titles = data.cast<String>();
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: _titles.isEmpty
          ? const Center(child: CircularProgressIndicator())
          : ListView.builder(
              itemCount: _titles.length,
              itemBuilder: (context, index) {
                return ListTile(
                  title: Text(_titles[index]),
                );
              },
            ),
    );
  }
}
