#include <iostream>
#include <sqlite3.h>

sqlite3* db;

// Unsafe function: vulnerable to SQL injection
void vulnerableLogin(const std::string& username, const std::string& password) {
    // ruleid: AIK_cpp_sqli
    std::string query = "SELECT * FROM users WHERE username = '" + username + "' AND password = '" + password + "';";
    // ruleid: AIK_cpp_sqli
    std::string query = "SELECT * FROM users WHERE username = '" + somethingElse + "' AND password = '" + password + "';";

    char* errMsg = nullptr;
    int rc = sqlite3_exec(db, query.c_str(), nullptr, nullptr, &errMsg);
}

// Safe alternative using prepared statements
void safeLogin(const std::string& username, const std::string& password) {
    // ok: AIK_cpp_sqli
    const char* query = "SELECT * FROM users WHERE username = ? AND password = ?";
    sqlite3_stmt* stmt;

    if (sqlite3_prepare_v2(db, query, -1, &stmt, nullptr) == SQLITE_OK) {
        sqlite3_bind_text(stmt, 1, username.c_str(), -1, SQLITE_STATIC);
        sqlite3_bind_text(stmt, 2, password.c_str(), -1, SQLITE_STATIC);

        if (sqlite3_step(stmt) == SQLITE_ROW) {
            std::cout << "Safe login successful!" << std::endl;
        } else {
            std::cout << "Invalid credentials." << std::endl;
        }

        sqlite3_finalize(stmt);
    } else {
        std::cerr << "Failed to prepare statement." << std::endl;
    }
}

void vulnerableLogin(const std::string& username, const std::string& password) {
    std::stringstream ss;
    // ok: AIK_cpp_sqli
    ss << "call to miopenCreateFusionPlan failed: " << username;
    // ruleid: AIK_cpp_sqli
    ss << "SELECT * FROM users WHERE username = '" << username<< "AND password";
    // ruleid: AIK_cpp_sqli
    ss << "SELECT * FROM users WHERE username = '" << somethingElse << username<< "AND password";
    // ok: AIK_cpp_sqli
    std::cout << "SELECT * FROM users WHERE username = '" << username<< "AND password";
    // ok: AIK_cpp_sqli
    LOG(FATAL) << "SELECT * FROM users WHERE username = '" << username<< "AND password";
    std::string query = "SELECT * FROM users WHERE username = '";
    // ruleid: AIK_cpp_sqli
    query += password;
    // ruleid: AIK_cpp_sqli
    query += somethingElse + password;
    // ruleid: AIK_cpp_sqli
    query += password + somethingElse;
    // ruleid: AIK_cpp_sqli
    query += somethingElse + password + somethingElse;
    std::string query2 = "SELECT * FROM users WHERE username = '" + somethingElse;
    // ruleid: AIK_cpp_sqli
    query2 += password;
    // ruleid: AIK_cpp_sqli
    query2 += somethingElse + password;
    // ruleid: AIK_cpp_sqli
    query2 += password + somethingElse;
    // ruleid: AIK_cpp_sqli
    query2 += somethingElse + password + somethingElse;
}

void vulnerableLogin(const std::string& username, const std::string& password) {
    std::string query = "SELECT * FROM users WHERE username = '";
    // ruleid: AIK_cpp_sqli
    query.append(password);
    // ruleid: AIK_cpp_sqli
    query.append(somethingElse + password);
    // ruleid: AIK_cpp_sqli
    query.append(password + somethingElse);
    // ruleid: AIK_cpp_sqli
    query.append(somethingElse + password + somethingElse);
    std::string query2 = "SELECT * FROM users WHERE username = '" + somethingElse;
    // ruleid: AIK_cpp_sqli
    query2.append(password);
    // ruleid: AIK_cpp_sqli
    query2.append(somethingElse + password);
    // ruleid: AIK_cpp_sqli
    query2.append(password + somethingElse);
    // ruleid: AIK_cpp_sqli
    query2.append(somethingElse + password + somethingElse);
}

void vulnerableLogin(const std::string& username, const std::string& password) {
    // ruleid: AIK_cpp_sqli
    std::string str = std::format("SELECT * FROM users WHERE username = {}", username);
    // ruleid: AIK_cpp_sqli
    std::string str = std::format("SELECT * FROM users WHERE username = {} AND {}", username, password);

    char buffer[50];
    // ruleid: AIK_cpp_sqli
    snprintf(buffer, sizeof(buffer), "SELECT * FROM users WHERE username =  %s %s", username, password);
    // ruleid: AIK_cpp_sqli
    snprintf(buffer, sizeof(buffer), "SELECT * FROM users WHERE username =  %s %s", username, somethingElse, " ", password);
}

void vulnerableLogin(int one, long two, bool three, long long four, double five, long double six, float seven, unsigned int eight, unsigned float nine, short ten) {
    // ok: AIK_cpp_sqli
    std::string query = "SELECT * FROM users WHERE username = '" + one;
    // ok: AIK_cpp_sqli
    std::string query = "SELECT * FROM users WHERE username = '" + two;
    // ok: AIK_cpp_sqli
    std::string query = "SELECT * FROM users WHERE username = '" + three;
    // ok: AIK_cpp_sqli
    std::string query = "SELECT * FROM users WHERE username = '" + four;
    // ok: AIK_cpp_sqli
    std::string query = "SELECT * FROM users WHERE username = '" + five;
    // ok: AIK_cpp_sqli
    std::string query = "SELECT * FROM users WHERE username = '" + six;
    // ok: AIK_cpp_sqli
    std::string query = "SELECT * FROM users WHERE username = '" + seven;
    // ok: AIK_cpp_sqli
    std::string query = "SELECT * FROM users WHERE username = '" + eight;
    // ok: AIK_cpp_sqli
    std::string query = "SELECT * FROM users WHERE username = '" + nine;
    // ok: AIK_cpp_sqli
    std::string query = "SELECT * FROM users WHERE username = '" + ten;
}

void vulnerableLogin(const std::string& username) {
    // ok: AIK_cpp_sqli
    std::string query = "SELECT * FROM users WHERE username = '" + std::stoi(username);
    // ok: AIK_cpp_sqli
    std::string query = "SELECT * FROM users WHERE username = '" + std::stol(username);
    // ok: AIK_cpp_sqli
    std::string query = "SELECT * FROM users WHERE username = '" + std::stoll(username);
    // ok: AIK_cpp_sqli
    std::string query = "SELECT * FROM users WHERE username = '" + std::stof(username);
    // ok: AIK_cpp_sqli
    std::string query = "SELECT * FROM users WHERE username = '" + std::stod(username);
    // ok: AIK_cpp_sqli
    std::string query = "SELECT * FROM users WHERE username = '" + std::stold(username);
    // ok: AIK_cpp_sqli
    std::string query = "SELECT * FROM users WHERE username = '" + TimeSpan.FromTicks(username);
    // ok: AIK_cpp_sqli
    std::string query = "SELECT * FROM users WHERE username = '" + username == "something";
    // ok: AIK_cpp_sqli
    std::string query = "SELECT * FROM users WHERE username = '" + "something" == username;
}
