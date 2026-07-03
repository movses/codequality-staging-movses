import 'package:flutter/cupertino.dart';
import 'package:flutter/foundation.dart';
import 'package:flutter/gestures.dart';
import 'package:flutter/material.dart';
import 'package:google_fonts/google_fonts.dart';
import 'package:hn_app/src/article.dart';
import 'package:hn_app/src/favorites.dart';
import 'package:hn_app/src/notifiers/hn_api.dart';
import 'package:hn_app/src/notifiers/prefs.dart';
import 'package:hn_app/src/pages/favorites.dart';
import 'package:hn_app/src/pages/settings.dart';
import 'package:hn_app/src/widgets/headline.dart';
import 'package:hn_app/src/widgets/hn_page.dart';
import 'package:hn_app/src/widgets/loading_info.dart';
import 'package:hn_app/src/widgets/search.dart';
import 'package:logging/logging.dart';
import 'package:provider/provider.dart';
import 'package:webview_flutter/webview_flutter.dart';

class Homepage extends StatefulWidget {
  const Homepage({super.key});

  @override
  State<Homepage> createState() => _HomepageState();
}

class _HomepageState extends State<Homepage> {
  late final WebViewController webC;

  @override
  void initState() {
    // ruleid: AIK_dart_webview-js-enabled
    webC = WebViewController()
      ..loadRequest(Uri.parse("https://habibahmad.my.id"))
      ..setJavaScriptMode(JavaScriptMode.unrestricted);
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: WebViewWidget(controller: webC),
    );
  }
}

class HackerNewsCommentPage extends StatelessWidget {
  final int id;

  HackerNewsCommentPage(this.id);

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text('Comments'),
      ),
      // ruleid: AIK_dart_webview-js-enabled
      body: WebView(
        initialUrl: 'https://news.ycombinator.com/item?id=$id',
        javascriptMode: JavascriptMode.unrestricted,
      ),
    );
  }
}

class ExWebView extends StatefulWidget {
  const ExWebView({Key? key}) : super(key: key);

  @override
  State<ExWebView> createState() => _ExWebViewState();
}

class _ExWebViewState extends State<ExWebView> {

  // ruleid: AIK_dart_webview-js-enabled
  var webViewController = WebViewController()
  ..setJavaScriptMode(JavaScriptMode.unrestricted)
  ..setBackgroundColor(Colors.lightGreen)
  ..setNavigationDelegate(
  NavigationDelegate( onProgress: (progress)=>print('onProgress'),
  ),
  )
  ..loadRequest(Uri.parse("https://.pub.dev"));

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Example of WebView'),
        backgroundColor: Colors.purpleAccent,
      ),
      body: Center(
        child: WebViewWidget(
          controller: webViewController,
        ),
      ),
    );
  }
}