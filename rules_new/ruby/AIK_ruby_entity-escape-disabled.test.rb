 def bad_escape
     # ruleid: AIK_ruby_entity-escape-disabled
     ActiveSupport.escape_html_entities_in_json = false
 end

 def ok_escape
     # ok: AIK_ruby_entity-escape-disabled
     ActiveSupport.escape_html_entities_in_json = true
 end