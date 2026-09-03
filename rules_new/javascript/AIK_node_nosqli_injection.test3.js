import * as Prisma from '@prisma/client'

async function namespaceImport(id) {
    const prisma = new Prisma.PrismaClient()
    // ok: AIK_node_nosqli_injection
    await prisma.user.deleteMany({ where: { id } })
    // ruleid: AIK_node_nosqli_injection
    await User.find({ $where: id })
}
