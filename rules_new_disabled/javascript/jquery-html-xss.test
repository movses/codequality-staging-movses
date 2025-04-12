(function ($) {

  function bad1() {
    var content = '<div>' + window.location.hash + '</div>';
    // ruleid: AIK_jquery-insecure-method
    $( "div" ).html( content );
  }

  function bad2() {
    // ruleid: AIK_jquery-insecure-method
    $( userInput ).appendTo( "#foo" );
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

  function bad5(userInput) {
    // ruleid: AIK_jquery-insecure-method
    $( ".inner" ).wrap( "<div class='new'>" + userInput + "</div>" );
    // ruleid: AIK_jquery-insecure-method
    $( "p" ).wrapAll(userInput);
  }


  function bad6() {
    $.get(
      `/foo/${x}`,
      (response) => {
        let select = $('foo')
        for (let d of response.data) {
            let bar = $(new Data(d))
            // ruleid: AIK_jquery-insecure-method
            select.append(bar)
        }
      }
    );
  }

  function ok1() {
    const item = '<div></div>';
    // ok: AIK_jquery-insecure-method
    $( ".inner" ).wrap(item);
  }

  function ok2(userInput) {
    // ok: AIK_jquery-insecure-method
    $( "div" ).html( '<div></div>' );
  }

  function ok3(userInput) {
    jQuery(document).ready(function($){
      // ok: AIK_jquery-insecure-method
      $('<input type="checkbox"/>').prependTo('.checklist-box li');
    });
  }

  function ok4(userInput) {
      // ok: AIK_jquery-insecure-method
      var url = this.prependRestapi(userInput);
      fooBar(url);
  }

})(jQUery);
