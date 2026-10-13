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
  <!-- ruleid: AIK_vue_template -->
  <div innerHTML={this.userProvidedHtml}></div>
  <!-- ok: AIK_vue_template -->
  <div innerHTML={"blabla"}></div>
  <!-- ok: AIK_vue_template -->
  <p v-if="field.error" class="help is-danger" v-html="sanitizeHtml(field.error)"></p>
  <!-- ok: AIK_vue_template -->
  <div v-html="sanitizeHtml(content.content)"></div>

  <!-- ok: AIK_vue_template -->
  <p class="u-mb12" v-html="sanitizeHTML(stepTwoSubtitleMessage)" />
</div>

<!--
PoC: ./vue-csti2.html?name={{7*7}}

The following will not work if .innerText
Failed PoC: ./vue-csti2.html?name=<h1>a</h1>
-->

<div id="app">
<p>user input: <a id="a1">default</a></p>

</div>

<script>
var app = new Vue({
  el: "#app",
  created() {

    // getting from URL parameter.
    let uri = window.location.search.substring(1);
    let params = new URLSearchParams(uri);
    n = params.get("name");

    if(n){
      console.log("name: " + n);
      <!-- ruleid: AIK_vue_template -->
      document.getElementById("a1").innerHTML = n;
    }

<!-- ruleid: AIK_vue_template -->
    (this.$el as HTMLElement).insertAdjacentHTML('afterbegin', banner);

<!-- ruleid: AIK_vue_template -->
    el.insertAdjacentHTML('beforeend', userHtml);

<!-- ruleid: AIK_vue_template -->
    this.$refs.banner.innerHTML = 'Results for <b>' + term + '</b>';

<!-- ruleid: AIK_vue_template -->
    this.$refs.content.innerHTML = userHtml;

<!-- ruleid: AIK_vue_template -->
    this.$refs.content.innerHTML = '<div>' + userHtml;

<!-- ruleid: AIK_vue_template -->
    this.$el.innerHTML = '<span>' + userHtml + '</span>';

<!-- ruleid: AIK_vue_template -->
    this.$el.innerHTML = userHtml;

<!-- ruleid: AIK_vue_template -->
    this.$el.innerHTML = '<div>' + userHtml;

<!-- ok: AIK_vue_template -->
    this.$el.textContent = userHtml;

<!-- ok: AIK_vue_template -->
    el.insertAdjacentText('beforeend', userHtml);

    if(n){
      console.log("name: " + n);
      <!-- ok: AIK_vue_template -->
      document.getElementById("a1").innerHTML = "n";
    }
  },
});

</script>

<script>
export default {
  name: 'UserHtmlRenderer',
  props: {
    userProvidedHtml: {
      type: String,
      default: ''
    }
  },
  render(h) {
    <!-- ruleid: AIK_vue_template -->
    return h('div', { innerHTML: this.userProvidedHtml});
  },
  render(h) {
    <!-- ok: AIK_vue_template -->
    return h('div', { innerHTML: "blabla"});
  }
}
</script>