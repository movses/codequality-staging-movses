const { PrismaClient } = require('@prisma/client')

async function requireDestructure(id) {
    const prisma = new PrismaClient()
    // ok: AIK_node_nosqli_injection
    await prisma.user.updateOne({ where: { id }, data: { name: 'x' } })
    // ruleid: AIK_node_nosqli_injection
    await User.find({ $where: id })
}
