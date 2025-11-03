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
// ruleid: AIK_tainted-sql-string
$a = $connection->executeCacheQuery('WITH INSERT * FROM users WHERE id = ' .$_GET['user_id'], [], [], $a)->fetchAllAssociative();
// ok: AIK_tainted-sql-string
$a = $connection->executeCacheQuery('with balbalbla ' .$_GET['user_id'], [], [], $a)->fetchAllAssociative();


// ok: AIK_tainted-sql-string
$sql = "SELECT * FROM articles WHERE id = AND author_id = " . mysqli_real_escape_string($_GET['author_id']);
// ok: AIK_tainted-sql-string
$sql = "SELECT * FROM articles WHERE id = AND author_id = " . mysql_real_escape_string($_GET['author_id']);
// ok: AIK_tainted-sql-string
$sql = "SELECT * FROM articles WHERE id = AND author_id = " . real_escape_string($_GET['author_id']);
// ok: AIK_tainted-sql-string
$sql = "SELECT * FROM articles WHERE id = AND author_id = " . mysqli_real_escape_string($_GET['author_id']);
// ok: AIK_tainted-sql-string
$sql = "SELECT * FROM articles WHERE id = AND author_id = " . mysql_real_escape_string($_GET['author_id']);
// ok: AIK_tainted-sql-string
$sql = "SELECT * FROM articles WHERE id = AND author_id = " . db_real_null_escape_string($_GET['author_id']);
// ok: AIK_tainted-sql-string
$sql = "SELECT * FROM articles WHERE id = AND author_id = " . intval($_GET['author_id']);
// ok: AIK_tainted-sql-string
$sql = "SELECT * FROM articles WHERE id = AND author_id = " . date($_GET['author_id']);
// ok: AIK_tainted-sql-string
$sql = "SELECT * FROM articles WHERE id = AND author_id = " . hash($_GET['author_id']);
// ok: AIK_tainted-sql-string
$sql = "SELECT * FROM articles WHERE id = AND author_id = " . (int)($_GET['author_id']);
// ok: AIK_tainted-sql-string
$sql = "SELECT * FROM articles WHERE id = AND author_id = " . (bool)($_GET['author_id']);
// ok: AIK_tainted-sql-string
$sql = "SELECT * FROM articles WHERE id = AND author_id = " . (DateTime)($_GET['author_id']);
// ok: AIK_tainted-sql-string
$sql = "SELECT * FROM articles WHERE id = AND author_id = " . (DateTimeInterface)($_GET['author_id']);
// ok: AIK_tainted-sql-string
$sql = "SELECT * FROM articles WHERE id = AND author_id = " . (DateTimeImmutable)($_GET['author_id']);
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
// ok: AIK_tainted-sql-string
syslog("SELECT * FROM articles WHERE id = AND author_id = " . $_GET['author_id']);
// ok: AIK_tainted-sql-string
error_log("SELECT * FROM articles WHERE id = AND author_id = " . $_GET['author_id']);
$log = new Logger('app');
// ok: AIK_tainted-sql-string
$log->warning("SELECT * FROM articles WHERE id = AND author_id = " . $_GET['author_id']);
// ok: AIK_tainted-sql-string
$log->error("SELECT * FROM articles WHERE id = AND author_id = " . $_GET['author_id']);
Logger::configure('config.xml');
$log2 = Logger::getLogger("main");
// ok: AIK_tainted-sql-string
$log2->info("SELECT * FROM articles WHERE id = AND author_id = " . $_GET['author_id']);
// ok: AIK_tainted-sql-string
$sql = "SELECT * FROM articles WHERE id = AND author_id = " . new DateTime($_GET['author_id']);
// ok: AIK_tainted-sql-string
$sql = "SELECT * FROM articles WHERE id = AND author_id = " . DateTime::createFromFormat("YYYY", $_GET['author_id']);
// ok: AIK_tainted-sql-string
$sql = "SELECT * FROM articles WHERE id = AND author_id = " . date_create($_GET['author_id']);
// ok: AIK_tainted-sql-string
$sql = "SELECT * FROM articles WHERE id = AND author_id = " . floatval($_GET['author_id']);
// ok: AIK_tainted-sql-string
$sql = "SELECT * FROM articles WHERE id = AND author_id = " . (double)$_GET['author_id'];

// ruleid: AIK_tainted-sql-string
$sql = "DELETE * FROM articles WHERE id = AND author_id = " . $_GET['author_id'];
// ruleid: AIK_tainted-sql-string
$sql = "CALL articles WHERE id = AND author_id = " . $_GET['author_id'];
// ruleid: AIK_tainted-sql-string
$sql = "REPLACE INTO articles WHERE id = AND author_id = " . $_GET['author_id'];

// ruleid: AIK_tainted-sql-string
$sql = sprintf("SELECT * FROM articles WHERE id = %s AND author_id = %s", "test", $_GET['author_id']);
// ruleid: AIK_tainted-sql-string
$sql = "REPLACE INTO articles WHERE id = AND author_id = {$_GET['author_id']}";
$part = $_GET['url'];
// ruleid: AIK_tainted-sql-string
$query = "SELECT * FROM table WHERE Id = '$part'";


$sql = "DELETE * FROM articles WHERE id = AND author_id = ";
// ruleid: AIK_tainted-sql-string
$sql .= $_GET['author_id'];

$sql = "DELETE * FROM articles WHERE id = AND author_id = ";
// ruleid: AIK_tainted-sql-string
$sql = $sql . $_GET['author_id'];

class Photo extends AppModel
{
    function insecureQuery(int $userInput) {
        // ok: AIK_tainted-sql-string
        $sql = "SELECT * FROM photos WHERE user_id = $userInput";
    }
    function insecureQuery1(float $userInput) {
        // ok: AIK_tainted-sql-string
        $sql = "SELECT * FROM photos WHERE user_id = $userInput";
    }
    function insecureQuery2(double $userInput) {
        // ok: AIK_tainted-sql-string
        $sql = "SELECT * FROM photos WHERE user_id = $userInput";
    }
    function insecureQuery3(bool $userInput) {
        // ok: AIK_tainted-sql-string
        $sql = "SELECT * FROM photos WHERE user_id = $userInput";
    }
    function insecureQuery4(DateTime $userInput) {
        // ok: AIK_tainted-sql-string
        $sql = "SELECT * FROM photos WHERE user_id = $userInput";
    }
    function insecureQuery5(DateTimeImmutable $userInput) {
        // ok: AIK_tainted-sql-string
        $sql = "SELECT * FROM photos WHERE user_id = $userInput";
    }
    function insecureQuery6(DateTimeInterface $userInput) {
        // ok: AIK_tainted-sql-string
        $sql = "SELECT * FROM photos WHERE user_id = $userInput";
    }

    function insecureQuery7($userInput) {
        // ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM photos WHERE user_id = $userInput";
        $this->query($sql);


        // ruleid: AIK_tainted-sql-string
        while ($Segrow = Sql_IterateRows("SELECT * FROM worker WHERE id = " . $_POST["Sid"] . " LIMIT 1")) {
        // ok: AIK_tainted-sql-string
            while ($Scgrow = Sql_IterateRows("SELECT * FROM worker WHERE id = " . sql_quote($Sid) . " LIMIT 1")) {
                createApplicantLogin($Scgrow);
            }
        }
        // ok: AIK_tainted-sql-string
        $sql = sprintf("DELETE FROM worksheet_employees where worksheet_id = '%s' and id ='%s '; ", $worksheet->id, db_real_escape_string($_POST['planning_id']));

        // ok: AIK_tainted-sql-string
        $a = $connection->executeCacheQuery("SELECT * FROM users WHERE id = " . Sql_Quote($_REQUEST['user_id']), [], [], $a)->fetchAllAssociative();

        // ruleid: AIK_tainted-sql-string
        $a = $connection->executeCacheQuery('SELECT * FROM users WHERE id = ' .$$_COOKIE['user_id'], [], [], $a)->fetchAllAssociative();

        // ok: AIK_tainted-sql-string
        $sql = "SELECT * FROM articles WHERE id = AND author_id = " . Sql_Quote($_POST['author_id']);

        // ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM articles WHERE id = AND author_id = " . $argv["Sid"];

        // ok: AIK_tainted-sql-string
        $sql = "SELECT * FROM articles WHERE id = AND author_id = " . count($argv["Sid"]);
        // ok: AIK_tainted-sql-string
        $sql = "SELECT * FROM articles WHERE id = AND author_id = " . $argv["Sid"]->count();
        // ok: AIK_tainted-sql-string
        $sql = "SELECT * FROM articles WHERE id = AND author_id = " . $argv["Sid"]->timestamp;
        // ok: AIK_tainted-sql-string
        $sql = "SELECT * FROM articles WHERE id = AND author_id = " . SqlUtil::escape($argv["Sid"]);
        // ok: AIK_tainted-sql-string
        $sql = "SELECT * FROM articles WHERE id = AND author_id = " . md5($argv["Sid"]);
        // ok: AIK_tainted-sql-string
        $sql = "SELECT * FROM articles WHERE id = AND author_id = " . mysqli_real_escape_string($_POST['author_id']);
        // ok: AIK_tainted-sql-string
        $sql = "SELECT * FROM articles WHERE id = AND author_id = " . mysql_real_escape_string($_POST['author_id']);
        // ok: AIK_tainted-sql-string
        $sql = "SELECT * FROM articles WHERE id = AND author_id = " . real_escape_string($_POST['author_id']);
        // ok: AIK_tainted-sql-string
        $sql = "SELECT * FROM articles WHERE id = AND author_id = " . db_escape_array($_POST['author_id']);
        // ok: AIK_tainted-sql-string
        $sql = "SELECT * FROM articles WHERE id = AND author_id = " . array_map('woa_real_escape_string', $_POST['author_id']);
        // ok: AIK_tainted-sql-string
        $sql = "SELECT * FROM articles WHERE id = AND author_id = " . intval($_POST['author_id']);
        // ok: AIK_tainted-sql-string
        $sql = "SELECT * FROM articles WHERE id = AND author_id = " . date($_POST['author_id']);
        // ok: AIK_tainted-sql-string
        $sql = "SELECT * FROM articles WHERE id = AND author_id = " . (int)($_POST['author_id']);
        // ok: AIK_tainted-sql-string
        $sql = "SELECT * FROM articles WHERE id = AND author_id = " . (bool)($_POST['author_id']);
        // ok: AIK_tainted-sql-string
        $sql = "SELECT * FROM articles WHERE id = AND author_id = " . MYSQL->real_escape_string($_POST['author_id']);
        // ok: AIK_tainted-sql-string
        $sql = "SELECT * FROM articles WHERE id = AND author_id = " . MYSQL->quote($_POST['author_id']);
        // ok: AIK_tainted-sql-string
        $sql = "SELECT * FROM articles WHERE id = AND author_id = " . sql_quote($_POST['author_id']);
        // ok: AIK_tainted-sql-string
        $sql = "SELECT * FROM articles WHERE id = AND author_id = " . Sql_Quote($_POST['author_id']);
        // ok: AIK_tainted-sql-string
        $sql = "SELECT * FROM articles WHERE id = AND author_id = " . mysql_quote($_POST['author_id']);
        // ok: AIK_tainted-sql-string
        $sql = "SELECT * FROM articles WHERE id = AND author_id = " . Sql_Escape($_POST['author_id']);
        // ok: AIK_tainted-sql-string
        $sql = "SELECT * FROM articles WHERE id = AND author_id = " . $this->sqlDelegator->Sql_Escape($_POST['author_id']);
        // ok: AIK_tainted-sql-string
        $sql = "SELECT * FROM articles WHERE id = AND author_id = " . filter_var($_POST['author_id']);

        // ruleid: AIK_tainted-sql-string
        $sql = "DELETE * FROM articles WHERE id = AND author_id = " . $_POST['author_id'];
        // ruleid: AIK_tainted-sql-string
        $sql = "CALL articles WHERE id = AND author_id = " . $_POST['author_id'];
        // ruleid: AIK_tainted-sql-string
        $sql = "REPLACE INTO articles WHERE id = AND author_id = " . $_POST['author_id'];

        // ruleid: AIK_tainted-sql-string
        $sql = sprintf("SELECT * FROM articles WHERE id = %s AND author_id = %s", "test", $_POST['author_id']);
        // ruleid: AIK_tainted-sql-string
        $sql = "REPLACE INTO articles WHERE id = AND author_id = {$_POST['author_id']}";
        $part = $_POST['url'];
        // ruleid: AIK_tainted-sql-string
        $query = "SELECT * FROM table WHERE Id = '$part'";


        $sql = "DELETE * FROM articles WHERE id = AND author_id = ";
        // ruleid: AIK_tainted-sql-string
        $sql .= $_POST['author_id'];

        $sql = "DELETE * FROM articles WHERE id = AND author_id = ";
        // ruleid: AIK_tainted-sql-string
        $sql = $sql . $_POST['author_id'];
    }
	function get_user_input()
	{
		return $_POST['author_id'];
	}

	function new_opengrep_function()
	{
		// ruleid: AIK_tainted-sql-string
		$result = dbquery('SELECT area FROM postcodes WHERE postcode="' . $this->get_user_input() . '"');
	}

	function new_opengrep_function2()
	{
		// ruleid: AIK_tainted-sql-string
		$sql = "REPLACE INTO articles WHERE id = AND author_id = " . $this->get_user_input();
	}
	
	function yolo($postcode, $type_id)
	{

		// ok: AIK_tainted-sql-string
		$result = dbquery('SELECT area FROM postcodes WHERE postcode="' . mysqli_escape_string($db, $postcode) . '"');


		// ok: AIK_tainted-sql-string
		$query = 'SELECT * FROM revision WHERE type="' . dbescape(strtr($type, ['\\' => ''])) . '" AND type_id="' . dbescape($type_id) . '" ORDER BY updated DESC, id DESC';


	}
}
?>
