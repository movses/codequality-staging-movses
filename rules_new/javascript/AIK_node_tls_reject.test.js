// ruleid: AIK_node_tls_reject
process.env.NODE_TLS_REJECT_UNAUTHORIZED = '0';
// ruleid: AIK_node_tls_reject
process.env['NODE_TLS_REJECT_UNAUTHORIZED']= '0';
// ok: AIK_node_tls_reject
process.env.NODE_TLS_REJECT_UNAUTHORIZED = '1';
