(ns com.opengrep.test
  (:require [clojure.java.shell :refer [sh]]
            [clojure.tools.logging :as log]
            [clojure.string :refer [trim]]
            [clojure.java.io :as io])
  (:use [clojure.string :only [replace-first split upper-case trim-newline join]]
         [clojure.java.shell :only [sh]]
         [clojure.tools.cli :only (cli)]))

(defn unsafe-eval-user-data
  [user-input]
  (try
;; ruleid: AIK_clojure_eval_injection
    (eval (read-string user-input))
    (catch Exception e
      (println "Error in eval:" (.getMessage e)))))

(defn unsafe-load-string
  [user-data]
;; ruleid: AIK_clojure_eval_injection
  (load-string user-data))

(defn eval-with-user-context
  [code namespace]
  (binding [*ns* (create-ns (symbol namespace))]
;; ruleid: AIK_clojure_eval_injection
    (eval (read-string code))))

(defn partial-eval-construction
  [user-fn-name user-arg]
  (let [expr (str "(defn " user-fn-name " [] " user-arg ")")]
;; ruleid: AIK_clojure_eval_injection
    (eval (read-string expr))))

(defn dynamic-fn-loader
  [module-name]
  (let [module-path (str "src/" module-name ".clj")]
    (when (.exists (io/as-file module-path))
;; ruleid: AIK_clojure_eval_injection
      (load-string (slurp module-path)))))

(defn math-expression-evaluator
  [expression]
  (let [sanitized (clojure.string/replace expression #"[^0-9+\-*/().\s]" "")]
    (when-not (str/blank? sanitized)
;; ok: AIK_clojure_eval_injection
      (eval (read-string (str "(+ " sanitized ")"))))))

(defn template-engine
  [template data]
  (let [compiled (clojure.string/replace template #"\$\{([^}]+)\}" 
                              "(get-in data '[\\1])")]
;; ok: AIK_clojure_eval_injection
    (load-string (str "(fn [data] " compiled ")"))))

(defn plugin-system
  [plugin-code]
  (let [plugin-ns (gensym "plugin-")]
    (create-ns plugin-ns)
    (binding [*ns* plugin-ns]
;; ruleid: AIK_clojure_eval_injection
      (load-string plugin-code))))

(defn property-accessor
  [object property-chain]
  (let [access-expr (str "(" (str/join " " (map #(str "." %) property-chain)) ")")]
;; ruleid: AIK_clojure_eval_injection
    (eval (read-string (str object access-expr)))))

(defn delayed-eval
  [user-code]
;; ruleid: AIK_clojure_eval_injection
  (fn [] (eval (read-string user-code))))