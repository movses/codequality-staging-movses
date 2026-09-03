const Prisma = require('@prisma/client')

async function requireImport(id) {
    const prisma = new Prisma.PrismaClient()
    // ok: AIK_node_nosqli_injection
    await prisma.user.updateOne({ where: { id }, data: { name: 'x' } })
    // ruleid: AIK_node_nosqli_injection
    await User.find({ $where: id })
}
