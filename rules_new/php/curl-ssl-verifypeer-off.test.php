<?php

// ruleid: AIK_curl-ssl-verifypeer-off
curl_setopt($ch, CURLOPT_SSL_VERIFYPEER, false);
// ruleid: AIK_curl-ssl-verifypeer-off
curl_setopt($ch, CURLOPT_SSL_VERIFYPEER, FALSE);
// ruleid: AIK_curl-ssl-verifypeer-off
curl_setopt($ch, CURLOPT_SSL_VERIFYPEER, null);
// ruleid: AIK_curl-ssl-verifypeer-off
curl_setopt($ch, CURLOPT_SSL_VERIFYPEER, NULL);
// ruleid: AIK_curl-ssl-verifypeer-off
curl_setopt($ch, CURLOPT_SSL_VERIFYPEER, 0);

// ruleid: AIK_curl-ssl-verifypeer-off
\curl_setopt($ch, \CURLOPT_SSL_VERIFYPEER, false);
// ruleid: AIK_curl-ssl-verifypeer-off
\curl_setopt($ch, CURLOPT_SSL_VERIFYPEER, FALSE);
// ruleid: AIK_curl-ssl-verifypeer-off
curl_setopt($ch, \CURLOPT_SSL_VERIFYPEER, false);

// ruleid: AIK_curl-ssl-verifypeer-off
$verify = false;
curl_setopt($ch, CURLOPT_SSL_VERIFYPEER, $verify);
// ruleid: AIK_curl-ssl-verifypeer-off
$verify_upper = FALSE;
curl_setopt($ch, CURLOPT_SSL_VERIFYPEER, $verify_upper);
// ruleid: AIK_curl-ssl-verifypeer-off
$verify_fq = false;
\curl_setopt($ch, \CURLOPT_SSL_VERIFYPEER, $verify_fq);

// ok: AIK_curl-ssl-verifypeer-off
curl_setopt($ch, CURLOPT_SSL_VERIFYPEER, true);
// ok: AIK_curl-ssl-verifypeer-off
curl_setopt($ch, CURLOPT_SSL_VERIFYPEER, TRUE);
// ok: AIK_curl-ssl-verifypeer-off
curl_setopt($ch, CURLOPT_SSL_VERIFYPEER, 1);
// ok: AIK_curl-ssl-verifypeer-off
curl_setopt($ch, CURLOPT_SSL_VERIFYHOST, false);
// ok: AIK_curl-ssl-verifypeer-off
\curl_setopt($ch, \CURLOPT_SSL_VERIFYHOST, false);
// ok: AIK_curl-ssl-verifypeer-off
curl_setopt_array($ch, [CURLOPT_SSL_VERIFYPEER => false]);
