(ns com.opengrep.test
  (:require [clojure.java.shell :refer [sh]]
            [clojure.tools.logging :as log]
            [clojure.string :refer [trim]]
            [clojure.java.io :as io])
  (:use [clojure.string :only [replace-first split upper-case trim-newline join]]
         [clojure.java.shell :only [sh]]
         [clojure.tools.cli :only (cli)]))

(use '[clojure.java.shell :only [sh]])

(require '[clojure.java.shell :refer [sh]])

(def command "bash")
;; ok: AIK_clojure_command_injection
(println (:out (sh command "-c" "rsa" "-b" arg "-P" "" "-C" "" "-f" "echo 'test success'")))

(defn greetings [msg]
;; ruleid: AIK_clojure_command_injection
(println (:out (sh "/bin/bash" "-c" msg )))
;; ruleid: AIK_clojure_command_injection
(println (:out (sh "bash" "-c" msg )))
;; ruleid: AIK_clojure_command_injection
(println (:out (sh "sh" "-c" msg )))
;; ok: AIK_clojure_command_injection
(println (:out (sh "echo" "-c" msg ))))

(greetings "whoami && pwd")

(def key-path "/tmp/a1/")

(defn generate-rsa-key [{:keys [key-name]}]
  (let [key (str key-path key-name)
        command (str "openssl genrsa -out " key " 2048")]
;; ruleid: AIK_clojure_command_injection
    (sh "bash" "-c" command)))

(generate-rsa-key {:key-name "certificate"})


(defn fix_generate-rsa-key [{:keys [key-name]}]
  (let [key (str key-path key-name) ]
;; ok: AIK_clojure_command_injection
    (sh "openssl" "genrsa" "-out"  key " 2048")))

(defn command-sanitize [cmd]
  (-> cmd
      (clojure.string/replace #"" "")
;; ok: AIK_clojure_command_injection
      (sh "bash" "-c")))