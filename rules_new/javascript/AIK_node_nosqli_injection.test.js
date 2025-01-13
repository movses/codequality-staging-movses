import { Request, Response } from 'express'
var ems = require('express-mongo-sanitize')
var mongoSanitize = require('mongo-sanitize')
var user = require('User').ObjectId

const db = require('../a/mongodb')

module.exports = function trackOrder () {
    return (req: Request, res: Response) => {
        const id = foo.a() ? String(req.params.id) : req.params.id

        // ruleid: AIK_node_nosqli_injection
        db.a.find({ $where: `this.orderId === '${id}'` })
        // ok: AIK_node_nosqli_injection
        db.a.find({ $where: `this.orderId === '${a}'` })
        // ruleid: AIK_node_nosqli_injection
        db.a.find({ $where: "this.orderId" === req.params.id })
        // ruleid: AIK_node_nosqli_injection
        db.a.update({ _id: req.body.id })
        // ruleid: AIK_node_nosqli_injection
        db.a.deleteMany({ _id: req.body.id })
        // ruleid: AIK_node_nosqli_injection
        db.a.deleteOne({ _id: req.body.id })
        // ruleid: AIK_node_nosqli_injection
        db.a.findById({ _id: req.body.id })
        // ruleid: AIK_node_nosqli_injection
        db.a.findByIdAndDelete({ _id: req.body.id })
        // ruleid: AIK_node_nosqli_injection
        db.a.findByIdAndRemove({ _id: req.body.id })
        // ruleid: AIK_node_nosqli_injection
        db.a.findByIdAndUpdate({ _id: req.body.id })
        // ruleid: AIK_node_nosqli_injection
        db.a.findOne({ _id: req.body.id })
        // ruleid: AIK_node_nosqli_injection
        db.a.updateOne({ _id: req.body.id })
        // ruleid: AIK_node_nosqli_injection
        db.a.findOneAndDelete({ _id: req.body.id })
        // ruleid: AIK_node_nosqli_injection
        db.a.findOneAndRemove({ _id: req.body.id })
        // ruleid: AIK_node_nosqli_injection
        db.a.findOneAndReplace({ _id: req.body.id })
        // ruleid: AIK_node_nosqli_injection
        db.a.findOneAndUpdate({ _id: req.body.id })
        // ruleid: AIK_node_nosqli_injection
        db.a.replaceOne({ _id: req.body.id })
        // ruleid: AIK_node_nosqli_injection
        db.a.updateMany({ _id: req.body.id })
        // ok: AIK_node_nosqli_injection
        db.a.find({ $where: "this.orderId" === req.params.id.toString() })
        // ok: AIK_node_nosqli_injection
        db.a.find({ $where: "this.orderId" === String(req.params.id) })
        // ok: AIK_node_nosqli_injection
        db.a.find({ $where: "this.orderId" === parseInt(req.params.id) })
        // ok: AIK_node_nosqli_injection
        db.a.find({ $where: "this.orderId" === Number.parseInt(req.params.id) })
        // ok: AIK_node_nosqli_injection
        db.a.find({ $where: "this.orderId" === ObjectID(req.params.id) })
        // ok: AIK_node_nosqli_injection
        db.a.find({ $where: "this.orderId" === ObjectId(req.params.id) })
        // ok: AIK_node_nosqli_injection
        db.a.find({ $where: "this.orderId" === String.isValid(req.params.id) })
        // ok: AIK_node_nosqli_injection
        db.a.find({ $where: "this.orderId" === String.ObjectId(req.params.id) })
        // ok: AIK_node_nosqli_injection
        db.a.find({ $where: "this.orderId" === String.ObjectID(req.params.id) })
        // ok: AIK_node_nosqli_injection
        db.a.find({ $where: "this.orderId" === this.hash(req.params.id) })
        // ok: AIK_node_nosqli_injection
        db.a.find({ $where: "this.orderId" === ems.sanitize(req.params.id) })
        // ok: AIK_node_nosqli_injection
        db.a.find({ $where: "this.orderId" === mongoSanitize.sanitize(req.params.id) })
        // ok: AIK_node_nosqli_injection
        db.a.find({ $where: "this.orderId" === user(req.params.id) })
        // ruleid: AIK_node_nosqli_injection
        db.findOne({username: req.body.user, password: req.body.pass, isActive: true},function(err, result){})
    }
}
var mongo = require('mongodb')

function authenticate(req, res){
    mongo.connect('mongodb://me:96/users', function(err, db){
        // ruleid: AIK_node_nosqli_injection
        db.findOne({username: req.body.user, password: req.body.pass, isActive: true},function(err, result){

        });
        // ok: AIK_node_nosqli_injection
        db.findOne({username: mongo.ObjectId(req.body.user), password: mongo.ObjectId(req.body.pass), isActive: true},function(err, result){
            // ok: AIK_node_nosqli_injection
            db.findOne({username: String(req.body.user), password: String(req.body.pass), isActive: true},function(err, result){})
            // ok: AIK_node_nosqli_injection
            db.findOne({username: req.body.user.toString(), password: req.body.pass.toString(), isActive: true},function(err, result){})
        });
    });
}
