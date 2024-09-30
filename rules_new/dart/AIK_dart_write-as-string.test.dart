
class _WebViewExampleState {

  String writeFileLocal(String name) {
    // ruleid: AIK_dart_write-as-string
    File file = File("name");
    file.doSomethingRandom();
    return file.writeAsString(name);
  }

  String writeFileLocal2(String name) {
    // ok: AIK_dart_write-as-string
    File file = File(name);
    file.doSomethingRandom();
    return file.writeAsString("name");
  }
}