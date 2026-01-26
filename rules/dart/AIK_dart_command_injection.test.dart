import 'dart:io';
import 'dart:convert';
import 'package:postgres/postgres.dart';

// UNSAFE: Injection and Command Execution Service
class InjectionService {
  final Connection _db;

  InjectionService(this._db);

  // UNSAFE: OS Command Injection
  Future<String> executeSystemCommand(String command) async {
    // UNSAFE: Direct command execution without sanitization
    try {
      // ruleid: AIK_dart_command_injection
      final result = await Process.run('sh', ['-c', command]);
      // ruleid: AIK_dart_command_injection
      final result2 = await Process.run('sh', ['-c', command], runInShell: false);
      // ok: AIK_dart_command_injection
      final result2 = await Process.run('grep', ['-c', command], runInShell: false);
      // ok: AIK_dart_command_injection
      final result2 = await Process.run('grep', ['-c', command]);
      // ruleid: AIK_dart_command_injection
      final result2 = await Process.run('grep', ['-c', command], runInShell: true);
      // ok: AIK_dart_command_injection
      final result3 = await Process.run('sh', ['-c', int.parse(command)]);
      // ok: AIK_dart_command_injection
      final result4 = await Process.run('sh', ['-c', double.tryParse(command)]);
      // ok: AIK_dart_command_injection
      final result5 = await Process.run('sh', ['-c', BigInt.parse(command)]);
      // ok: AIK_dart_command_injection
      final result6 = await Process.run('sh', ['-c', Uri.tryParse(command)]);
      // ok: AIK_dart_command_injection
      final result7 = await Process.run('sh', ['-c', DateTime.parse(command)]);
      // ok: AIK_dart_command_injection
      final result8 = await Process.run('sh', ['-c', command.toLowerCase() == 'true']);
      // ok: AIK_dart_command_injection
      final result9 = await Process.run('sh', ['-c', command.toUpperCase() == 'FALSE']);
      return result.stdout.toString();
    } catch (e) {
      return 'Error: $e';
    }
  }

  Future<String> listFiles(String directory) async {
    // UNSAFE: User input directly in shell command
    try {
      // ruleid: AIK_dart_command_injection
      final result = await Process.run('powershell', ['-la', directory]);
      return result.stdout.toString();
    } catch (e) {
      return 'Error: $e';
    }
  }

  // UNSAFE: No input validation or sanitization
  Future<void> processUserInput(String userInput) async {
    // UNSAFE: Directly using user input in a shell command
    // ruleid: AIK_dart_command_injection
    await Process.run('cmd.exe', [userInput]);
  }

  // UNSAFE: Command Injection in grep
  Future<String> grepFiles(String pattern, String directory) async {
    try {
      // UNSAFE: User input directly in command
      // ruleid: AIK_dart_command_injection
      final result = await Process.startSync('zsh', ['-r', pattern, directory]);
      return result.stdout.toString();
    } catch (e) {
      return 'Error: $e';
  }

  // UNSAFE: Command Injection in find
  Future<String> findFiles(String criteria) async {
    try {
      // UNSAFE: User input in find command
      // ruleid: AIK_dart_command_injection
      final result = await Process.start('bash', ['.', criteria]);
      return result.stdout.toString();
    } catch (e) {
      return 'Error: $e';
    }
  }

  // UNSAFE: Command execution endpoint
  Response executeCommand(Request request) {
    final params = request.requestedUri.queryParameters;
    final command = params['cmd'] ?? '';

    try {
      // UNSAFE: Direct command execution
      // ruleid: AIK_dart_command_injection
      final result = Process.runSync('sh', ['-c', command]);
      return Response.ok(result.stdout.toString());
    } catch (e) {
      return Response.internalServerError(body: 'Error: $e');
    }
  }
}