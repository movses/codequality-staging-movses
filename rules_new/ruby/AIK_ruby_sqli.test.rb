  def test_where
    # ruleid: AIK_ruby_check-sql
    query = "SELECT * FROM articles WHERE id = AND author_id = " + params[:name]
    # ruleid: AIK_ruby_check-sql
    query = "select * FROM articles WHERE id = AND author_id = " + "something else" + params[:name]
    # ruleid: AIK_ruby_check-sql
    query = "DELETE * FROM articles WHERE id = AND author_id = " << cookies[:name]
    # ruleid: AIK_ruby_check-sql
    query = "INSERT * FROM articles WHERE id = AND author_id = " << "something else" << cookies[:name]
    # ruleid: AIK_ruby_check-sql
    query = "insert * FROM articles WHERE id = AND author_id = #{ request.env[:name] }"
  end

  def test_where_2 user_input
    # ruleid: AIK_ruby_check-sql
    query = "delete * FROM articles WHERE id = AND author_id = " + user_input
  end

  def test_where_21(user_input)
    # ruleid: AIK_ruby_check-sql
    query = "call * FROM articles WHERE id = AND author_id = " + user_input
  end

  def test_where_22(user_input="test")
    # ruleid: AIK_ruby_check-sql
    query = "REPLACE INTO * FROM articles WHERE id = AND author_id = " + user_input
  end

  def test_where_23(user_input:)
    # ruleid: AIK_ruby_check-sql
    query = "SELECT * FROM articles WHERE id = AND author_id = " + user_input
  end

  def test_where_24(user_input: 10)
    # ruleid: AIK_ruby_check-sql
    query = "SELECT * FROM articles WHERE id = AND author_id = " + user_input
  end

  def self.test_where_3 user_input:
    # ruleid: AIK_ruby_check-sql
    query = "SELECT * FROM articles WHERE id = AND author_id = " + user_input
    # ruleid: AIK_ruby_check-sql
    "SELECT * FROM articles WHERE id = AND author_id = ".concat(user_input)
    # ruleid: AIK_ruby_check-sql
    user_input.prepend( "SELECT * FROM articles WHERE id = AND author_id = ")
    query = "SELECT * FROM articles WHERE id = AND author_id = "
    # ruleid: AIK_ruby_check-sql
    query += user_input
    # ruleid: AIK_ruby_check-sql
    query2 = query + user_input
    # ruleid: AIK_ruby_check-sql
    query3 = query << user_input
  end

  def self.test_where_31 user_input:
    # ok: AIK_ruby_check-sql
    query = "SELECT * FROM articles WHERE id = AND author_id = " + user_input.to_i
    # ok: AIK_ruby_check-sql
    "SELECT * FROM articles WHERE id = AND author_id = ".concat(user_input.to_f)
    # ok: AIK_ruby_check-sql
    user_input.to_h.prepend( "SELECT * FROM articles WHERE id = AND author_id = ")
    query = "SELECT * FROM articles WHERE id = AND author_id = "
    # ok: AIK_ruby_check-sql
    query += user_input.to_h
    # ok: AIK_ruby_check-sql
    query2 = query + user_input.to_c
  end

  def self.test_where_32 user_input:
    # ok: AIK_ruby_check-sql
    query = "SELECT * FROM articles WHERE id = AND author_id = " + user_input.map(&:to_i)
    # ok: AIK_ruby_check-sql
    "SELECT * FROM articles WHERE id = AND author_id = ".concat(user_input.map(&:to_f))
    # ok: AIK_ruby_check-sql
    user_input.map(&:to_h).prepend( "SELECT * FROM articles WHERE id = AND author_id = ")
    query = "SELECT * FROM articles WHERE id = AND author_id = "
    # ok: AIK_ruby_check-sql
    query += user_input.map(&:to_h)
    # ok: AIK_ruby_check-sql
    query2 = query + user_input.map(&:to_c)
  end

  def self.test_where_33 user_input:
    # ok: AIK_ruby_check-sql
    query = "SELECT * FROM articles WHERE id = AND author_id = " + ActiveRecord::Base.sanitize(user_input)
    # ok: AIK_ruby_check-sql
    query = "SELECT * FROM articles WHERE id = AND author_id = " + user_input.day
    # ok: AIK_ruby_check-sql
    query = "SELECT * FROM articles WHERE id = AND author_id = " + user_input.month
    # ok: AIK_ruby_check-sql
    query = "SELECT * FROM articles WHERE id = AND author_id = " + user_input.hour
    # ok: AIK_ruby_check-sql
    query = "SELECT * FROM articles WHERE id = AND author_id = " + user_input.localTime
    # ok: AIK_ruby_check-sql
    query = "SELECT * FROM articles WHERE id = AND author_id = " + user_input.strftime("%Y-%m-%d")
    # ok: AIK_ruby_check-sql
    query = "SELECT * FROM articles WHERE id = AND author_id = " + conn.quote(user_input)
  end

  def self.find_latest_measurement(patient_id, code, code_type)
    conn.select_values("SELECT `id` " +
                     "FROM `measurements` " +
                    # ok: AIK_ruby_check-sql
                     "WHERE `patient_id` = #{conn.quote(patient_id)} AND ")
  end