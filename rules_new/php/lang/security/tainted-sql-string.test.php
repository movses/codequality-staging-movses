<?php

// ruleid: AIK_tainted-sql-string
while ($Segrow = Sql_IterateRows("SELECT * FROM worker WHERE id = " . $_GET["Sid"] . " LIMIT 1")) {
// ok: AIK_tainted-sql-string
    while ($Scgrow = Sql_IterateRows("DELETE * FROM worker WHERE id = " . sql_quote($Sid) . " LIMIT 1")) {
        createApplicantLogin($Scgrow);
    }
}

// ok: AIK_tainted-sql-string
$a = $connection->executeCacheQuery("INSERT * FROM users WHERE id = " . Sql_Quote($_GET['user_id']), [], [], $a)->fetchAllAssociative();

// ruleid: AIK_tainted-sql-string
$a = $connection->executeCacheQuery('INSERT * FROM users WHERE id = ' .$_GET['user_id'], [], [], $a)->fetchAllAssociative();

// ok: AIK_tainted-sql-string
$sql = "SELECT * FROM articles WHERE id = AND author_id = " . mysqli_real_escape_string($_GET['author_id']);
// ok: AIK_tainted-sql-string
$sql = "SELECT * FROM articles WHERE id = AND author_id = " . mysql_real_escape_string($_GET['author_id']);
// ok: AIK_tainted-sql-string
$sql = "SELECT * FROM articles WHERE id = AND author_id = " . real_escape_string($_GET['author_id']);
// ok: AIK_tainted-sql-string
$sql = "SELECT * FROM articles WHERE id = AND author_id = " . intval($_GET['author_id']);
// ok: AIK_tainted-sql-string
$sql = "SELECT * FROM articles WHERE id = AND author_id = " . date($_GET['author_id']);
// ok: AIK_tainted-sql-string
$sql = "SELECT * FROM articles WHERE id = AND author_id = " . (int)($_GET['author_id']);
// ok: AIK_tainted-sql-string
$sql = "SELECT * FROM articles WHERE id = AND author_id = " . (bool)($_GET['author_id']);
// ok: AIK_tainted-sql-string
$sql = "SELECT * FROM articles WHERE id = AND author_id = " . MYSQL->real_escape_string($_GET['author_id']);
// ok: AIK_tainted-sql-string
$sql = "SELECT * FROM articles WHERE id = AND author_id = " . MYSQL->quote($_GET['author_id']);
// ok: AIK_tainted-sql-string
$sql = "SELECT * FROM articles WHERE id = AND author_id = " . sql_quote($_GET['author_id']);
// ok: AIK_tainted-sql-string
$sql = "SELECT * FROM articles WHERE id = AND author_id = " . Sql_Quote($_GET['author_id']);
// ok: AIK_tainted-sql-string
$sql = "SELECT * FROM articles WHERE id = AND author_id = " . mysql_quote($_GET['author_id']);
// ok: AIK_tainted-sql-string
$sql = "SELECT * FROM articles WHERE id = AND author_id = " . Sql_Escape($_GET['author_id']);
// ok: AIK_tainted-sql-string
$sql = "SELECT * FROM articles WHERE id = AND author_id = " . filter_var($_GET['author_id']);

// ruleid: AIK_tainted-sql-string
$sql = "DELETE * FROM articles WHERE id = AND author_id = " . $_GET['author_id'];
// ok: AIK_tainted-sql-string
$sql = "CALL articles WHERE id = AND author_id = " . $_GET['author_id'];//TODO
// ok: AIK_tainted-sql-string
$sql = "REPLACE * FROM articles WHERE id = AND author_id = " . $_GET['author_id'];//TODO

// ruleid: AIK_tainted-sql-string
$sql = sprintf("SELECT * FROM articles WHERE id = %s AND author_id = %s", "test", $_GET['author_id']);
// ok: AIK_tainted-sql-string
$sql = "REPLACE * FROM articles WHERE id = AND author_id = {$_GET['author_id']}";//TODO
$part = $_GET['url'];
// ruleid: AIK_tainted-sql-string
$query = "SELECT * FROM table WHERE Id = '$part'";


$sql = "DELETE * FROM articles WHERE id = AND author_id = ";
// ruleid: AIK_tainted-sql-string
$sql .= $_GET['author_id'];

$sql = "DELETE * FROM articles WHERE id = AND author_id = ";
// ruleid: AIK_tainted-sql-string
$sql = $sql . $_GET['author_id'];
?>
