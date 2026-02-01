<div>
  <!-- ruleid: AIK_vue_template -->
  <span dir="auto" class="markdown" v-html="entry.post"></span>
  <!-- ok: AIK_vue_template -->
  <span dir="auto" class="markdown">{{entry.post}}</span>
  <!-- ok: AIK_vue_template -->
  <span dir="auto" class="markdown" v-html="sanitizeHtml(entry.post)"></span>
  <!-- ok: AIK_vue_template -->
  <span dir="auto" class="markdown" v-html='sanitizeHtml(entry.post)'></span>

  <!-- autofix samples -->
  <!-- ok: AIK_vue_template -->
  <small class="form-text" v-if="systemDescription(configuring)" v-html="sanitizeHtml(systemDescription(configuring))" > </small>

  <div id="app">
<!-- ruleid: AIK_vue_template -->		
		<p>user input: {{{ userinput }}}</p>
	</div>

  <!-- ok: AIK_vue_template -->
  <p v-if="field.error" class="help is-danger" v-html="sanitizeHtml(field.error)"></p>
  <!-- ok: AIK_vue_template -->
  <div v-html="sanitizeHtml(content.content)"></div>

  <!-- ok: AIK_vue_template -->
  <p class="u-mb12" v-html="sanitizeHTML(stepTwoSubtitleMessage)" />
</div>
