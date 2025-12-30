(ns rules.clojure
  (:require [clojure.java.io :as io]
            [clojure.string :as str])
  (:import (java.io File)
           (java.nio.file Paths Path)))

;; --- Vulnerable Examples ---

(defn vuln-clojure-io-file
  "Vulnerability: Directly passing user input to clojure.java.io/file.
   Input like '../../etc/passwd' will escape the intended directory."
  [user-filename]
  (let [base-dir "user_uploads/"
  ;; ruleid: AIK_clojure_path_traversal
        target-file (io/file base-dir user-filename)]))

(defn vuln-clojure-io-file-2
  "Vulnerability: Directly passing user input to clojure.java.io/file.
   Input like '../../etc/passwd' will escape the intended directory."
  [user-filename]
  ;; ruleid: AIK_clojure_path_traversal
    (slurp user-filename))

(defn vuln-java-interop-constructor
  "Vulnerability: Using Java's File constructor with unsanitized string concatenation."
  [user-path]
  ;; ruleid: AIK_clojure_path_traversal
  (let [f (File. (str "/var/www/html/static/" user-path))]
    (.exists f)))

(defn vuln-nio-paths
  "Vulnerability: Using java.nio.file.Paths/get.
   NIO paths are equally susceptible to '..' sequences."
  [user-input]
  ;; ruleid: AIK_clojure_path_traversal
  (let [path (Paths/get "/storage/data" (into-array String [user-input]))]
    (io/copy (.toFile path) (io/file "/tmp/out"))))

(defn vuln-ring-handler
  "Vulnerability: Extracting a parameter from a Ring request and using it in a file path."
  [request]
  (let [filename (get-in request [:params "file"])]
    ;; ruleid: AIK_clojure_path_traversal
    (io/input-stream (str "resources/public/" filename))))


;; --- Safe Examples ---

(defn safe-sanitize-input
  "Safe: Explicitly removing path traversal characters or validating format."
  [user-filename]
  ;; Use a regex to allow only alphanumeric and dots, or strip '../'
  (let [clean-name (str/replace user-filename #"\.\.[/\\]" "")
    ;; ok: AIK_clojure_path_traversal
        target (io/file "uploads" clean-name)]
    (if (.exists target)
    ;; ok: AIK_clojure_path_traversal
      (slurp target)
      "File not found")))

(defn safe-get-name-only
  "Safe: Forcing the path to be a simple filename, ignoring any directory structure provided."
  [user-path]
  (let [filename (.getName (io/file user-path)) ; Returns only the last part of the path
        target (io/file "/safe/base/path" filename)]
    ;; ok: AIK_clojure_path_traversal
    (slurp target)))

(defn safe-canonical-check
  "Safe: Comparing the canonical path (resolved path) against the intended base directory."
  [user-input]
  (let [base-dir (.getCanonicalFile (io/file "/app/data/"))
      ;; ok: AIK_clojure_path_traversal
        target-file (.getCanonicalFile (io/file base-dir user-input))]
    ;; Check if the resolved file path still starts with the base directory
    (if (str/starts-with? (.getPath target-file) (.getPath base-dir))
      ;; ok: AIK_clojure_path_traversal
      (io/input-stream target-file)
      (throw (Exception. "Access Denied")))))

(defn safe-whitelist
  "Safe: Checking input against a hardcoded whitelist of allowed files."
  [report-type]
  (let [allowed #{"daily" "weekly" "monthly"}]
    (if (contains? allowed report-type)
      ;; ok: AIK_clojure_path_traversal
      (slurp (str "reports/" report-type ".json"))
      "Invalid report type")))