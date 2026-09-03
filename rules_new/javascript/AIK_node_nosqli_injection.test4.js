import Prisma from '@prisma/client'

async function defaultImport(id) {
    const prisma = new Prisma.PrismaClient()
    // ok: AIK_node_nosqli_injection
    await prisma.user.findOne({ where: { id } })
    // ruleid: AIK_node_nosqli_injection
    await User.find({ $where: id })
}
