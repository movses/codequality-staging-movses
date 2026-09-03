import { PrismaClient } from '@coloop/webapp-db'

async function wrapperImport(id, prisma) {
    // ok: AIK_node_nosqli_injection
    await prisma.user.deleteOne({ where: { id } })
    // ruleid: AIK_node_nosqli_injection
    await User.find({ $where: id })
}
