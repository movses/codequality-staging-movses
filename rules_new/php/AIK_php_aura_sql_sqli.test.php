<?php
use Aura\SqlQuery\QueryFactory;

$select = $queryFactory->newSelect();
$userInput = $_GET['bad'];
// ruleid: AIK_php_aura_sql_sqli
$select->cols(['*'])->from('users')->where("username = '$userInput'");
// ok: AIK_php_aura_sql_sqli
$select->cols(['*'])->from('users')->where("username = ", $userInput);

// ruleid: AIK_php_aura_sql_sqli
$select->cols(['id', 'name'])->from('users')->orderBy([$userInput]);

// ok: AIK_php_aura_sql_sqli
$select->cols(['id', 'name'])->from('users')->orderBy("NO PROBLEM");

$conditions = [];
if (!empty($_GET['role'])) {
    $conditions[] = "role = '{$_GET['role']}'"; // Unsafe!
}
if (!empty($_GET['status'])) {
    $conditions[] = "status = '{$_GET['status']}'"; // Unsafe!
}
$whereClause = implode(' AND ', $conditions);
// TODO bug in SEMGREP https://github.com/opengrep/opengrep/issues/95
// ok: AIK_php_aura_sql_sqli
$select = $queryFactory->newSelect()->cols(['*'])->from('users')->where($whereClause);

$select2 = $queryFactory->newSelect();
// ok: AIK_php_aura_sql_sqli
$select2->cols(['*'])->from('users')->where('username = :username');
$select2->bindValues(['username' => $userInput]);

$select3 = $queryFactory->newSelect()->cols(['*'])->from('users');
// ok: AIK_php_aura_sql_sqli
$select3->where('role = :role')->bindValues(['role' => $_GET['role']]);

class Photo extends AppModel
{
    private function insecureQuery($userInput) {
        // ruleid: AIK_php_aura_sql_sqli
        $select->cols(['*'])->from('users')->where("username = '$userInput'");
    }
    function insecureQuery(float $userInput) {
        // ok: AIK_php_aura_sql_sqli
        $select->cols(['*'])->from('users')->where("username = '$userInput'");
    }
}