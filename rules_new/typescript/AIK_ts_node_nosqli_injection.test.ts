import { Request, Response } from 'express'
import { trusted } from 'mongoose';
var ems = require('express-mongo-sanitize')
var mongoSanitize = require('mongo-sanitize')
var user = require('User').ObjectId
const Solution = require('./../src/models/solution');

module.exports = function trackOrder () {
  return (req: Request, res: Response) => {
    const id = foo.a() ? String(req.params.id) : req.params.id

    // ruleid: AIK_ts_node_nosqli_injection
    this.dbRepository.find(id);

    // ok: AIK_ts_node_nosqli_injection
    const arepo = state.repositories.find(r => r.import.id === id);

    // ruleid: AIK_ts_node_nosqli_injection
    Solution.findOne({ $where: `this.orderId === '${id}'` })
    // ok: AIK_ts_node_nosqli_injection
    Solution.find({ $where: `this.orderId === '${a}'` })
    // ruleid: AIK_ts_node_nosqli_injection
    Solution.findOne({ $where: "this.orderId" === req.params.id })
    // ruleid: AIK_ts_node_nosqli_injection
    Solution.findOne({ _id: req.body.id })
    // ruleid: AIK_ts_node_nosqli_injection
    Solution.deleteMany({ _id: req.body.id })
    // ruleid: AIK_ts_node_nosqli_injection
    Solution.deleteOne({ _id: req.body.id })
    // ok: AIK_ts_node_nosqli_injection
    Solution.findById({ _id: req.body.id })
    // ruleid: AIK_ts_node_nosqli_injection
    Solution.findByIdAndDelete({ _id: req.body.id })
    // ruleid: AIK_ts_node_nosqli_injection
    Solution.findByIdAndRemove({ _id: req.body.id })
    // ruleid: AIK_ts_node_nosqli_injection
    Solution.findByIdAndUpdate({ _id: req.body.id })
    // ruleid: AIK_ts_node_nosqli_injection
    Solution.findOne({ _id: req.body.id })
    // ruleid: AIK_ts_node_nosqli_injection
    Solution.updateOne({ _id: req.body.id })
    // ruleid: AIK_ts_node_nosqli_injection
    Solution.findOneAndDelete({ _id: req.body.id })
    // ruleid: AIK_ts_node_nosqli_injection
    Solution.findOneAndRemove({ _id: req.body.id })
    // ruleid: AIK_ts_node_nosqli_injection
    Solution.findOneAndReplace({ _id: req.body.id })
    // ruleid: AIK_ts_node_nosqli_injection
    Solution.findOneAndUpdate({ _id: req.body.id })
    // ruleid: AIK_ts_node_nosqli_injection
    Solution.replaceOne({ _id: req.body.id })
    // ruleid: AIK_ts_node_nosqli_injection
    Solution.updateMany({ _id: req.body.id })
    // ok: AIK_ts_node_nosqli_injection
    Solution.updateOne({ orderId: { $eq: req.body.id } });
    // ruleid: AIK_ts_node_nosqli_injection
    Solution.updateOne({ orderId: { $eq: req.body.id }, name: req.body.name }); // name prop is vulnerable
    // ruleid: AIK_ts_node_nosqli_injection
    Solution.updateOne({ address: req.body.address, orderId: { $eq: req.body.id }, name: String(req.body.name) });
    // ok: AIK_ts_node_nosqli_injection
    Solution.updateOne({ orderId: { $eq: req.body.id }, name: String(req.body.name) });
    // ok: AIK_ts_node_nosqli_injection
    Solution.findOne({ _id: { $eq: req.body.id } })
    // ok: AIK_ts_node_nosqli_injection
    Solution.findOne({ _id: { $ne: req.body.id } })
    // ruleid: AIK_ts_node_nosqli_injection
    Solution.findOne({ _id: { $neq: req.body.id } }) // $ne is prefix of $neq; but $neq shouldn't match.
    // ok: AIK_ts_node_nosqli_injection
    Solution.updateOne({ orderId: { $eq: req.body.id } });
    // ok: AIK_ts_node_nosqli_injection
    Solution.findOne({ $where: "this.orderId" === req.params.id.toString() })
    // ok: AIK_ts_node_nosqli_injection
    Solution.findOne({ $where: "this.orderId" === String(req.params.id) })
    // ok: AIK_ts_node_nosqli_injection
    Solution.findOne({ $where: "this.orderId" === parseInt(req.params.id) })
    // ok: AIK_ts_node_nosqli_injection
    Solution.findOne({ $where: "this.orderId" === Number.parseInt(req.params.id) })
    // ok: AIK_ts_node_nosqli_injection
    Solution.findOne({ $where: "this.orderId" === ObjectID(req.params.id) })
    // ok: AIK_ts_node_nosqli_injection
    Solution.findOne({ $where: "this.orderId" === ObjectId(req.params.id) })
    // ok: AIK_ts_node_nosqli_injection
    Solution.findOne({ $where: "this.orderId" === String.isValid(req.params.id) })
    // ok: AIK_ts_node_nosqli_injection
    Solution.findOne({ $where: "this.orderId" === String.ObjectId(req.params.id) })
    // ok: AIK_ts_node_nosqli_injection
    Solution.findOne({ $where: "this.orderId" === String.ObjectID(req.params.id) })
    // ok: AIK_ts_node_nosqli_injection
    Solution.findOne({ $where: "this.orderId" === this.hash(req.params.id) })
    // ok: AIK_ts_node_nosqli_injection
    Solution.findOne({ $where: "this.orderId" === ems.sanitize(req.params.id) })
    // ok: AIK_ts_node_nosqli_injection
    Solution.findOne({ $where: "this.orderId" === mongoSanitize.sanitize(req.params.id) })
    // ok: AIK_ts_node_nosqli_injection
    Solution.findOne({ $where: "this.orderId" === user(req.params.id) })
    // ruleid: AIK_ts_node_nosqli_injection
    Solution.findOne({username: req.body.user, password: req.body.pass, isActive: true},function(err, result){})
    // ruleid: AIK_ts_node_nosqli_injection
    collection.deleteOne({username: req.body.user, password: req.body.pass, isActive: true})
    // ruleid: AIK_ts_node_nosqli_injection
    collection.findOne({username: req.body.user, password: req.body.pass, isActive: true})
    const participant = component.participants.model.collection.findOne(
        // ruleid: AIK_ts_node_nosqli_injection
        { _tournament, _user: req.body.user },
        'disabled'
    );
  }
}

function authenticate(req, res){
  mongo.connect('mongodb://me:96/users', function(err, db){
    // ruleid: AIK_ts_node_nosqli_injection
    Solution.findOne({username: req.body.user, password: req.body.pass, isActive: true},function(err, result){

    });
    // ok: AIK_ts_node_nosqli_injection
    Solution.findOne({username: mongo.ObjectId(req.body.user), password: mongo.ObjectId(req.body.pass), isActive: true},function(err, result){
      // ok: AIK_ts_node_nosqli_injection
      Solution.findOne({username: String(req.body.user), password: String(req.body.pass), isActive: true},function(err, result){})
      // ok: AIK_ts_node_nosqli_injection
      Solution.findOne({username: req.body.user.toString(), password: req.body.pass.toString(), isActive: true},function(err, result){})
    });
  });
}

async function mongooseSanitizeFilterTests(req, res){
  /* Mongoose's trusted() is used together with mongoose's global sanitizeFilter option (via mongoose.set('sanitizeFilter', true)) to
   * disable mongoose's sanitization on a per-filter basis. When a filter includes a hard-coded operator (like $in; but not $and or
   * $or), then operator injection is impossible as mongo doesn't support nested operators for $in.
   * Using trusted() doesn't impact this and is in fact required with the global sanitizeFilter option to avoid mongoose sanitizing
   * the hard-coded operator.
   */
  // ok: AIK_ts_node_nosqli_injection
  this.userRepository.find({ _id: { $in: req.body.ids } });
  // ok: AIK_ts_node_nosqli_injection
  this.userRepository.find({ _id: trusted({ $in: req.body.ids }) });
  // no hard-coded operator, so this remains vulnerable:
  // ruleid: AIK_ts_node_nosqli_injection
  this.userRepository.find(trusted({ _id: req.body.id }));
}
