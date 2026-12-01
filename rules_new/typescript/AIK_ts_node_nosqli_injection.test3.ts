/* Prisma ORM false-positive regression tests.
 *
 * Prisma is not a supported sink here. These cases exist because prisma code is already
 * matched by the patterns above: `deleteMany` and `updateMany` are in the query method
 * allowlist, and a repository wrapper is matched by the $REPO.find sink. Prisma-shaped
 * queries that are safe were being reported, so every `ok` below is a query the rule
 * reports without the sanitizers.
 */
import { Request, Response } from 'express'
import { PrismaClient } from '@prisma/client'
import { z } from 'zod'

const prisma = new PrismaClient()
const UserSchema = z.object({ id: z.string() })

export function prismaOperators() {
  return async (req: Request, res: Response) => {
    // ruleid: AIK_ts_node_nosqli_injection
    await prisma.user.deleteMany({ where: { id: req.body.id } })

    // `equals` is prisma's equality filter, and is the correct fix for the case above:
    // ok: AIK_ts_node_nosqli_injection
    await prisma.user.deleteMany({ where: { id: { equals: req.body.id } } })
    // ok: AIK_ts_node_nosqli_injection
    await prisma.user.updateMany({ where: { id: { equals: req.body.id as any } }, data: {} })
    // ok: AIK_ts_node_nosqli_injection
    await prisma.user.deleteMany({ where: { name: { contains: req.body.name } } })
    // ok: AIK_ts_node_nosqli_injection
    await prisma.user.deleteMany({ where: { name: { startsWith: req.body.name } } })
    // ok: AIK_ts_node_nosqli_injection
    await prisma.user.deleteMany({ where: { age: { gt: req.body.age } } })
    // ok: AIK_ts_node_nosqli_injection
    await prisma.user.deleteMany({ where: { id: { in: req.body.ids } } })

    // `not` takes a nested filter, so a hard-coded `not` does not stop injection:
    // ruleid: AIK_ts_node_nosqli_injection
    await prisma.user.deleteMany({ where: { id: { not: req.body.id } } })

    // a sibling property without an operator stays vulnerable:
    // ruleid: AIK_ts_node_nosqli_injection
    await prisma.user.updateMany({ where: { id: { equals: req.body.id }, name: req.body.name }, data: {} })
  }
}

export function prismaRepositoryWrapper() {
  return async (req: Request, res: Response) => {
    // ruleid: AIK_ts_node_nosqli_injection
    await this.userRepository.find({ where: { id: req.body.id } })
    // ok: AIK_ts_node_nosqli_injection
    await this.userRepository.find({ where: { id: { equals: req.body.id } } })
  }
}

export function prismaSchemaValidation() {
  return async (req: Request, res: Response) => {
    // ok: AIK_ts_node_nosqli_injection
    await prisma.user.deleteMany({ where: { id: z.string().parse(req.body.id) } })
    // ok: AIK_ts_node_nosqli_injection
    await prisma.user.deleteMany({ where: { id: z.string().min(1).parse(req.body.id) } })
    // ok: AIK_ts_node_nosqli_injection
    await prisma.user.deleteMany({ where: { id: UserSchema.parse(req.body.id) } })

    const parsed = UserSchema.safeParse(req.body.id)
    if (!parsed.success) {
      return res.status(400).send()
    }
    // ok: AIK_ts_node_nosqli_injection
    await prisma.user.deleteMany({ where: { id: parsed.data } })

    // JSON.parse turns a string back into an object, so it is not a defence:
    // ruleid: AIK_ts_node_nosqli_injection
    await prisma.user.deleteMany({ where: { id: JSON.parse(req.body.id) } })
  }
}

export function prismaStringCoercion() {
  return async (req: Request, res: Response) => {
    // ok: AIK_ts_node_nosqli_injection
    await prisma.user.deleteMany({ where: { id: `${req.body.id}` } })
    // ok: AIK_ts_node_nosqli_injection
    await prisma.user.deleteMany({ where: { id: `user-${req.body.id}` } })
    // control case, cleared by the String() sanitizer that already existed:
    // ok: AIK_ts_node_nosqli_injection
    await prisma.user.deleteMany({ where: { id: String(req.body.id) } })

    // interpolation is no defence when mongo evaluates the value as javascript:
    // ruleid: AIK_ts_node_nosqli_injection
    await UserModel.findOne({ $where: `this.id === '${req.body.id}'` })
  }
}

/* A declared parameter type is not a defence. Typescript annotations are erased when it
 * transpiles to javascript, so a parameter declared `string` still receives whatever the
 * caller passes it, including an operator object taken from a request body.
 */
async function prismaDeclaredParameterTypes(id: string, age: number, filter) {
  // ruleid: AIK_ts_node_nosqli_injection
  await prisma.user.deleteMany({ where: { id } })
  // ruleid: AIK_ts_node_nosqli_injection
  await prisma.user.deleteMany({ where: { age } })
  // ruleid: AIK_ts_node_nosqli_injection
  await prisma.user.deleteMany({ where: filter })
}

const prismaDeclaredArrowParameterTypes = async (id: string, filter) => {
  // ruleid: AIK_ts_node_nosqli_injection
  await prisma.user.updateMany({ where: { id }, data: {} })
  // ruleid: AIK_ts_node_nosqli_injection
  await prisma.user.updateMany({ where: filter, data: {} })
}

class UserService {
  async byId(id: string, filter) {
    // ruleid: AIK_ts_node_nosqli_injection
    await prisma.user.deleteMany({ where: { id } })
    // ruleid: AIK_ts_node_nosqli_injection
    await prisma.user.deleteMany({ where: filter })
  }
}

function nodeGoatAllocation(userId: string, threshold: string, callback) {
  const parsedUserId = parseInt(userId)

  const searchCriteria = () => {
    if (threshold) {
      // ruleid: AIK_ts_node_nosqli_injection
      return { $where: `this.userId == ${parsedUserId} && this.stocks > '${threshold}'` }
    }
    return { userId: parsedUserId }
  }
}