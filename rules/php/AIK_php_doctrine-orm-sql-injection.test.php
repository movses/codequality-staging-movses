<?php
declare(strict_types=1);

require __DIR__ . '/../vendor/autoload.php';

use Doctrine\ORM\Tools\Setup;
use Doctrine\ORM\EntityManager;
use Doctrine\ORM\Mapping as ORM;
use Doctrine\ORM\Tools\SchemaTool;
use Symfony\Component\HttpFoundation\JsonResponse;
use Symfony\Component\HttpFoundation\Response;

$path   = parse_url($_SERVER['REQUEST_URI'], PHP_URL_PATH);
$method = $_SERVER['REQUEST_METHOD'];

function json(mixed $data, int $status = 200): JsonResponse {
    return new JsonResponse($data, $status, ['Content-Type' => 'application/json']);
}
function bad(string $message, int $status = 400): JsonResponse {
    return json(['error' => $message], $status);
}

if ($path === '/unsafe' && $method === 'GET') {
    $names = $_GET['names'] ?? [];
    if (!is_array($names)) {
        $namesCsv = $_GET['names'] ?? '';
        if ($namesCsv !== '') { $names = array_map('trim', explode(',', $namesCsv)); }
    }
    $lead = $_GET['lead'] ?? '0';


    $qb = $em->createQueryBuilder();
    $qb->select('n')
       ->from(Note::class, 'n')
       ->join('n.category', 'c')
       ->join('n.lead', 'l')
       // ruleid: AIK_doctrine-orm-sql-injection
       ->orWhere('l.id = ' . $whatever . ' AND c.name = ' . $lead)
       // ruleid: AIK_doctrine-orm-sql-injection
       ->orWhere('l.id = ' . $whatever . ' AND c.name = ' . $lead . ' AND n.content = ' . $whatever);
       $qb->select('n')
       ->from(Note::class, 'n')
       ->join('n.category', 'c')
       ->join('n.lead', 'l')
       // ruleid: AIK_doctrine-orm-sql-injection
       ->orWhere("l.id = $lead");
    

    $result = $qb->getQuery()->getArrayResult();
    json(['warning' => 'INTENTIONALLY VULNERABLE. Demonstration only.', 'dql' => $qb->getDQL(), 'result' => $result])->send(); exit;
}

if ($path === '/unsafe2' && $method === 'GET') {
    $names = $_GET['names'] ?? [];
    if (!is_array($names)) {
        $namesCsv = $_GET['names'] ?? '';
        if ($namesCsv !== '') { $names = array_map('trim', explode(',', $namesCsv)); }
    }
    $lead = $_GET['lead'] ?? '0';


    $qb = $em->createQueryBuilder();
    $qb->select('n')
       ->from(Note::class, 'n')
       ->join('n.category', 'c')
       ->join('n.lead', 'l')
       ->orWhere($query->expr()->or(
              // ruleid: AIK_doctrine-orm-sql-injection
              $query->expr()->eq('l.id', $lead),
              $query->expr()->in('c.name', $names)
       ));

    $result = $qb->getQuery()->getArrayResult();
    json(['warning' => 'INTENTIONALLY VULNERABLE. Demonstration only.', 'dql' => $qb->getDQL(), 'result' => $result])->send(); exit;
}

if ($path === '/unsafe3' && $method === 'GET') {
    $names = $_GET['names'] ?? [];
    if (!is_array($names)) {
        $namesCsv = $_GET['names'] ?? '';
        if ($namesCsv !== '') { $names = array_map('trim', explode(',', $namesCsv)); }
    }
    $lead = $_GET['lead'] ?? '0';


    $qb = $em->createQueryBuilder();
    $qb->select('n')
       ->from(Note::class, 'n')
       ->join('n.category', 'c')
       ->join('n.lead', 'l')
       // ok: AIK_doctrine-orm-sql-injection
       ->orWhere($query->expr()->or(
              $query->expr()->eq('l.id', ':lead'),
              $query->expr()->in('c.name', ':lead')
       ));

    $result = $qb->getQuery()->getArrayResult();
    json(['warning' => 'INTENTIONALLY VULNERABLE. Demonstration only.', 'dql' => $qb->getDQL(), 'result' => $result])->send(); exit;
}



if ($path === '/unsafe4' && $method === 'GET') {
$lead = $_GET['lead'];

$qb = $em->createQueryBuilder();
$qb->select('n')
   ->from(Note::class, 'n')
   ->join('n.category', 'c')
   ->join('n.lead', 'l')
   ->orWhere(
       $qb->expr()->orX(
            // ok: AIK_doctrine-orm-sql-injection
           $qb->expr()->eq('l.id', $qb->createNamedParameter($lead, ParameterType::INTEGER)),
           $qb->expr()->in('c.name', ':names')
       )
   )
   ->setParameter('names', $names);

   $result = $qb->getQuery()->getArrayResult();
   json(['warning' => 'INTENTIONALLY VULNERABLE. Demonstration only.', 'dql' => $qb->getDQL(), 'result' => $result])->send(); exit;

}

(new Response('Not found', 404))->send();
