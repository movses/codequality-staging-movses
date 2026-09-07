declare const db: any;
declare function require(id: string): any;

function findOneNoPrismaImport(filter) {
  // ruleid: AIK_ts_node_nosqli_injection
  db.collection('users').findOne(filter);
}

function deleteOneLocalRequire(filter) {
  const PrismaLocal = require('@prisma/client');
  // ok: AIK_ts_node_nosqli_injection
  db.collection('users').deleteOne(filter);
}

import { Prisma } from '@prisma/client';

function updateOneNamedImport(filter) {
  // ok: AIK_ts_node_nosqli_injection
  db.collection('users').updateOne(filter, { $set: { active: true } });
}

import * as PrismaNamespace from '@prisma/client';

function findByIdAndUpdateNamespaceImport(filter) {
  // ok: AIK_ts_node_nosqli_injection
  db.collection('users').findByIdAndUpdate(filter);
}

import PrismaDefault from '@prisma/client';

function replaceOneDefaultImport(filter) {
  // ok: AIK_ts_node_nosqli_injection
  db.collection('users').replaceOne(filter, {});
}

import { PrismaClient } from './generated/prisma-wrapper';

function updateManyGenericLibImport(filter) {
  // ok: AIK_ts_node_nosqli_injection
  db.collection('users').updateMany(filter, { $set: { active: true } });
}