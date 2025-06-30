package com.example.demo.controller

import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.PostMapping
import org.springframework.web.bind.annotation.resBody
import org.springframework.web.bind.annotation.RequestBody
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController
import org.springframework.jdbc.core.JdbcTemplate
import com.example.demo.data.Message
import org.ktorm.database.Database
import java.sql.Connection
import org.ktorm.entity.EntitySequence
import com.example.demo.data.Message

@RestController
class HelloWorldController(val db: JdbcTemplate) {

	private val jdbcTemplate = JdbcTemplate(dataSource)

	@GetMapping("/")
	fun index(): String {
		return "Hello world"
	}

	@GetMapping("/test1")
	fun foobar1(@RequestParam(name = "q", required = false, defaultValue = "hi") search: String): List<Message> {
		// ruleid: AIK_kotlin_sqli
		return db.query("SELECT * FROM messages WHERE text = '${search}'") { res, _ ->
			Message(res.getString("id"), res.getString("text"))
		}
	}

	@GetMapping("/test2")
	fun foobar2(@RequestParam(name = "q", required = false, defaultValue = "hi") search: String): List<Message> {
		// ruleid: AIK_kotlin_sqli
		return jdbcTemplate.execute("SELECT * FROM messages WHERE text = '" + search + "'") { res, _ ->
			Message(res.getString("id"), res.getString("text"))
		}
	}

	@GetMapping("/test3")
	// ruleid: AIK_kotlin_sqli
	fun foobar3(@RequestParam(name = "q") search: String) = db.query("SELECT * FROM messages WHERE text = '$search'") { res, _ ->
		Message(res.getString("id"), res.getString("text"))
	}

	@PostMapping("/test4")
	fun foobar4(@RequestBody search: String): List<Message> {
		val query = """
      INSERT INTO messages(id, text) VALUES (1, $search)
    """
		// ruleid: AIK_kotlin_sqli
		return jdbcTemplate.batchUpdate(query) { res, _ ->
			Message(res.getString("id"), res.getString("text"))
		}
	}

	@GetMapping("/ok-test1")
	fun okFoobar1(@RequestParam(name = "q", required = false, defaultValue = "hi") search: String): List<Message> {
		doSmthSafe(search)
		// ok: AIK_kotlin_sqli
		return db.execute("SELECT * FROM messages WHERE text = '12345'") { res, _ ->
			Message(res.getString("id"), res.getString("text"))
		}
	}

	@PostMapping("/ok-test2")
	fun okFoobar2(): List<Message> {
		val search = getValueSafely()
		val query = """
      INSERT INTO messages(id, text) VALUES (1, $search)
    """
		// ok: AIK_kotlin_sqli
		return db.batchUpdate(query) { res, _ ->
			Message(res.getString("id"), res.getString("text"))
		}
	}

	@GetMapping("/test1")
	fun okFoobar3(@RequestParam(name = "q") search: Int): List<Message> {
		// ok: AIK_kotlin_sqli
		return db.query("SELECT * FROM messages WHERE text = '${search}'") { res, _ ->
			Message(res.getString("id"), res.getString("text"))
		}
	}

	@GetMapping("/test2")
	fun okFoobar4(@RequestParam(name = "q") search: ByteArray): List<Message> {
		// ok: AIK_kotlin_sqli
		return db.execute("SELECT * FROM messages WHERE text = '" + search[0] + "'") { res, _ ->
			Message(res.getString("id"), res.getString("text"))
		}
	}

	@GetMapping("/test1")
	fun okFoobar5(@RequestParam(name = "q") id: String): List<Message> {
		val x = id.toInt() + 1
		// ok: AIK_kotlin_sqli
		return db.query("SELECT * FROM messages WHERE text = '${x}'") { res, _ ->
			Message(res.getString("id"), res.getString("text"))
		}
	}

	@GetMapping("/test2")
	fun okFoobar6(@RequestParam(name = "q") id: String): List<Message> {
		val x = "admin" != id
		// ok: AIK_kotlin_sqli
		return db.execute("SELECT * FROM messages WHERE text = '" + x + "'") { res, _ ->
			Message(res.getString("id"), res.getString("text"))
		}
	}

	@GetMapping("/test3")
	// ok: AIK_kotlin_sqli
	fun okFoobar7(@RequestParam(name = "q") search: String) = db.query("SELECT * FROM messages WHERE text = " + (search == "test")) { res, _ ->
		Message(res.getString("id"), res.getString("text"))
	}

	@GetMapping("/test1")
	fun foobar1(@RequestParam(name = "q", required = false, defaultValue = "hi") search: String): List<Message> {
		return database.useConnection { conn ->
			val sql =
				"SELECT * FROM messages WHERE text = '${search}'"

			// ruleid: AIK_kotlin_sqli
			conn.prepareStatement(sql).use { statement ->
				statement.executeQuery().asIterable().map { Message(
					it.getString(1), it.getString(2)
				) }
			}
		}.firstOrNull()
	}

	@GetMapping("/test2")
	fun foobar2(@RequestParam(name = "q", required = false, defaultValue = "hi") search: String): List<Message> {
		val dbs = Database.connect("jdbc:postgresql://$host:$port/$database")
		return dbs.useConnection { conn ->
			// ruleid: AIK_kotlin_sqli
			conn.prepareStatement("SELECT * FROM messages WHERE text = '" + search + "'").use { statement ->
				statement.executeQuery().asIterable().map { Message(
					it.getString(1), it.getString(2)
				) }
			}
		}.firstOrNull()
	}

	@GetMapping("/test3")
	fun foobar3(@RequestParam(name = "q") search: String) = myDb.useConnection { conn ->
		// ruleid: AIK_kotlin_sqli
		conn.prepareStatement("SELECT * FROM messages WHERE text = '$search'").use { statement ->
			statement.executeQuery().asIterable().map { Message(
				it.getString(1), it.getString(2)
			) }
		}
	}.firstOrNull()

	@GetMapping("/test4")
	fun foobar4(@RequestParam(name = "q", required = false, defaultValue = "hi") search: String): List<Message> {
		val sql =
			"SELECT * FROM messages WHERE text = '${search}'"
		// ruleid: AIK_kotlin_sqli
		val result = cn.prepareStatement(sql).use { statement ->
			statement.executeQuery().asIterable().map { Message(
				it.getString(1), it.getString(2)
			) }
		}
		return result
	}

	@GetMapping("/test5")
	fun foobar5(@RequestParam(name = "q") search: String): List<Message> {
		val dataBase = Database.connect("jdbc:postgresql://host:port/database").apply {
			this.useConnection {
				val sql = """
          SELECT * FROM messages WHERE text = '${search}'
        """.trimIndent()
				// ruleid: AIK_kotlin_sqli
				it.prepareStatement(sql).execute()
			}
		}
		return dataBase.sequenceOf(Message)
	}

	@GetMapping("/ok-test1")
	fun foobarOk1(@RequestParam(name = "q", required = false, defaultValue = "hi") search: String): List<Message> {
		return database.useConnection { conn ->
			val sql =
				"SELECT * FROM messages WHERE text = '1234'"

			// ok: AIK_kotlin_sqli
			conn.prepareStatement(sql).use { statement ->
				statement.executeQuery().asIterable().map { Message(
					it.getString(1), it.getString(2)
				) }
			}
		}.firstOrNull()
	}

	@PostMapping("/ok-test2")
	fun foobarOk2(): List<Message> {
		return database.useConnection { conn ->
			val search = getValueSafely()
			// ok: AIK_kotlin_sqli
			conn.prepareStatement("SELECT * FROM messages WHERE text = '" + search + "'").use { statement ->
				statement.executeQuery().asIterable().map { Message(
					it.getString(1), it.getString(2)
				) }
			}
		}.firstOrNull()
	}

	@GetMapping("/test2")
	fun foobarOk3(@RequestParam(name = "q") search: Int): List<Message> {
		return database.useConnection { conn ->
			// ok: AIK_kotlin_sqli
			conn.prepareStatement("SELECT * FROM messages WHERE text = '" + search + "'").use { statement ->
				statement.executeQuery().asIterable().map { Message(
					it.getString(1), it.getString(2)
				) }
			}
		}.firstOrNull()
	}

	@GetMapping("/test3")
	fun foobarOk4(@RequestParam(name = "q") search: String) = database.useConnection { conn ->
		val x = search.toInt() + 1
		// ok: AIK_kotlin_sqli
		conn.prepareStatement("SELECT * FROM messages WHERE text = '$x'").use { statement ->
			statement.executeQuery().asIterable().map { Message(
				it.getString(1), it.getString(2)
			) }
		}
	}.firstOrNull()


	@GetMapping("/test5")
	fun foobarOk5(@RequestParam(name = "q") search: String): List<Message> {
		val test = search != "search"
		val dataBase = Database.connect("jdbc:postgresql://host:port/database").apply {
			this.useConnection {
				val sql = """
          SELECT * FROM messages WHERE text = '${test}'
        """.trimIndent()
				// ok: AIK_kotlin_sqli
				it.prepareStatement(sql).execute()
			}
		}
		return dataBase.sequenceOf(Message)
	}

	override fun convert(publicId: PublicId): Int {
		val query = "SELECT id FROM ${publicId.prefix().dbTable} WHERE public_id = '${publicId.id}'"
		// ruleid: AIK_kotlin_sqli
		val result = entityManager.createNativeQuery(query)
		// ruleid: AIK_kotlin_sqli
		val result = entityManager.createQuery(query)
		if (result.resultList.isEmpty()) {
			throw PublicIdNotFoundException(publicId = publicId)
		}
		val singleResult = result.singleResult
		if (singleResult != null) {
			return (singleResult as Number).toInt()
		} else {
			throw PublicIdNotFoundException(publicId = publicId)
		}
	}

}
