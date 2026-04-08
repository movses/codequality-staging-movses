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