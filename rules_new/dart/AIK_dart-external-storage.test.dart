import 'dart:io';
import 'package:path_provider/path_provider.dart';

Future<String> getExternalStorage() async {
    if (Platform.isAndroid) {
        // ruleid: AIK_dart-external-storage
        Directory? directory = await getExternalStorageDirectory();
        if (directory != null) {
            return directory.parent!.path;
        }
    }
    return '';
}