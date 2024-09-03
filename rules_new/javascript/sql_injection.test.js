import express from 'express';
import cors from 'cors';
import format from 'pg-format';
import mysql, { Connection } from 'mysql2/promise';
import sourceMapSupport from 'source-map-support'
import { query } from 'somelibrary';
sourceMapSupport.install();


function get(res, req) {
    vuln(res.id);
    vuln2(res.id);
    ok1();
    ok2();
}

function vuln(id) {
    const query = `SELECT * from ${id}`;
    // ruleid: AIK_node_sqli_injection
    con.execute(query);
}

function vuln2(id) {
    // ruleid: AIK_node_sqli_injection
    con.execute(`SELECT * from ${id}`);
}

function ok1() {
    const id = 1;
    const query = `SELECT * from ${id}`;
    // ok: AIK_node_sqli_injection
    con.execute(query);
}

function vuln3( id) {

    var test = "test" + id;
    let con = null;

     // ruleid: AIK_node_sqli_injection
    con.execute('SELECT * from '+ test);
}

function vuln3b( id) {

    var test = "test" + id;
    let con = null;

     // ok: AIK_node_sqli_injection
    con.execute('SELECT * from '+ format(test));
}

function vuln4_concat( id) {

    var test = id.concat("test");
    var test2 = "test".concat(id);
    var test3 = id.toString().concat("test");
    var test4 = "test".concat(id.toString());

    // ruleid: AIK_node_sqli_injection
    con.execute('SELECT * from ' + test);
    // ruleid: AIK_node_sqli_injection
    con.execute('SELECT * from ' + test2);
    // ruleid: AIK_node_sqli_injection
    con.execute('SELECT * from ' + test3);
    // ruleid: AIK_node_sqli_injection
    con.execute('SELECT * from ' + test4);
}

function vuln_good( id) {

    var test = "test" + parseInt(id);
    let con = null;

    // ok: AIK_node_sqli_injection
    con.execute('SELECT * from '+test);
}

function vuln_good( id) {

    var test = "test" + parseInt(id);
    let con = null;

    // ok: AIK_node_sqli_injection
    query('blabla ' + id);
}

function vuln4( id) {

    var test = id;
    test = "test" + "tests";
    let con = null;

    // ok: AIK_node_sqli_injection
    con.execute('SELECT * from '+test);
}

function vuln5( id) {

    const query = `SELECT * FROM users WHERE username = '${id}'`;

    // ruleid: AIK_node_sqli_injection
    con.execute(query);
}

function vuln6( id) {

    var test = "test" + id;

    // ruleid: AIK_node_sqli_injection
    con.query<RowDataPacket[]>('SELECT * from '+test);
}

function ok1(id) {
    // ok: AIK_node_sqli_injection
    db.query("UPDATE tbl SET name = ? WHERE id = ?", id, 2);
}


function ok2() {
    const id = 2;
    const query = `SELECT * from ${id}`;
    // ok: AIK_node_sqli_injection
    con.execute(query);
} 

app.post('/login', function (req, res) {
    // ruleid: AIK_node_sqli_injection
    sequelize.query('SELECT * FROM Products WHERE name LIKE ' +  req.body.username);
  })

router.get('/example1/user/:id', (req,res) => {
    let userId = req.params.id;
    let query = {
        sql : "SELECT * FROM users WHERE id=" + userId
    }
    // ruleid: AIK_node_sqli_injection
    connection.query(query,(err, result) => {
        res.json(result);
    });
})

router.get('/example2/user/:id',  (req,res) => {
    let userId = req.params.id;
    // ruleid: AIK_node_sqli_injection
    connection.query("SELECT * FROM users WHERE id=" + userId,(err, result) => {
        res.json(result);
    });
})

router.get('/example3/user/:id',  (req,res) => {
    let userId = req.params.id;
    // ruleid: AIK_node_sqli_injection
    connection.query({
        sql : "SELECT * FROM users WHERE id=" +userId
    },(err, result) => {
        res.json(result);
    });
})
