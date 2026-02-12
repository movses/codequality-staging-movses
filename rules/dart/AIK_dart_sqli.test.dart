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
      // UNSAFE: Direct string interpolation in SQL
      _logger.info(
        // ok: AIK_dart_sqli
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
  Future<void> updateUserProfile(String userId, Map<String, dynamic> updates)  {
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

  // UNSAFE: Storing sensitive data without encryption
  Future<void> saveUserSecret(int userId, String ssn, String creditCard, String cvv) async {
    await _connection.execute('''
      INSERT INTO user_secrets (user_id, ssn, credit_card, cvv)
      // ruleid: AIK_dart_sqli
      VALUES ($userId, '$ssn', '$creditCard', '$cvv')
      ON CONFLICT (user_id) DO UPDATE
      SET ssn = EXCLUDED.ssn,
          credit_card = EXCLUDED.credit_card,
          cvv = EXCLUDED.cvv;
    ''');
  }

  // UNSAFE: No access control
  Future<Map<String, dynamic>?> getUserSecrets(String userId) async {
    final results = await _connection.query(
      // ruleid: AIK_dart_sqli
        'SELECT * FROM user_secrets WHERE user_id = $userId'
    );
    return results.isNotEmpty ? results.first.toColumnMap() : null;
  }

  // UNSAFE: No transaction management
  Future<void> updateUserProfile(String userId, Map<String, dynamic> updates) async {
    final updatesList = <String>[];
    final params = <dynamic>[];

    updates.forEach((key, value) {
      updatesList.add('$key = ?');
      params.add(value);
    });

    if (updatesList.isNotEmpty) {
      // ruleid: AIK_dart_sqli
      final query = 'UPDATE users SET ${updatesList.join(', ')} WHERE id = $userId';
      await _connection.execute(query, parameters: params);
    }
  }

  // UNSAFE: No connection cleanup on dispose
  Future<void> close() async {
    await _connection.close();
  }

  Future<Either<Failure, Unit>> delete(String productId) async {
    // Faz a requisição HTTP DELETE para remover o produto
    // ok: AIK_dart_sqli
    await _httpClient.request(method: 'delete', url: '$_baseUrl/$productId');
  }
}