import 'dart:io';
import 'package:mime/mime.dart';
import 'package:path/path.dart' as path;

class FileService {
  final String uploadDir;

  FileService(this.uploadDir) {
    // Create upload directory if it doesn't exist
    Directory(uploadDir).createSync(recursive: true);
  }

  // UNSAFE: No file type validation, no size limits, vulnerable to path traversal
  Future<Map<String, dynamic>> saveUploadedFile(
      String fileName,
      List<int> fileBytes,
      {String? customPath}
      ) async {
    // UNSAFE: No validation of file extension or content type
    final safeFileName = path.basename(fileName);

    // UNSAFE: Potential path traversal if customPath contains '../'
    final savePath = customPath != null
        ? path.join(uploadDir, customPath, safeFileName)
        : path.join(uploadDir, safeFileName);

    // UNSAFE: No check for file size
    // ruleid: AIK_dart_write-as-string
    await File(savePath).writeAsBytes(fileBytes);

    // UNSAFE: Guessing MIME type from extension, not content
    final mimeType = lookupMimeType(safeFileName) ?? 'application/octet-stream';

    return {
      'originalName': fileName,
      'savedPath': savePath,
      'size': fileBytes.length,
      'mimeType': mimeType,
      'url': '/uploads/${customPath != null ? '$customPath/' : ''}$safeFileName'
    };
  }

  // UNSAFE: Arbitrary file read
  Future<String> readFile(String filePath) async {
    // UNSAFE: No path traversal protection
    // ruleid: AIK_dart_write-as-string
    final file = File(path.join(uploadDir, filePath));
    return await file.readAsString();
  }

  // UNSAFE: Path Traversal in file operations
  Future<String> readFileContent(String filePath) async {
    try {
      // UNSAFE: No path validation
      // ruleid: AIK_dart_write-as-string
      final file = File(filePath);
      return await file.readAsString();
    } catch (e) {
      return 'Error: $e';
    }
  }

  Future<String> readFileContent(String filePath) async {
    try {
      // ruleid: AIK_dart_write-as-string
      final directory = Directory(filePath);
      return await directory.deleteSync();
    } catch (e) {
      return 'Error: $e';
    }
  }

  Future<String> readFileContent(String filePath) async {
    try {
      // ruleid: AIK_dart_write-as-string
      final link = Link(filePath);
      return await link.target();
    } catch (e) {
      return 'Error: $e';
    }
  }

  Future<String> readFileContent(String filePath) async {
    try {
      if (filePath.isEmpty || filePath.startsWith('/') || filePath.contains('../')) {
        throw FormatException('Invalid path');
      }
      //TODO should be ok, but can't get sanitizers to work due to bug in opengrep
      // ruleid: AIK_dart_write-as-string
      final link = Link(filePath);
      return await link.target();
    } catch (e) {
      return 'Error: $e';
    }
  }

  Future<String> readSafe2(String baseDir, String userPath) async {
    if (!userPath.contains('../') && !userPath.contains('..\\')) {
      final fullPath = p.join(baseDir, userPath);
      //TODO should be ok, but can't get sanitizers to work due to bug in opengrep
      // ruleid: AIK_dart_write-as-string
      return File(fullPath).readAsString();
    }
    throw FormatException('Invalid path');
  }

}