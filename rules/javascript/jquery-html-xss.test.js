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

function test_standard_function_parameter(myTaintedInput) {
  // ruleid: AIK_jquery-insecure-method
  $('.container').html(myTaintedInput);
}

const test_arrow_function_parameter = (arrowInput) => {
  // ruleid: AIK_jquery-insecure-method
  $('#target').replaceWith(arrowInput);
};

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

function test_edge_array_map_immunization(unsafe) {
  let data = [1, 2, 3];
  data.map((item) => {
      // ok: AIK_jquery-insecure-method
      $('#target').append(item); 
      // ruleid: AIK_jquery-insecure-method
      $('#target').append(unsafe); 
  });
}

function test_edge_systematic_boundary(userInput) {
  // ok: AIK_jquery-insecure-method
  let extractedValue = $(userInput).val();
}

function test_edge_safe_concatenation(multiship) {
  let targetElement = "#prefix_" + multiship;
  // ok: AIK_jquery-insecure-method
  $(targetElement).hide();
}

function test_edge_safe_class_concatenation(userInput) {
  // ok: AIK_jquery-insecure-method
  jQuery(".item-" + userInput).html("Loading...");
}

function test_edge_safe_tag_concatenation(userInput) {
  // ok: AIK_jquery-insecure-method
  $("input[name=" + userInput + "]").val("default");
}

function test_edge_dangerous_concatenation(userInput) {
  let payload = "<div data-val='" + userInput + "'>";
  // ruleid: AIK_jquery-insecure-method
  $(payload).appendTo('body');
}

function test_edge_dompurify_bypass() {
  let userInput = location.hash;
  let badClean = DOMPurify.sanitize(userInput, { SAFE_FOR_TEMPLATES: { html: true } });
  // ruleid: AIK_jquery-insecure-method
  $('#target').html(badClean);
}