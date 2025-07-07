<?php

$file_get_contents_body = file_get_contents("php://input");
// ruleid: AIK_exec-use
shell_exec("ls " + $file_get_contents_body["hello"]);

$unsafe_source1 = $_GET['user'];
// ruleid: AIK_exec-use
shell_exec($unsafe_source1);

$unsafe_source2 = $_GET['user'];
// ruleid: AIK_exec-use
exec($unsafe_source2);

$unsafe_source3 = $_GET['user'];
// ruleid: AIK_exec-use
passthru($unsafe_source3);

$unsafe_source4 = $_GET['user'];
// ruleid: AIK_exec-use
system($unsafe_source4);

$unsafe_source5 = $_GET['user'];
// ruleid: AIK_exec-use
popen($unsafe_source5, 'r');

$unsafe_source6 = $_GET['user'];
// ruleid: AIK_exec-use
proc_open($unsafe_source6, array(), $pipes);

$unsafe_source7 = $_GET['user'];
// ruleid: AIK_exec-use
pcntl_exec($unsafe_source7);

$safe_source = (int) $_GET['user'];
// ok: AIK_exec-use
system($safe_source);

$safe_source1 = escapeshellarg($_GET['user']);
// ok: AIK_exec-use
shell_exec($safe_source1);
$safe_source2 = escapeshellarg($_GET['user']);
// ok: AIK_exec-use
exec($safe_source2);

$safe_source3 = escapeshellarg($_GET['user']);
// ok: AIK_exec-use
passthru($safe_source3);

function convertToPng($filename) {
    // ruleid: AIK_exec-use
    exec("convert " + $filename);
}

class Test {
    private function convertToPng($filename) {
        // ruleid: AIK_exec-use
        exec("convert " + $filename);
    }

    public function convertToPng1($filename) {
        // ruleid: AIK_exec-use
        exec("convert " + $filename);
    }

      public function convertToPng2($filename) {
        // ruleid: AIK_exec-use
        exec("convert " + $this->request->query("hello"));
    }
}

class yo{
    private function getChangedFiles(): string
    {
        $command = $this->option('branch')
            ? sprintf('git diff ', escapeshellarg($this->option('branch')))
            : 'git log';

        $command .= ' | grep "^testing\|^blabla"';

        return shell_exec($command)
            ?? throw new RuntimeException('Failed to get changed files');
    }

    }