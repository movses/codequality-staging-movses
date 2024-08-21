class BaseController < ActionController::Base
  def test_redirect
    output = params[:output]
    #ruleid: AIK_ruby_BRAKE0014
    system("gs -dPDFA=2 -dBATCH -dNOPAUSE -dNOOUTERSAVE -dUseCIEColor #{color_process} -sDEVICE=pdfwrite -dPDFACompatibilityPolicy=1 -sOutputFile=#{output.path} #{input.path}")
    #ruleid: AIK_ruby_BRAKE0014
    system "sfdisk --print-id #{output} 1 | grep 8e"
    #ruleid: AIK_ruby_BRAKE0014
    `cd #{tempdir}; zip #{output} *.xml *.pdf`
    #ruleid: AIK_ruby_BRAKE0014
    output = `#{params[:output]} 2>&1`.chomp
    #ruleid: AIK_ruby_BRAKE0014
    output = `#{cookies[:output]} 2>&1`
    #ruleid: AIK_ruby_BRAKE0014
    output = `#{cookies.signed[:user_id]} 2>&1`
    #ruleid: AIK_ruby_BRAKE0014
    output = `#{request.env[:output]} 2>&1`
  end

  def test_calls(user_input)
    # ruleid: AIK_ruby_BRAKE0014
    result = `foo #{user_input} bar`

    # ruleid: AIK_ruby_BRAKE0014
    result2 = %x{foo #{user_input} bar}

    # ruleid: AIK_ruby_BRAKE0014
    cmd = `foo #{user_input} bar #{smth_else}`

    # ok: AIK_ruby_BRAKE0014
    smth = `ls testdir`.split[1]

    # ok: AIK_ruby_BRAKE0014
    ok_cmd = `echo oops && exit 99`

    hardcode = "testdir"
    # ok: AIK_ruby_BRAKE0014
    ok_cmd2 = %{ls #{hardcode} -lah}

  end
  
end