<?php
use Aura\SqlQuery\QueryFactory;

$select = $queryFactory->newSelect();
$userInput = $_GET['bad']
// ruleid: AIK_php_aura_sql_sqli
$select->cols(['*'])->from('users')->where("username = '$userInput'");

// ruleid: AIK_php_aura_sql_sqli
$select->cols(['id', 'name'])->from('users')->orderBy([$userInput]);

$conditions = [];
if (!empty($_GET['role'])) {
    $conditions[] = "role = '{$_GET['role']}'"; // Unsafe!
}
if (!empty($_GET['status'])) {
    $conditions[] = "status = '{$_GET['status']}'"; // Unsafe!
}
$whereClause = implode(' AND ', $conditions);
// ruleid: AIK_php_aura_sql_sqli
$select = $queryFactory->newSelect()->cols(['*'])->from('users')->where($whereClause);

$select2 = $queryFactory->newSelect();
// ok: AIK_php_aura_sql_sqli
$select2->cols(['*'])->from('users')->where('username = :username');
$select2->bindValues(['username' => $userInput]);

$select3 = $queryFactory->newSelect()->cols(['*'])->from('users');
// ok: AIK_php_aura_sql_sqli
$select3->where('role = :role')->bindValues(['role' => $_GET['role']]);

function searchArticle($userInput) {
    $select4 = $queryFactory->newSelect();
    $userInput = $_GET['bad']
    // ruleid: AIK_php_aura_sql_sqli
    $select4->cols(['*'])->from('users')->where("username = " . $userInput);
}



function getRecentPaymentsForAccount(
    AccountId $accountId,
    int $limit
) : array {
    $select = $this->queryFactory->newSelect();

    // ok: AIK_php_aura_sql_sqli
    $select->cols([
        'billing_payment.*',
        'billing_account.payer_type',
        'billing_account.payer_id',
    ])
        ->from('billing_payment')
        ->join(
            'INNER',
            'billing_account',
            'billing_account.id = billing_payment.account_id'
        )
        ->where('account_id = ?', $accountId->toString())
        ->where('billing_payment.method != "onboarding"')
        ->limit($limit)
        ->orderBy(['datetime DESC']);
}