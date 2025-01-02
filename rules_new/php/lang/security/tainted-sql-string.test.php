<?php

// ruleid: AIK_tainted-sql-string
while ($Segrow = Sql_IterateRows("SELECT * FROM worker WHERE id = " . sql_quote($_GET["Sid"]) . " LIMIT 1")) {
// ok: AIK_tainted-sql-string
    while ($Scgrow = Sql_IterateRows("SELECT * FROM worker WHERE id = " . sql_quote($Sid) . " LIMIT 1")) {
        createApplicantLogin($Scgrow);
    }
}

?>
