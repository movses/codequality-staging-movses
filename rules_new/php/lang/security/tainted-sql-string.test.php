<?php

// ruleid: AIK_tainted-sql-string
while ($Segrow = Sql_IterateRows("SELECT * FROM worker WHERE id = " . $_GET["Sid"] . " LIMIT 1")) {
// ok: AIK_tainted-sql-string
    while ($Scgrow = Sql_IterateRows("SELECT * FROM worker WHERE id = " . sql_quote($Sid) . " LIMIT 1")) {
        createApplicantLogin($Scgrow);
    }
}

// ok: AIK_tainted-sql-string
$a = $connection->executeCacheQuery("SELECT * FROM users WHERE id = " . Sql_Quote($_GET['user_id']), [], [], $a)->fetchAllAssociative();

// ruleid: AIK_tainted-sql-string
$a = $connection->executeCacheQuery('SELECT * FROM users WHERE id = ' .$_GET['user_id'], [], [], $a)->fetchAllAssociative();

// ok: AIK_tainted-sql-string
$sql = "SELECT * FROM articles WHERE id = ? AND author_id = " . Sql_Quote($_GET['author_id']);

// ruleid: AIK_tainted-sql-string
$sql = "SELECT * FROM articles WHERE id = ? AND author_id = " . $_GET['author_id'];

?>
