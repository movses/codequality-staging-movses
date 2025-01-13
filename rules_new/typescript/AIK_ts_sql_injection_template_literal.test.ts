import express from 'express';
import cors from 'cors';
import mysql, { Connection } from 'mysql2/promise';
import sourceMapSupport from 'source-map-support'
sourceMapSupport.install();


function get(res, req) {
    vuln(res.id);
    vuln2(res.id);
    ok1();
    ok2();
}

function vuln(id) {
    const query = `SELECT * from ${id}`;
    // ruleid: AIK_ts_sql_injection_template_literal
    con.execute(query);
}

function vuln2(id) {
    // ruleid: AIK_ts_sql_injection_template_literal
    con.execute(`SELECT * from ${id}`);
}

function ok1() {
    const id = 1;
    const query = `SELECT * from ${id}`;
    // ok: AIK_ts_sql_injection_template_literal
    con.execute(query);
}
function vuln3( id) {

    var test = "test" + id;
    let con = null;

     // ruleid: AIK_ts_sql_injection_template_literal
    con.execute('SELECT * from '+test);
}

function vuln3_casted( id:number) {

    var test = "test" + id;
    let con = null;

    // ruleid: AIK_ts_sql_injection_template_literal
    con.execute('SELECT * from '+test);
}

function vuln_good( id) {

    var test = "test" + parseInt(id);
    let con = null;

    // ok: AIK_ts_sql_injection_template_literal
    con.execute('SELECT * from '+test);
}

function vuln4( id) {

    var test = id;
    test = "test" + "tests";
    let con = null;

    // ok: AIK_ts_sql_injection_template_literal
    con.execute('SELECT * from '+test);
}

function vuln5( id) {

    const query = `SELECT * FROM users WHERE username = '${id}'`;

    // ruleid: AIK_ts_sql_injection_template_literal
    con.execute(query);
}

function vuln6( id) {

    var test = "test" + id;

    // ruleid: AIK_ts_sql_injection_template_literal
    con.query<RowDataPacket[]>('SELECT * from '+test);
}

function ok1(id) {
    // ok: AIK_ts_sql_injection_template_literal
    db.query("UPDATE tbl SET name = ? WHERE id = ?", id, 2);
}

function ok2() {
    const id = 2;
    const query = `SELECT * from ${id}`;
    // ok: AIK_ts_sql_injection_template_literal
    con.execute(query);
} 

app.post('/login', function (req, res) {
    // ruleid: AIK_ts_sql_injection_template_literal
    sequelize.query('SELECT * FROM Products WHERE name LIKE ' +  req.body.username);
  })

router.get('/example1/user/:id', (req,res) => {
    let userId = req.params.id;
    let query = {
        sql : "SELECT * FROM users WHERE id=" + userId
    }
    // ruleid: AIK_ts_sql_injection_template_literal
    connection.query(query,(err, result) => {
        res.json(result);
    });
})

router.get('/example2/user/:id',  (req,res) => {
    let userId = req.params.id;
    // ruleid: AIK_ts_sql_injection_template_literal
    connection.query("SELECT * FROM users WHERE id=" + userId,(err, result) => {
        res.json(result);
    });
})

router.get('/example3/user/:id',  (req,res) => {
    let userId = req.params.id;
    // ruleid: AIK_ts_sql_injection_template_literal
    connection.query({
        sql : "SELECT * FROM users WHERE id=" +userId
    },(err, result) => {
        res.json(result);
    });
})
