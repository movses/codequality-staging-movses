<?php
use Cake\Datasource\ConnectionManager;

class Photo extends AppModel
{

    function insecureQuery($userInput) {
        $sql = "SELECT * FROM photos WHERE user_id = $userInput";
        // ruleid: AIK_cakephp-sql-injection
        return $this->query($sql);
    }

    function secureQuery2($userInput) {
        $sql = "SELECT * FROM photos WHERE user_id = ?";
        // ok: AIK_cakephp-sql-injection
        return $this->execute($sql, [$userInput]);
    }

    function secureQuery3($userInput) {
        $sql = "SELECT * FROM photos WHERE user_id = ?";
        // ok: AIK_cakephp-sql-injection
        return $this->execute($sql, [$userInput]);
    }
}

class JustSomeRandomClass {
    private function insecureAgain($username) {
        $connection = ConnectionManager::get('default');

        // ruleid: AIK_cakephp-sql-injection
        $results = $connection->execute('SELECT * FROM articles WHERE title = ' + $username)->fetchAll('assoc');
    }
}

?>