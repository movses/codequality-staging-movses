<?php
 
class Test
{
    private $collection = (new MongoDB\Client)->test->users;
    private $mongo = new MongoClient();
    private $db = $mongo->security;

    public function request(Request $request): View    { 

        // ok: AIK_php_no-sql-injection
        $document = $collection->findOne(['_id' => '94301']);

        // ruleid: AIK_php_no-sql-injection
        $document = $collection->findOne(['_id' => $request->input('token')]);

        return $document;
    }
    
    public function source($source): View
    { 
        // ok: AIK_php_no-sql-injection
        $document = $collection->find(['_id' => '94301']);

        // ruleid: AIK_php_no-sql-injection
        $document = $collection->find(['_id' => $source]);

        return $document;
    }
    
    public function aggregate($source): View
    { 
        // ok: AIK_php_no-sql-injection
        $document = $collection->aggregate([
            ['$group' => ['_id' => 'source', 'count' => ['$sum' => 1]]],
            ['$sort' => ['count' => -1]],
            ['$limit' => 5],
        ]);

        // ruleid: AIK_php_no-sql-injection
        $document = $collection->aggregate([
            ['$group' => ['_id' => $source, 'count' => ['$sum' => 1]]],
            ['$sort' => ['count' => -1]],
            ['$limit' => 5],
        ]);
        return $document;
    }
    
    public function execute($source): View
    { 
        // ok: AIK_php_no-sql-injection
        $document = $db->execute("vardata=db.user.findOne({username:'userke'});return data");

        // ruleid: AIK_php_no-sql-injection
        $document = $db->execute("vardata=db.user.findOne({username:"+$source+"});return data");

        return $document;
    }

    public function insertOne(Request $request): View    { 

        // ok: AIK_php_no-sql-injection
        $document = $collection->insertOne(['_id' => '94301']);

        // ruleid: AIK_php_no-sql-injection
        $document = $collection->insertOne(['_id' => $request->input('token')]);

        return $document;
    }
    
    public function insertMany($source): View
    { 
        // ok: AIK_php_no-sql-injection
        $document = $collection->insertMany(['_id' => '94301']);

        // ruleid: AIK_php_no-sql-injection
        $document = $collection->insertMany(['_id' => $source]);

        return $document;
    }

    public function updateOne(Request $request): View    { 

        // ok: AIK_php_no-sql-injection
        $document = $collection->updateOne(['state' => 'ny'], ['$set' => ['country' => 'us']]);

        // ruleid: AIK_php_no-sql-injection
        $document = $collection->updateOne(['state' => $request->input('token')], ['$set' => ['country' => 'us']]);

        return $document;
    }

    public function updateMany($source): View    { 

        // ok: AIK_php_no-sql-injection
        $document = $collection->updateMany(['state' => 'ny'], ['$set' => ['country' => 'us']]);

        // ruleid: AIK_php_no-sql-injection
        $document = $collection->updateMany(['state' => $source], ['$set' => ['country' => 'us']]);

        return $document;
    }

    public function deleteOne(Request $request): View    { 

        // ok: AIK_php_no-sql-injection
        $document = $collection->deleteOne(['state' => 'ny']);

        // ruleid: AIK_php_no-sql-injection
        $document = $collection->deleteOne(['state' => $request->input('token')]);

        return $document;
    }

    public function deleteMany($source): View    { 

        // ok: AIK_php_no-sql-injection
        $document = $collection->deleteMany(['state' => 'ny']);

        // ruleid: AIK_php_no-sql-injection
        $document = $collection->deleteMany(['state' => $source]);

        return $document;
    }

    public function replaceOne($source): View    { 

        // ok: AIK_php_no-sql-injection
        $document = $collection->replaceOne(['name' => 'Bob'],['name' => 'Robert', 'state' => 'ca']);

        // ruleid: AIK_php_no-sql-injection
        $document = $collection->replaceOne(['name' => $source],['name' => 'Robert', 'state' => 'ca']);

        return $document;
    }

    public function findOneAndReplace($source): View    { 

        // ok: AIK_php_no-sql-injection
        $document = $collection->findOneAndReplace(['name' => 'Bob'],['name' => 'Robert', 'state' => 'ca']);

        // ruleid: AIK_php_no-sql-injection
        $document = $collection->findOneAndReplace(['name' => $source],['name' => 'Robert', 'state' => 'ca']);

        return $document;
    }
}