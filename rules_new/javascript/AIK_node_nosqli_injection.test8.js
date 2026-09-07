const { PrismaClient } = require('../generated/prisma/client')

async function generatedClient(id) {
    const prisma = new PrismaClient()
    // ok: AIK_node_nosqli_injection
    await prisma.user.deleteMany({ where: { id } })
    // ruleid: AIK_node_nosqli_injection
    await User.find({ $where: id })
}
