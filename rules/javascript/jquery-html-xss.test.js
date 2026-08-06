function bad1() {
  var content = '<div>' + window.location.hash + '</div>';
  // ruleid: AIK_jquery-insecure-method
  $( "div" ).html( content );
}

function bad2() {
  var userInput = new URLSearchParams(window.location.search).get('q');
  // ruleid: AIK_jquery-insecure-method
  $( userInput ).appendTo( "#foo" );
}

function bad3_constructor() {
  var payload = document.referrer;
  // ruleid: AIK_jquery-insecure-method
  $(payload).find('.child');
}

function bad4() {
  // ruleid: AIK_jquery-insecure-method
  $('<div>' + window.location.hash + '</div>').insertBefore( ".inner" );
  // ruleid: AIK_jquery-insecure-method
  $('.inner').prepend(window.location.hash);

  function test() {
      // ruleid: AIK_jquery-insecure-method
      jQuery.globalEval('<div>' + window.location.hash + '</div>', {
      nonce: "nonce-2726c7f26c"
      } );
  }
}

function bad5() {
  var userInput = window.name;
  // ruleid: AIK_jquery-insecure-method
  $( ".inner" ).wrap( "<div class='new'>" + userInput + "</div>" );
  // ruleid: AIK_jquery-insecure-method
  $( "p" ).wrapAll(userInput);
}

function bad6() {
  $.get(
      `/foo/data`,
      (response) => {
      let select = $('#foo');
      // ruleid: AIK_jquery-insecure-method
      select.append(response.data);
      }
  );
}

function ok1() {
  const item = '<div></div>';
  // ok: AIK_jquery-insecure-method
  $( ".inner" ).wrap(item);
}

function ok2() {
  // ok: AIK_jquery-insecure-method
  $( "div" ).html( '<div></div>' );
}

function ok3() {
  jQuery(document).ready(function($){
      // ok: AIK_jquery-insecure-method
      $('<input type="checkbox"/>').prependTo('.checklist-box li');
  });
}

function ok4_safe_method() {
  var userInput = location.hash;
  // ok: AIK_jquery-insecure-method
  $('#target').text(userInput);
}

function ok5_sanitizer() {
  var userInput = location.search;
  var clean = DOMPurify.sanitize(userInput);
  // ok: AIK_jquery-insecure-method
  $('#target').html(clean);
}

function ok6_type_cast() {
  // ok: AIK_jquery-insecure-method
  var id = parseInt(location.hash.substring(1));
  $('#target').append(id);
}

function test_window_location_prop() {
  // ruleid: AIK_jquery-insecure-method
  $('#target').html(window.location.hash);
  // ruleid: AIK_jquery-insecure-method
  $('#target').html(window.location.search);
}

function test_document_location_prop() {
  // ruleid: AIK_jquery-insecure-method
  $('#target').append(document.location.pathname);
}

function test_self_location_prop() {
  // ruleid: AIK_jquery-insecure-method
  $(self.location.href).appendTo('body');
}

function test_parent_location_prop() {
  const prepend = parent.location.hash;
  // ruleid: AIK_jquery-insecure-method
  $('body').prepend(prepend);
}

function test_global_document_uri() {
  // ruleid: AIK_jquery-insecure-method
  $('#target').html(window.document.documentURI);
}

function test_direct_location_prop() {
  // ruleid: AIK_jquery-insecure-method
  $('#target').html(location.search);
}

function test_append_to_target_sink() {
  const target = window.location.hash;
  // ruleid: AIK_jquery-insecure-method
  $('<div/>').appendTo(target);
}

function test_safe_global_property() {
  // ok: AIK_jquery-insecure-method
  $('#target').html(window.location.hostname);
}

function test_safe_direct_property() {
  // ok: AIK_jquery-insecure-method
  $('#target').html(location.origin);
}

function test_unrelated_hash() {
  const router = { hash: "some_route" };
  // ok: AIK_jquery-insecure-method
  $('#target').html(router.hash);
}

function test_safe_dom_properties() {
  // ok: AIK_jquery-insecure-method
  $('#target').html(document.title);
}

function test_user_was_right_safe_prop() {
  // ok: AIK_jquery-insecure-method
  $('#target').html(location.hostname);
}

function test_user_was_right_dangerous_prop() {
  // ruleid: AIK_jquery-insecure-method
  $('#target').append(location.pathname);
}

function test_document_location_safe_prop() {
  // ok: AIK_jquery-insecure-method
  $(document.location.origin).appendTo('.container');
}

function test_document_location_dangerous_prop() {
  // ruleid: AIK_jquery-insecure-method
  $('.container').prepend(document.location.search);
}

function test_global_safe_prop_sanitized() {
  // ok: AIK_jquery-insecure-method
  $('#target').html(window.location.protocol);
}

function test_global_dangerous_prop() {
  // ruleid: AIK_jquery-insecure-method
  $('#target').html(window.location.hash);
}

function test_dom_read_val_source() {
  let userInput = $('#user-input').val();
  // ruleid: AIK_jquery-insecure-method
  $('.output').html(userInput);
}

function test_dom_read_html_source() {
  let existingContent = $('.raw-data').html();
  // ruleid: AIK_jquery-insecure-method
  $('.dashboard').append(existingContent);
}

function test_dom_read_safe_sink() {
  let userInput = $('#user-input').val();
  // ok: AIK_jquery-insecure-method
  $('.output').text(userInput);
}

function test_setter_not_source() {
  let ignored = $('#user-input').val("default");
  // ok: AIK_jquery-insecure-method
  $('.output').html(ignored);
}

function test_attr_href_sink() {
  let url = new URLSearchParams(window.location.search).get('next');
  // ruleid: AIK_jquery-insecure-method
  $('a.redirect').attr('href', url);
}

function test_attr_event_handler_sink() {
  let payload = document.referrer;
  // ruleid: AIK_jquery-insecure-method
  $('button').attr('onmouseover', payload);
}

function test_attr_safe_attribute() {
  let userId = location.hash;
  // ok: AIK_jquery-insecure-method
  $('div').attr('data-id', userId);
}

function test_prop_innerhtml_sink() {
  let payload = window.name;
  // ruleid: AIK_jquery-insecure-method
  $('#target').prop('innerHTML', payload);
}

function test_prop_safe_property() {
  let isChecked = location.search.includes('true');
  // ok: AIK_jquery-insecure-method
  $('#checkbox').prop('checked', isChecked);
}

function test_function_param_to_safe_sink(myInput) {
  // ok: AIK_jquery-insecure-method
  $('.container').text(myInput);
}

function test_replacewith_sink() {
  // ruleid: AIK_jquery-insecure-method
  $('.old-element').replaceWith(location.hash);
}

function test_sanitizer_number() {
  // ok: AIK_jquery-insecure-method
  let safeNum = Number(location.hash.substring(1));
  $('#target').append(safeNum);
}

function test_sanitizer_htmlescape() {
  // ok: AIK_jquery-insecure-method
  let escaped = htmlEscape(window.name);
  $('div').html(escaped);
}

function test_sanitizer_attrescape() {
  // ok: AIK_jquery-insecure-method
  let url = attrEscape(document.URL);
  $('a').attr('href', url);
}

function test_full_location_object() {
  // ruleid: AIK_jquery-insecure-method
  $('#target').html(window.location);
}

function test_edge_callback_immunization() {
  $('.items').each(function(index, el) {
    // ok: AIK_jquery-insecure-method
      $(el).addClass('active'); 
  });
}

function test_edge_event_handler_immunization() {
  $('#btn').on('click', function(event) {
    // ok: AIK_jquery-insecure-method
      $(event.target).show();
  });
}

function test_edge_array_map_immunization() {
  let data = [1, 2, 3];
  data.map((item) => {
      // ok: AIK_jquery-insecure-method
      $('#target').append(item); 
  });
}

function test_edge_dompurify_bypass() {
  let userInput = location.hash;
  let badClean = DOMPurify.sanitize(userInput, { SAFE_FOR_TEMPLATES: { html: true } });
  // ruleid: AIK_jquery-insecure-method
  $('#target').html(badClean);
}

function test_document_cookie_source() {
  let userPrefs = document.cookie;
  // ruleid: AIK_jquery-insecure-method
  $('.user-dashboard').html(userPrefs);
}

function test_localstorage_source() {
  let themeData = localStorage.getItem('custom_theme');
  // ruleid: AIK_jquery-insecure-method
  $('head').append(themeData);
}

function test_sessionstorage_source() {
  let tempState = window.sessionStorage.getItem('draft');
  // ruleid: AIK_jquery-insecure-method
  $('a.draft-link').attr('href', tempState);
}

function test_storage_safe_sink() {
  let username = localStorage.getItem('username');
  // ok: AIK_jquery-insecure-method
  $('#user-greeting').text(username);
}

function test_postmessage_source() {
  window.addEventListener("message", function(event) {
    // ruleid: AIK_jquery-insecure-method
    $('#message-board').prepend(event.data);
  });
}

function test_postmessage_arrow_function() {
  window.addEventListener("message", (e) => {
    let payload = e.data.htmlContent;
    // ruleid: AIK_jquery-insecure-method
    $(payload).insertBefore('.content');
  });
}

function test_postmessage_sanitized() {
  window.addEventListener("message", function(event) {
    let clean = DOMPurify.sanitize(event.data);
    // ok: AIK_jquery-insecure-method
    $('#message-board').html(clean);
  });
}

function test_vanilla_value_source() {
  let rawInput = document.getElementById('search-bar').value;
  // ruleid: AIK_jquery-insecure-method
  $('.results-header').html("Results for: " + rawInput);
}

function test_vanilla_innerhtml_source() {
  let copiedContent = document.querySelector('.rich-text-editor').innerHTML;
  // ruleid: AIK_jquery-insecure-method
  $('#preview-pane').html(copiedContent);
}

function test_vanilla_textcontent_safe_sink() {
  let rawInput = document.getElementById('search-bar').value;
  // ok: AIK_jquery-insecure-method
  $('.results-header').text(rawInput);
}


function test_ajax_get_source() {
  $.get('/api/v1/user/profile', function(response) {
    // ruleid: AIK_jquery-insecure-method
    $('.profile-card').html(response.bioHtml);
  });
}

function test_ajax_post_source() {
  $.post('/api/v1/comments', data, function(res) {
    // ruleid: AIK_jquery-insecure-method
    $(res.newCommentHtml).appendTo('.comments-list');
  });
}

function test_ajax_options_source() {
  $.ajax({
    url: '/api/settings',
    success: function(data) {
      // ruleid: AIK_jquery-insecure-method
      $('body').append(data.injectedScript);
    }
  });
}

function test_ajax_promise_chain() {
  $.ajax({ url: '/api/v2/dashboard', method: 'GET' })
    .done((response, textStatus, jqXHR) => {
      let widgetHtml = response.data.widget;
      // ruleid: AIK_jquery-insecure-method
      $('.dashboard-grid').append(widgetHtml);
    })
    .fail((jqXHR, textStatus, errorThrown) => {
      let errorResponse = jqXHR.responseText;
      // ruleid: AIK_jquery-insecure-method
      $(errorResponse).insertBefore('.footer');
    });
}

async function test_ajax_async_await() {
  try {
    let response = await $.get('/api/v2/user-content');
    // ruleid: AIK_jquery-insecure-method
    $('#user-content-area').html(response.trustedHtml);
    
  } catch (err) {
    // ok: AIK_jquery-insecure-method
    $('#error-log').text(err.statusText);
  }
}

function test_ajax_safe_property_assignment() {
  $.get(
    '/api/v1/status', 
    function(response) {
    // ok: AIK_jquery-insecure-method
    $('#status-checkbox').prop('checked', response.isActive);
    // ruleid: AIK_jquery-insecure-method
    $('body').append(response.data);
  });
}

async function test_fetch_await_text_source() {
  let rawHtml = await (await fetch('/api/get-template')).text();
  // ruleid: AIK_jquery-insecure-method
  $('#target').html(rawHtml);
}

async function test_fetch_await_json_source() {
  let responseData = await (await fetch('/api/user-data')).json();
  // ruleid: AIK_jquery-insecure-method
  $('.container').append(responseData.injectedSnippet);
}

function test_fetch_promise_chain_function() {
  fetch('/api/content')
    .then(function(response) {
      return response.text();
    })
    .then(function(textData) {
      // ruleid: AIK_jquery-insecure-method
      $(textData).insertAfter('.header');
    });
}

function test_fetch_promise_chain_arrow() {
  fetch('/api/content')
    .then(res => res.json())
    .then(data => {
      // ruleid: AIK_jquery-insecure-method
      $('#output').prepend(data.markup);
    });
}

function test_xhr_responsetext_source() {
  let xhr = new XMLHttpRequest();
  xhr.open('GET', '/api/legacy-endpoint');
  xhr.onload = function() {
    let payload = xhr.responseText;
    // ruleid: AIK_jquery-insecure-method
    $('body').html(payload);
  };
  xhr.send();
}

function test_xhr_responsexml_source() {
  let xhr = new XMLHttpRequest();
  xhr.open('GET', '/api/xml-endpoint');
  xhr.onreadystatechange = function() {
    if (xhr.readyState === 4) {
      let xmlData = xhr.responseXML;
      // ruleid: AIK_jquery-insecure-method
      $(xmlData).appendTo('#xml-container');
    }
  };
  xhr.send();
}

function test_sanitizer_math_floor() {
  let unsafeInput = location.hash.substring(1);
  let safeNum = Math.floor(unsafeInput);
  // ok: AIK_jquery-insecure-method
  $('.counter').html(safeNum);
}

function test_sanitizer_math_round() {
  let unsafeInput = new URLSearchParams(window.location.search).get('id');
  let safeNum = Math.round(unsafeInput);
  // ok: AIK_jquery-insecure-method
  $('#id-display').append(safeNum);
}

function test_sanitizer_math_abs() {
  let offset = document.cookie;
  let safeOffset = Math.abs(offset);
  // ruleid: AIK_jquery-insecure-method
  $('div').prop('innerHTML', offset);
  // ok: AIK_jquery-insecure-method
  $('div').prop("innerHTML", safeOffset);
}

function test_sanitizer_encodeURIComponent() {
  let unsafeParam = window.name;
  let safeString = encodeURIComponent(unsafeParam);
  // ok: AIK_jquery-insecure-method
  $('a.dynamic-link').attr('href', '/redirect?url=' + safeString);
}

function test_sanitizer_encodeURI() {
  let unsafePath = document.URL;
  let safeUri = encodeURI(unsafePath);
  // ok: AIK_jquery-insecure-method
  $('a').attr('href', safeUri);
}

function test_sanitizer_escape() {
  let payload = document.cookie;
  let safeCookie = escape(payload);
  // ok: AIK_jquery-insecure-method
  $('.cookie-display').html(safeCookie);
}

// ok: AIK_jquery-insecure-method
$(function() {
    function WeirdStuff()
    {
        if(!$("#something").html())
        {
            $("#something").hide();
        }
    }
})

function WeirdStuff2() {
  // ok: AIK_jquery-insecure-method
  $(el).parents('label')[0].innerHTML = "Harmless";
}

function WeirdStuff3(){
  // ok: AIK_jquery-insecure-method
  val = jQuery( this ).val();
}

function WeirdStuff4(context) {
  // ok: AIK_jquery-insecure-method
  $(context).find('.something')[0].textContent;
};

function test_safe_url_prefix_concatenation() {
  var history_button = $(".historylink");
  // ok: AIK_jquery-insecure-method
  history_button.attr("href", "/faq/topic/" + $("#id_slug").val());
}

function test_safe_url_prefix_template() {
  var profile_link = $("#profile");
  let username = $('.user-input').val();
  // ok: AIK_jquery-insecure-method
  profile_link.attr("href", `https://trusted-site.com/user/${username}`);
}

function test_unsafe_url_no_prefix() {
  let untrustedUrl = $('#website-input').val();
  // ruleid: AIK_jquery-insecure-method
  $('a.dynamic').attr('href', untrustedUrl); 
}

function test_safe_dictionary_lookup() {
  const params = {
      options_show: {
          "view1": "<div>Safe View 1</div>",
          "view2": "<div>Safe View 2</div>"
      }
  };
  let userSelection = $('#select-view').val();
  
  // ok: AIK_jquery-insecure-method
  $(params.options_show[userSelection]).each(function (index, field) {
      console.log("Rendering");
  });
}

function test_safe_array_lookup() {
  const safeWidgets = ["<span>Widget A</span>", "<span>Widget B</span>"];
  // ok: AIK_jquery-insecure-method
  let $widget = $(safeWidgets[$('.widget-id-input').val()]);
}

function test_safe_dom_unwrapping_replacewith() {
  const $a = $(':header:not(h3) > a');
  // ok: AIK_jquery-insecure-method
  $a.replaceWith($a.html());
}

function test_safe_dom_unwrapping_html() {
  const $container = $('.wrapper');
  // ok: AIK_jquery-insecure-method
  $container.html($container.html().trim());
}

function test_unsafe_dom_transfer() {
  let text = $('.raw-data-island').html();
  const $div = $('<div>');
  // ruleid: AIK_jquery-insecure-method
  $div.html(text); 
}

function test_unsafe_val_to_html_transfer() {
  const $textarea = $('.comment-box');
  // ruleid: AIK_jquery-insecure-method
  $textarea.replaceWith($textarea.val()); 
}


function test_jquery_add_method_sink() {
  const untrustedData = window.name;
  const $existingList = $('.list-items');
  
  // ruleid: AIK_jquery-insecure-method
  const $newList = $existingList.add(untrustedData); 
}

function test_safe_constructor_template_literals() {
  const hashId = location.hash.substr(1);
  const paramClass = new URLSearchParams(window.location.search).get('theme');
  
  // ok: AIK_jquery-insecure-method
  const $safeId = $(`#${hashId}`);
  
  // ok: AIK_jquery-insecure-method
  const $safeClass = $(`.${paramClass}-wrapper`);
  
  // ok: AIK_jquery-insecure-method
  const $safeAttribute = $(`[data-id="${hashId}"]`);
}

function test_unsafe_constructor_template_literal() {
  const rawInput = location.hash.substr(1);
  
  // ruleid: AIK_jquery-insecure-method
  const $unsafeElement = $(`${rawInput}`); 
}

function test_url_search_params_source() {
  const params = new URLSearchParams(window.location.search);
  const userQuery = params.get('query');
  
  // ruleid: AIK_jquery-insecure-method
  $('.search-results').html(userQuery); 
}

function test_strict_safe_unwrapping() {
  const $headerLink = $('h2 > a');
  // ok: AIK_jquery-insecure-method
  $headerLink.replaceWith($headerLink.html());
  
  const $span = $('span.badge');
  // ok: AIK_jquery-insecure-method
  $span.html($span.html().trim());
}

function test_strict_unsafe_state_transfer() {
  let text = $('.hidden-data-island').html();
  const $div = $('<div>');
  
  // ruleid: AIK_jquery-insecure-method
  $div.html(text); 
  
  const $source = $('.source-div');
  const $target = $('.target-div');
  
  // ruleid: AIK_jquery-insecure-method
  $target.replaceWith($source.html()); 
}

function test_static_utility_sink() {
    let userPayload = new URLSearchParams(window.location.search).get('payload');

    // ruleid: AIK_jquery-insecure-method
    $.globalEval(userPayload); 
    
    // ruleid: AIK_jquery-insecure-method
    jQuery.getScript(userPayload);
}


function testArrayMap() {
  let payload = location.search.split("&");
  
  payload.map(item => {
      // ruleid: AIK_jquery-insecure-method
      $('#target').html(item);
  });

  payload.forEach(function(item) {
      // ruleid: AIK_jquery-insecure-method
      $('#target').append(item);
  });
}

function testChainedArrayMethods() {
  let rawInput = location.hash.substring(1); 
  let payloads = rawInput.split("&"); 
  
  payloads
      .filter(p => p.length > 0)
      .map(p => p.toUpperCase())
      .forEach(finalPayload => {
          // ruleid: AIK_jquery-insecure-method
          $('#target').html(finalPayload);
      });
}

function testArrayObjectDestructuring() {
  let dataStore = [
      { id: 1, content: "Safe Content" },
      { id: 2, content: window.name } // source
  ];

  dataStore.map(({ content }) => {
      // ruleid: AIK_jquery-insecure-method
      $('#target').html(content);
  });
}

function testRenamedDestructuringArrow() {
  let dataStore = [
      { id: 1, payload: location.search } 
  ];

  dataStore.forEach(({ payload: myTaintedVar }) => {
      // ruleid: AIK_jquery-insecure-method
      $('#target').html(myTaintedVar);
  });
}


function testMultipleDestructuredArguments() {
  let users = [
      { username: "admin", profileUrl: location.pathname } 
  ];

  users.forEach(({ username, profileUrl }) => {
      // ruleid: AIK_jquery-insecure-method
      $('#profile-link').attr("href", profileUrl);
      
      // ruleid: AIK_jquery-insecure-method
      $('#username-display').html(username); 
  });
}

function testSafeDestructuringNegative() {
  let safeStore = [
      { id: 1, msg: "Hello World" }
  ];

  safeStore.forEach(({ msg }) => {
      // ok: AIK_jquery-insecure-method
      $('#target').html(msg);
  });
}

function testNestedJQueryEach() {
  let storedConfig = localStorage.getItem("ui_config"); 
  let parsedConfig = JSON.parse(storedConfig); 
  let components = ['header', 'footer'];

  $.each(components, function(i, comp) {
      $.each(parsedConfig[comp].settings, function(key, val) {
          // ruleid: AIK_jquery-insecure-method
          $('#' + comp).append(val);
      });
  });
}

function testJQueryMapWithDOM() {
  let inputs = [location.pathname]; 

  let processedNodes = $.map(inputs, function(val, i) {
      return "<span>" + val.trim() + "</span>";
  });

  $.each(processedNodes, function(index, nodeHtml) {
      // ruleid: AIK_jquery-insecure-method
      $('.node-wrapper').html(nodeHtml);
  });
}

function testChainedPromiseTransformations() {
  fetch('https://api.example.com/user-data')
      .then(response => response.json()) 
      .then(data => {
          let bio = data.profile.bio;
          return bio.replace("foo", "bar"); 
      })
      .then(processedBio => {
          // ruleid: AIK_jquery-insecure-method
          $('#profile').html(processedBio);
      });
}

function testPromiseCatchBleed() {
  fetch('https://api.example.com/unstable-endpoint')
      .then(response => {
          if (!response.ok) {
              return response.text().then(text => {
                  throw new Error("Failed with: " + text);
              });
          }
          return response.json();
      })
      .catch(err => {
          // ruleid: AIK_jquery-insecure-method
          $('.error-banner').append(err.message);
      });
}

async function testMixedAsyncAwaitAndPromises() {
  let ajaxResponse = await $.ajax({ url: '/api/settings' }); 

  Promise.resolve(ajaxResponse)
      .then(res => res.custom_css)
      .then(cssString => {
          // ruleid: AIK_jquery-insecure-method
          $('head').append("<style>" + cssString + "</style>");
      });
}

function testJQueryArrowFunction() {
  let inputs = [location.hash]; 

  $.each(inputs, (index, val) => {
      // ruleid: AIK_jquery-insecure-method
      $('#target').html(val);
  });
}

function testCustomIterator() {
  let payloadObject = { data: location.search };
  
  payloadObject.myCustomLoop(function(item) {
      // ruleid: AIK_jquery-insecure-method
      $('#target').append(item);
  });
}

function testImplicitReturnArrow() {
  let payloads = location.search.split("&"); 
  let processed = payloads.map(p => p.trim());
  
  processed.forEach(finalPayload => {
      // ruleid: AIK_jquery-insecure-method
      $('#target').html(finalPayload);
  });
}

function testJQueryRenamedDestructuring() {
  let dataStore = [
      { id: 1, rawInput: location.hash } 
  ];

  $.each(dataStore, function(index, { rawInput: renamedTaint }) {
      // ruleid: AIK_jquery-insecure-method
      $('#target').html(renamedTaint);
      
  });
}

function testGenericMethodRenamedDestructuring() {
  let apiResponses = [
      { status: 200, unsafePayload: window.name } 
  ];
  
  apiResponses.forEach(function({ unsafePayload: myLocalVar }) {
      // ruleid: AIK_jquery-insecure-method
      $('#target').append(myLocalVar);
      
  });
}

// ok: AIK_jquery-insecure-method
$(function($) {
    var privateDataGoAway = {
        setup: function(mySetup, yourSetup) {
            function matchSetupDate() {
                if (mySetup.val() === '') {
                    mySetup.val(yourSetup.val());
                }
            }
        }
    };
}(jQuery));
