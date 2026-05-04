<?php
use Doctrine\DBAL\DriverManager;
require_once __DIR__ . '/vendor/autoload.php';

$connection = DriverManager::getConnection(
    ['url' => 'postgres://postgres:12345@127.0.0.1:5432/postgres?sslmode=disable&charset=utf8']
);

# ruleid: AIK_doctrine-sql-injection
$a = $connection->executeCacheQuery('SELECT * FROM users WHERE id = ' .$_GET['user_id'], [], [], $a)->fetchAllAssociative();

# ok: AIK_doctrine-sql-injection
$b = $connection->executeCacheQuery('SELECT * FROM users WHERE id = 2', [], [], $a)->fetchAllAssociative();

# ok: AIK_doctrine-sql-injection
$c = $connection->executeCacheQuery('SELECT * FROM users WHERE id = ?', [$_GET['user_id']], [], $a)->fetchAllAssociative();

$sql = "SELECT * FROM articles WHERE id = ?";
# ok: AIK_doctrine-sql-injection
$stmt = $conn->prepare($sql);
$stmt->bindValue(1, $_GET['article_id']);
$resultSet = $stmt->executeQuery();

$sql = "SELECT * FROM articles WHERE id = ? AND author_id = " . $_GET['author_id'];
# ruleid: AIK_doctrine-sql-injection
$stmt = $conn->prepare($sql);
$stmt->bindValue(1, $_GET['article_id']);
$resultSet = $stmt->executeQuery();


function searchArticle($the_actual_article_id) {
    $sql = "SELECT * FROM articles WHERE id = " . $the_actual_article_id;
    # ruleid: AIK_doctrine-sql-injection
    $stmt = $conn->prepare($sql);
    $resultSet = $stmt->executeQuery();
}

function searchArticle2($the_actual_article_id) {
    $sql = "SELECT * FROM articles WHERE id = ?";
    # ok: AIK_doctrine-sql-injection
    $stmt = $conn->prepare($sql);
    $stmt->bindValue(1, $_GET['article_id']);
    $resultSet = $stmt->executeQuery();
}

class ArticleSearch {
    private function searchArticle3($the_actual_article_id) {
        $sql = "SELECT * FROM articles WHERE id = ?";
        # ok: AIK_doctrine-sql-injection
        $stmt = $conn->prepare($sql);
        $stmt->bindValue(1, $_GET['article_id']);
        $resultSet = $stmt->executeQuery();
    }


    private function vulnerableArticle($article_id, $author_id) {
        $sql = "SELECT * FROM articles WHERE id = ? AND author_id = " . $author_id;
        # ruleid: AIK_doctrine-sql-injection
        $stmt = $conn->prepare($sql);
        $stmt->bindValue(1, $article_id);
        $resultSet = $stmt->executeQuery();
    }
    

    public function searchArticle4($the_actual_article_id) {
        $sql = "SELECT * FROM articles WHERE id = ?";
        # ok: AIK_doctrine-sql-injection
        $stmt = $conn->prepare($sql);
        $stmt->bindValue(1, $_GET['article_id']);
        $resultSet = $stmt->executeQuery();
    }
}