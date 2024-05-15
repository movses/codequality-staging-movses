class Post
  include Mongoid::Document

  def safe_find
    # Ususal NoSQL injection is not possible in rails.
    # Rails params are not a hash, so passing params
    # directly to find is safe. S
    #
    # ok: AIK_ruby_mongo_rce
    Post.find(params[:id])
  end

  # MongoDB supports the execution of JavaScript code for certain server-side operations: 
  # mapReduce, $where, $accumulator, and $function. 
  # https://www.mongodb.com/docs/manual/administration/security-checklist/#arrow-run-mongodb-with-secure-configuration-options

  def where
    # ruleid: AIK_ruby_mongo_rce
    Post.find("$where" => "id = #{params[:id]}")
    # ruleid: AIK_ruby_mongo_rce
    Post.find({ members: {"$where" => "id = #{params[:id]}" })
    # ok: AIK_ruby_mongo_rce
    Post.find("$where" => "id = 1")
  end

  def map_reduce
    # %Q syntax for string literals
    map_safe = %Q{
      function() {
        emit(this.name, { likes: this.likes });
      }
    }

    reduce_unsafe = %Q{
      #{params[:id]}
      function() {
        emit(this.name, { likes: this.likes });
      }
    }

    # ruleid: AIK_ruby_mongo_rce
    Post.where(:likes.gt => 100).map_reduce(map_safe, reduce_unsafe).out(inline: 1)
    # ok: AIK_ruby_mongo_rce
    Post.where(:likes.gt => 100).map_reduce(map_safe, map_safe).out(inline: 1)
  end
end