<?php
// ok: AIK_echoed-request
echo "yyy provider=", he($_POST["provider"]), ";senderaddr= " .he($senderaddr) . "<br/>";

// ok: AIK_echoed-request
echo "yyy provider=", htmlentities($_POST["provider"]), ";senderaddr= " .htmlentities($senderaddr) . "<br/>";

// ruleid: AIK_echoed-request
echo "yyy provider=", ($_POST["provider"]), ";senderaddr= " .($senderaddr) . "<br/>";
