
// ruleid:AIK_ts_node_timing_attack
if (password == 'mypass') {
    correct = 1;
}

// ruleid:AIK_ts_node_timing_attack
if (password === someValue) {
    correct = 1;
}

function verify(password) {
    // ruleid:AIK_ts_node_timing_attack
    return password === env.PASS;
}

// ok:AIK_ts_node_timing_attack
if (password !== undefined) {
    correct = 2;
}

// ok:AIK_ts_node_timing_attack
if (api_key !== '') {
    correct = 2;
}
