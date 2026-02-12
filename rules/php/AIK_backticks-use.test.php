<?php
use Cake\Datasource\ConnectionManager;

class Photo extends AppModel
{

    function insecureQuery($userInput) {
        // ruleid: AIK_backticks-use
        return trim((string) `stat -c%s $userInput`);
    }

    function insecureQuery($userInput) {
        // ruleid: AIK_backticks-use
        return trim((string) `stat -c%s
                $userInput
                `);
    }

    function secureQuery2() {
        $sql = "do something dangerous ".$_GET['get'];
        // ruleid: AIK_backticks-use
        return $this->execute(`$sql`);
    }

    function secureQuery2() {
        $sql = "do something dangerous ".$this->info['bad'];
        // ruleid: AIK_backticks-use
        return $this->execute(`$sql`);
    }

    function secureQuery2($userInput) {
        $commandline = 'vorbiscomment -w -c '.escapeshellarg($userInput).' '.escapeshellarg($file).' '.escapeshellarg($temp).' 2>&1';
        // ruleid: AIK_backticks-use
		$VorbisCommentError = `$commandline`;
        $sql = "do something dangerous $userInput";
        // ruleid: AIK_backticks-use
        return $this->execute(`$sql`);
    }

    function secureQuery3($userInput) {
        // ok: AIK_backticks-use
        return `just backticks with plain text`;
    }
}

?>