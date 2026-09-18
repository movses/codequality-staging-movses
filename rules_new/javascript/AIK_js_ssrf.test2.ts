app.get('/requests', (req, res) => {
	const url = req.query.url;
	if (!url) {
		res.send('Error: URL parameter is required');
		return;
	}
	const http = require('http');
	// ruleid: AIK_js_ssrf
	http.get(url, (response) => {
		let data = '';
		response.on('data', (chunk) => {
			data += chunk;
		});
		response.on('end', () => {
			res.send(`Response from ${url}: ${data}`);
		});
	}).on('error', (error) => {
		res.send(`Error: ${error.message}`);
	});
});

app.get('/requests', (req, res) => {
	const url = req.query.url;
	if (!url) {
		res.send('Error: URL parameter is required');
		return;
	}
	const http = require('https');
	// ruleid: AIK_js_ssrf
	http.get(url, (response) => {
		let data = '';
		response.on('data', (chunk) => {
			data += chunk;
		});
		response.on('end', () => {
			res.send(`Response from ${url}: ${data}`);
		});
	}).on('error', (error) => {
		res.send(`Error: ${error.message}`);
	});
});

app.get('/requests', (req, res) => {
	const url = req.query.url;
	if (!url) {
		res.send('Error: URL parameter is required');
		return;
	}
	const http = require('node:http');
	// ruleid: AIK_js_ssrf
	http.get(url, (response) => {
		let data = '';
		response.on('data', (chunk) => {
			data += chunk;
		});
		response.on('end', () => {
			res.send(`Response from ${url}: ${data}`);
		});
	}).on('error', (error) => {
		res.send(`Error: ${error.message}`);
	});
});

app.get('/requests', async (req, res) => {
	const url = req.query.url;
	if (!url) {
		res.send('Error: URL parameter is required');
		return;
	}
	// ruleid: AIK_js_ssrf
	const response = await fetch(url);
	const data = await response.text();
	res.send(`Response from ${url}: ${data}`);
});