const Handlebars = require("handlebars");
const ejs = require("ejs");
const pug = require("pug");
const fs = require("fs");

function preview(req, res) {
	// ruleid: AIK_js_server_side_template_injection
	const template = Handlebars.compile(req.body.template);
	// ok: AIK_js_server_side_template_injection
	const html = template({
		user: req.body.user,
	});
	res.send(html);
}

const formatTemplate = ({ template, variables, vendorName, rating, orgName }) => {
	// ruleid: AIK_js_server_side_template_injection
	const handlebarsTemplate = Handlebars.compile(template);
	// ok: AIK_js_server_side_template_injection
	return handlebarsTemplate({ ...variables, vendorName, rating, orgName });
};

function render(template, data) {
	// ruleid: AIK_js_server_side_template_injection
	return Handlebars.compile(template)(data);
}

function compileWithOptions(template, options) {
	// ruleid: AIK_js_server_side_template_injection
	return Handlebars.compile(template, options);
}

function onlyOptions(options) {
	// ok: AIK_js_server_side_template_injection
	return Handlebars.compile("Hello {{name}}", options);
}

function literalTemplate() {
	// ok: AIK_js_server_side_template_injection
	return Handlebars.compile("Hello {{name}}");
}

async function compileTemplateFromFile(templatePath, values) {
	const templateContent = await fs.readFile(templatePath, "utf-8");
	// ok: AIK_js_server_side_template_injection
	const compiledTemplate = Handlebars.compile(templateContent);
	return compiledTemplate(values);
}

function renderEjs(req, res) {
	// ruleid: AIK_js_server_side_template_injection
	return ejs.compile(req.query.template);
}

function renderPug(name, data) {
	// ruleid: AIK_js_server_side_template_injection
	return pug.compile(name)(data);
}
