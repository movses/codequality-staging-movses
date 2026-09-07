import { PrismaClient } from '@prisma/client'

async function namedImport(id) {
    const prisma = new PrismaClient()
    // ok: AIK_node_nosqli_injection
    await prisma.user.updateMany({ where: { id }, data: { name: 'x' } })
    // ruleid: AIK_node_nosqli_injection
    await User.find({ $where: id })
}
