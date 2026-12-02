import Handlebars from "handlebars";
import fs from "fs/promises";

function interpolateString(
	template: string,
	variables: Record<string, unknown>,
): string {
	try {
		// ruleid: AIK_js_server_side_template_injection
		const compiled = Handlebars.compile(template, { noEscape: true });
		return compiled(variables);
	} catch {
		return template;
	}
}

function renderTemplate(
	template: string,
	variables: Record<string, unknown>,
): string {
	// ruleid: AIK_js_server_side_template_injection
	const compiled = Handlebars.compile(template, {
		strict: false,
	});
	return compiled(variables);
}

class Mailer {
	private async compileTemplateFromFile(
		templatePath: string,
		values: object,
	): Promise<string> {
		const templateContent = await fs.readFile(templatePath, "utf-8");
		// ok: AIK_js_server_side_template_injection
		const compiledTemplate = Handlebars.compile(templateContent);
		return compiledTemplate(values);
	}

	private renderSubject(
		template: string,
		variables: Record<string, unknown>,
	): string {
		return this.renderTemplate(template, variables);
	}
}

function preview(req) {
	// ruleid: AIK_js_server_side_template_injection
	return ejs.compile(req.body.template.trim());
}

function trustedTemplate(variables: Record<string, unknown>): string {
	// ok: AIK_js_server_side_template_injection
	const compiled = Handlebars.compile("Hello {{name}}");
	return compiled(variables);
}

function optionsAreNotTheTemplate(options: { strict?: boolean }): string {
	// ok: AIK_js_server_side_template_injection
	return Handlebars.compile("Hello {{name}}", options);
}