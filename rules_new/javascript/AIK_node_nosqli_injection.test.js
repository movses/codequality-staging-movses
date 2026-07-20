import { Request, Response } from 'express'
import { trusted } from 'mongoose';
var ems = require('express-mongo-sanitize')
var mongoSanitize = require('mongo-sanitize')
var user = require('User').ObjectId
const Solution = require('./../src/models/solution');

module.exports = function trackOrder () {
    return (req: Request, res: Response) => {
        const id = foo.a() ? String(req.params.id) : req.params.id

        // ruleid: AIK_node_nosqli_injection
        this.dbRepository.find(id);

        // ok: AIK_node_nosqli_injection
        const arepo = state.repositories.find(r => r.import.id === id);

        // ruleid: AIK_node_nosqli_injection
        Solution.findOne({ $where: `this.orderId === '${id}'` })
        // ok: AIK_node_nosqli_injection
        Solution.find({ $where: `this.orderId === '${a}'` })
        // ruleid: AIK_node_nosqli_injection
        Solution.findOne({ $where: "this.orderId" === req.params.id })
        // ruleid: AIK_node_nosqli_injection
        Solution.findOne({ _id: req.body.id })
        // ruleid: AIK_node_nosqli_injection
        Solution.deleteMany({ _id: req.body.id })
        // ruleid: AIK_node_nosqli_injection
        Solution.deleteOne({ _id: req.body.id })
        // ok: AIK_node_nosqli_injection
        Solution.findById({ _id: req.body.id })
        // ruleid: AIK_node_nosqli_injection
        Solution.findByIdAndDelete({ _id: req.body.id })

        // ruleid: AIK_node_nosqli_injection
        Solution.findByIdAndRemove({ _id: { $eq: req.body.id } , username: req.body.user, password: req.body.pass, isActive: true})

        // ok: AIK_node_nosqli_injection
        Solution.findByIdAndRemove({ _id: { $eq: req.body.id } });

        // ok: AIK_node_nosqli_injection
        Solution.findByIdAndUpdate({ _id: { $eq: req.body.id } , username: String(req.body.user), isActive: true})

        // ruleid: AIK_node_nosqli_injection
        Solution.findByIdAndRemove({ _id: req.body.id })
        // ruleid: AIK_node_nosqli_injection
        Solution.findByIdAndUpdate({ _id: req.body.id })
        // ruleid: AIK_node_nosqli_injection
        Solution.findOne({ _id: req.body.id })
        // ruleid: AIK_node_nosqli_injection
        Solution.updateOne({ _id: req.body.id })
        // ruleid: AIK_node_nosqli_injection
        Solution.findOneAndDelete({ _id: req.body.id })
        // ruleid: AIK_node_nosqli_injection
        Solution.findOneAndRemove({ _id: req.body.id })
        // ruleid: AIK_node_nosqli_injection
        Solution.findOneAndReplace({ _id: req.body.id })
        // ruleid: AIK_node_nosqli_injection
        Solution.findOneAndUpdate({ _id: req.body.id })
        // ruleid: AIK_node_nosqli_injection
        Solution.replaceOne({ _id: req.body.id })
        // ruleid: AIK_node_nosqli_injection
        Solution.updateMany({ _id: req.body.id })
        // ruleid: AIK_node_nosqli_injection
        Solution.distinct("email", { org: req.body.org })
        // ruleid: AIK_node_nosqli_injection
        Solution.distinct("status", req.body.filter)
        // ok: AIK_node_nosqli_injection
        Solution.distinct("email", { org: "aikido" })
        // ok: AIK_node_nosqli_injection
        Solution.distinct("email", { org: String(req.body.org) })
        // ok: AIK_node_nosqli_injection
        Solution.distinct("email", { org: { $eq: req.body.org } })
        // ok: AIK_node_nosqli_injection
        Solution.distinct("_id", { _id: ObjectId(req.body.id) })
        // ok: AIK_node_nosqli_injection
        Solution.findOne({ $where: "this.orderId" === req.params.id.toString() })
        // ok: AIK_node_nosqli_injection
        Solution.findOne({ $where: "this.orderId" === String(req.params.id) })
        // ok: AIK_node_nosqli_injection
        Solution.findOne({ $where: "this.orderId" === parseInt(req.params.id) })
        // ok: AIK_node_nosqli_injection
        Solution.findOne({ $where: "this.orderId" === Number.parseInt(req.params.id) })
        // ok: AIK_node_nosqli_injection
        Solution.findOne({ $where: "this.orderId" === ObjectID(req.params.id) })
        // ok: AIK_node_nosqli_injection
        Solution.findOne({ $where: "this.orderId" === ObjectId(req.params.id) })
        // ok: AIK_node_nosqli_injection
        Solution.findOne({ $where: "this.orderId" === String.isValid(req.params.id) })
        // ok: AIK_node_nosqli_injection
        Solution.findOne({ $where: "this.orderId" === String.ObjectId(req.params.id) })
        // ok: AIK_node_nosqli_injection
        Solution.findOne({ $where: "this.orderId" === String.ObjectID(req.params.id) })
        // ok: AIK_node_nosqli_injection
        Solution.findOne({ $where: "this.orderId" === this.hash(req.params.id) })
        // ok: AIK_node_nosqli_injection
        Solution.findOne({ $where: "this.orderId" === ems.sanitize(req.params.id) })
        // ok: AIK_node_nosqli_injection
        Solution.findOne({ $where: "this.orderId" === mongoSanitize.sanitize(req.params.id) })
        // ok: AIK_node_nosqli_injection
        Solution.findOne({ $where: "this.orderId" === user(req.params.id) })
        // ruleid: AIK_node_nosqli_injection
        Solution.findOne({username: req.body.user, password: req.body.pass, isActive: true},function(err, result){})
        // ruleid: AIK_node_nosqli_injection
        collection.deleteOne({username: req.body.user, password: req.body.pass, isActive: true})
        // // rule_id: AIK_node_nosqli_injection
        // collection.findOne({username: req.body.user, password: req.body.pass, isActive: true})
        // const participant = component.participants.model.collection.findOne(
        //     // rule_id: AIK_node_nosqli_injection
        //     { _tournament, _user: req.body.user },
        //     'disabled'
        // );
    }
}

async function authenticate2(req, res){
    const query = {
        // ruleid: AIK_node_nosqli_injection
        $where: `this.username.match(/${req.params.id}/)`
    };
    const query2 = {
        // ok: AIK_node_nosqli_injection
        $eq: `this.username.match(/${req.params.id}/)`
    };

    try {
        let users = await User.find(query);
        users = await User.find({
                $and: [
                    { orderDate: { $gte: new Date('2024-01-01') } },
                    { status: 'completed' },
                    // ruleid: AIK_node_nosqli_injection
                    { $where: `this.username.match(/${req.params.id}/)`}
                    ]
                }
        );
        // ruleid: AIK_node_nosqli_injection
        users = await User.find({$where: `this.username.match(/${req.params.id}/)`});
        users = await User.find(req.params.id);
        // ok: AIK_node_nosqli_injection
        users = await User.find(query2);
    }
    catch (err) {
        console.log(err);
    }
}

function authenticate(req, res){
    mongo.connect('mongodb://me:96/users', function(err, db){
        // ruleid: AIK_node_nosqli_injection
        Solution.findOne({username: req.body.user, password: req.body.pass, isActive: true},function(err, result){

        });
        // ok: AIK_node_nosqli_injection
        Solution.findOne({username: mongo.ObjectId(req.body.user), password: mongo.ObjectId(req.body.pass), isActive: true},function(err, result){
        // ok: AIK_node_nosqli_injection
        Solution.findOne({username: String(req.body.user), password: String(req.body.pass), isActive: true},function(err, result){})
        // ok: AIK_node_nosqli_injection
        Solution.findOne({username: req.body.user.toString(), password: req.body.pass.toString(), isActive: true},function(err, result){})
        });
    });
}

const koaRouter = require('koa-router')

module.exports = koaRouter()
    .get('/apps/:appId',
        function * () {
            /* Validate parameters */
            const appId = this.params.appId

            /* Get app from DB */

            const app = yield model
                // ruleid: AIK_node_nosqli_injection
                .findOne({
                    where: {
                        id: appId
                    },
                    paranoid: false
                })
                .catch((err) => {
                    throw new HttpError(
                        500,
                        'GetAppById2',
                        `There was an error reading the app with id "${appId}"`,
                        err
                    )
                })
        })

async function mongooseSanitizeFilterTests(req, res){
  /* Mongoose's trusted() is used together with mongoose's global sanitizeFilter option (via mongoose.set('sanitizeFilter', true)) to
   * disable mongoose's sanitization on a per-filter basis. When a filter includes a hard-coded operator (like $in; but not $and or
   * $or), then operator injection is impossible as mongo doesn't support nested operators for $in.
   * Using trusted() doesn't impact this and is in fact required with the global sanitizeFilter option to avoid mongoose sanitizing
   * the hard-coded operator.
   */
  // ok: AIK_node_nosqli_injection
  this.userRepository.find({ _id: { $in: req.body.ids } });
  // ok: AIK_node_nosqli_injection
  this.userRepository.find({ _id: trusted({ $in: req.body.ids }) });
  // no hard-coded operator, so this remains vulnerable:
  // ruleid: AIK_node_nosqli_injection
  this.userRepository.find(trusted({ _id: req.body.ids }));
}