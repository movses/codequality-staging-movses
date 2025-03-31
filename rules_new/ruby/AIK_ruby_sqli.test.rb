  def test_where
    # ruleid: AIK_ruby_check-sql
    query = "SELECT * FROM articles WHERE id = AND author_id = " + params[:name]
    # ruleid: AIK_ruby_check-sql
    query = "SELECT * FROM articles WHERE id = AND author_id = " << cookies[:name]
    # ruleid: AIK_ruby_check-sql
    query = "SELECT * FROM articles WHERE id = AND author_id = #{request.env[:name]}"
  end