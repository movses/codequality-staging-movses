<html>
  <head>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/vue/2.5.16/vue.min.js"></script>
  </head>
  <body>
    <!--
		Generate a webhook.site URL to listen for callback. 
		Observe the callback generated with the PoC.
	
		PoC: 
		./vue-styleinjection.html?style=background-image:url(https://webhook.site/c7dd3b1d-0d53-4815-a09f-19a7d03536fd)
		
	-->

    <div id="app">
    <!-- ruleid: AIK_vue_unsafe_attribute_binding -->
      <a :style="userinput">COlouRFuL</a>
      <!-- ok: AIK_vue_unsafe_attribute_binding -->
      <a :style="{ color: userProvidedColor, background: userProvidedBackground}"> click me </a>
    </div>

    <div id="app">
      <!-- ok: AIK_vue_unsafe_attribute_binding -->
      <a :style="sanitizeHtml(userinput)">COlouRFuL</a>
    </div>

<!-- todoruleid: AIK_vue_unsafe_attribute_binding -->
    <script>
      var app = new Vue({
        el: "#app",
        data: {
          userinput: "color:red;font-family:consolas",
        },
        created() {
          // getting from URL parameter.
          let uri = window.location.search.substring(1);
          let params = new URLSearchParams(uri);
          s = params.get("style");

          if (s) {
            console.log("style: " + s);
    <!-- ruleid: AIK_vue_unsafe_attribute_binding -->
            this.$data.userinput = s;
          }
        },
      });
    </script>

    <div id="app">
    <!-- ruleid: AIK_vue_unsafe_attribute_binding -->
      <a v-bind:href="returnUrl">Visit Link</a>
    </div>

    <div id="app">
      <!-- ok: AIK_vue_unsafe_attribute_binding -->
      <a v-bind:href="sanitizeHTML(returnUrl)">Visit Link</a>
    </div>

<!-- todoruleid: AIK_vue_unsafe_attribute_binding -->
    <script>
      var app = new Vue({
        el: "#app",
        data: {
          returnUrl: "./home",
        },
        created() {
          // getting from URL parameter.
          let uri = window.location.search.substring(1);
          let params = new URLSearchParams(uri);
          u = params.get("returnUrl");

          if (u) {
            console.log("returnUrl: " + u);
            // ruleid: AIK_vue_unsafe_attribute_binding
            this.$data.returnUrl = u;
          }
        },
      });
    </script>

<div id="app">
<!-- ruleid: AIK_vue_unsafe_attribute_binding -->
   <a :href="returnUrl">Visit Link</a>
</div>

<!-- todoruleid: AIK_vue_unsafe_attribute_binding -->
    <script>
      var app = new Vue({
        el: "#app",
        data: {
          returnUrl: "./home",
        },
        created() {
          // getting from URL parameter.
          let uri = window.location.search.substring(1);
          let params = new URLSearchParams(uri);
          u = params.get("returnUrl");

          if (u) {
            console.log("returnUrl: " + u);
            // ruleid: AIK_vue_unsafe_attribute_binding
            this.$data.returnUrl = u;
          }
        },
      });
    </script>

    <template>
      <div>
        <!-- ruleid: AIK_vue_unsafe_attribute_binding -->
        <a :href="link.url">Continue</a>
      </div>
    </template>
<!-- todoruleid: AIK_vue_unsafe_attribute_binding -->
    <script setup>
      import { ref, onMounted } from "vue";
      import axios from "axios";

      const link = ref({});

      onMounted(async () => {
        const res = await axios.get("/api/link");
        // ruleid: AIK_vue_unsafe_attribute_binding
        link.value = res.data;
      });
    </script>

    <template>
<!-- ruleid: AIK_vue_unsafe_attribute_binding -->
      <a :href="redirect">Continue</a>
    </template>

    <script>
      import { ref } from "vue";
      const params = new URLSearchParams(window.location.search);
        // ruleid: AIK_vue_unsafe_attribute_binding
      var redirect = ref(params.get("redirect"));
    </script>
  </body>
</html>