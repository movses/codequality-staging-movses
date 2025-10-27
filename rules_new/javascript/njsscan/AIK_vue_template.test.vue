<div>
  <!-- ruleid: AIK_vue_template -->
  <span dir="auto" class="markdown" v-html="entry.post"></span>
  <!-- ok: AIK_vue_template -->
  <span dir="auto" class="markdown">{{entry.post}}</span>
  <!-- ok: AIK_vue_template -->
  <span dir="auto" class="markdown" v-html="sanitizeHtml(entry.post)"></span>
  <!-- ok: AIK_vue_template -->
  <span dir="auto" class="markdown" v-html='sanitizeHtml(entry.post)'></span>
</div>
