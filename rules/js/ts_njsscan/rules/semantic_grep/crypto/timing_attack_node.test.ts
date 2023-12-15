
// ruleid:AIK_ts_node_timing_attack
if (password == 'mypass') {
    correct = 1;
}

// ok:AIK_ts_node_timing_attack
if (password !== undefined) {
    correct = 2;
}

// ok:AIK_ts_node_timing_attack
if (api_key !== '') {
    correct = 2;
}
