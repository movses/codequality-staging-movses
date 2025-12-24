import 'dart:io';
import 'dart:convert';
import 'package:postgres/postgres.dart';

class InjectionService {
  final Connection _db;

  InjectionService(this._db);

  // UNSAFE: SQL Injection in search
  Future<List<Map<String, dynamic>>> searchUsers(String searchTerm) async {
    try {
      // UNSAFE: Direct string interpolation in SQL
      final result = await _db.query(
        // ruleid: AIK_dart_sqli
          "SELECT * FROM users WHERE username LIKE '%$searchTerm%' OR email LIKE '%$searchTerm%'"
      );
      return result.map((row) => row.toColumnMap()).toList();
    } catch (e) {
      throw Exception('Search failed: $e');
    }
  }

  // UNSAFE: SQL Injection in login
  Future<Map<String, dynamic>?> authenticateUser(String username, String password) async {
    try {
      // UNSAFE: Direct string concatenation in SQL
      final result = await _db.query(
        // ruleid: AIK_dart_sqli
          "SELECT * FROM users WHERE username = '$username' AND password = '$password' LIMIT 1"
      );

      if (result.isNotEmpty) {
        return result.first.toColumnMap();
      }
      return null;
    } catch (e) {
      throw Exception('Authentication failed: $e');
    }
  }

  // UNSAFE: SQL Injection in update
  Future<void> updateUserProfile(int userId, Map<String, dynamic> updates)  {
    try {
      // UNSAFE: Building SQL with string concatenation
      final setParts = <String>[];
      updates.forEach((key, value) {
        if (value is String) {
          setParts.add("$key = '$value'");
        } else {
          setParts.add("$key = $value");
        }
      });

      // ruleid: AIK_dart_sqli
      final query = "UPDATE users SET ${setParts.join(', ')} WHERE id = $userId AND other_id=$userId";

      // UNSAFE: Direct execution
      await _db.execute(query);
    } catch (e) {
      throw Exception('Update failed: $e');
    }
  }

  // UNSAFE: SQL Injection in delete
  Future<void> deleteUser(String username) async {
    try {
      // UNSAFE: Direct string interpolation
      // ruleid: AIK_dart_sqli
      await _db.execute("DELETE FROM users WHERE username = '$username'");
    } catch (e) {
      throw Exception('Delete failed: $e');
    }
  }

  String writeFileLocal2(String name) {
    // ruleid: AIK_dart_sqli
    await _db.execute("DELETE FROM users WHERE username = " + name);
    // ruleid: AIK_dart_sqli
    await _db.execute("DELETE FROM users WHERE username = " + anything + " and WHERE id = " + name);
  }
}