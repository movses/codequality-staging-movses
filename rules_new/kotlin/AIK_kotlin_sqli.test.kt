package com.example.demo.controller

import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.PostMapping
import org.springframework.web.bind.annotation.resBody
import org.springframework.web.bind.annotation.RequestBody
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController
import org.springframework.jdbc.core.JdbcTemplate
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

}
