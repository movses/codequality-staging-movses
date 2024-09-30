
class _WebViewExampleState {

    // ruleid: AIK_dart_write-as-string
  String writeFileLocal(String name, String other) {
    File file = File("name");
    file.doSomethingRandom();
    return file.writeAsString(name);
  }

    // ok: AIK_dart_write-as-string
  String writeFileLocal2(String name) {
    File file = File(name);
    file.doSomethingRandom();
    return file.writeAsString("name");
  }
}