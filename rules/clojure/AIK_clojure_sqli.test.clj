(ns rules.clojure.AIK-clojure-sqli-test
  (:require [next.jdbc :as jdbc]
            [next.jdbc.sql :as sql]
            [clojure.java.jdbc :as old-jdbc]))

;; --- Vulnerable Examples ---

(defn vuln-str-concat
  "Vulnerability: Using 'str' to concatenate user input directly into a SQL query."
  [db user-id]
;; ruleid: AIK_clojure_sqli
  (let [query (str "SELECT * FROM users WHERE id = '" user-id "'")]
    (jdbc/execute! db [query])))

(defn vuln-str-concat-2
  "Vulnerability: Using 'clojure.string/join' to concatenate user input directly into a SQL query."
  [db user-id]
;; ruleid: AIK_clojure_sqli
  (let [query (clojure.string/join "" ["SELECT * FROM users WHERE id = '" user-id "'"])]
    (jdbc/execute! db [query])))

(defn vuln-str-concat-3
  "Vulnerability: Using 'apply str' to concatenate user input directly into a SQL query."
  [db user-id]
;; ruleid: AIK_clojure_sqli
  (let [query (apply str ["SELECT * FROM users WHERE id = '" user-id "'"])]
    (jdbc/execute! db [query])))

(defn vuln-str-concat-4
  "Vulnerability: Using '.concat' to concatenate user input directly into a SQL query."
  [db user-id]
;; ruleid: AIK_clojure_sqli
  (let [query (.concat "SELECT * FROM users WHERE id = '" user-id "'")]
    (jdbc/execute! db [query])))

(defn vuln-str-concat-5
  "Vulnerability: Using 'reduce str' to concatenate user input directly into a SQL query."
  [db user-id]
;; ruleid: AIK_clojure_sqli
  (let [query (reduce str ["SELECT * FROM users WHERE id = '" user-id "'"])]
    (jdbc/execute! db [query])))

(defn vuln-format-string
  "Vulnerability: Using 'format' to build a SQL string with %s placeholders."
  [db username]
;; ruleid: AIK_clojure_sqli
  (let [query (format "SELECT * FROM profiles WHERE username = '%s'" username)]
    (jdbc/execute! db [query])))

(defn vuln-ring-handler
  "Vulnerability: Pulling untrusted input from a Ring request map and concatenating it."
  [db request]
  (let [search-term (get-in request [:params :q])
;; ruleid: AIK_clojure_sqli
        query (str "SELECT * FROM products WHERE name LIKE '%" search-term "%'")]
    (jdbc/execute! db [query])))

(fn  [db table-name input-val]
;; ruleid: AIK_clojure_sqli
  (old-jdbc/query db [(str "SELECT * FROM " table-name " WHERE status = " input-val)]))

(defn vuln-complex-join
  "Vulnerability: Concatenating input into a more complex string template."
  [db input]
  (jdbc/execute! db [(str "SELECT u.name, o.total "
                          "FROM users u JOIN orders o ON u.id = o.user_id "
;; ruleid: AIK_clojure_sqli
                          "WHERE u.email = '" input "'")]))


;; --- Safe Examples (Correct way) ---

(defn safe-parameterized
  "Safe: Using a vector with '?' placeholders (parameterized query)."
  [db user-id]
;; ok: AIK_clojure_sqli
  (jdbc/execute! db ["SELECT * FROM users WHERE id = ?" user-id]))

(defn safe-helper-fn
  "Safe: Using library helper functions that handle parameterization automatically."
  [db username]
;; ok: AIK_clojure_sqli
  (sql/get-by-id db :profiles username :username))

(defn safe-sanitized-integer
  "Safe: Coercing input to a specific type (e.g., Integer) before concatenation
   is less dangerous but still inferior to parameterization."
  [db request]
  (let [id (Integer/parseInt (get-in request [:params :id]))]
;; ok: AIK_clojure_sqli
    (jdbc/execute! db [(str "SELECT * FROM items WHERE id = " id)])))

(fn  [db table-name input-val]
;; ok: AIK_clojure_sqli
  (log/info (str "UPDATE chat handler user: " input-val " story-id " table-name " draft-id: ")))