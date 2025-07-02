def foo
    # ruleid: AIK_ruby_path-traversal
    send_file File.join('some', 'path', params[:file][:path])

    # ruleid: AIK_ruby_path-traversal
    File.open("/tmp/#{params[:name]}")
    # ruleid: AIK_ruby_path-traversal
    File.open(params[:name])
    # ok: AIK_ruby_path-traversal
    File.open("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    Dir.open("/tmp/#{params[:name]}")
    # ok: AIK_ruby_path-traversal
    Dir.open("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    IO.open("/tmp/#{params[:name]}")
    # ok: AIK_ruby_path-traversal
    IO.open("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    Kernel.open("/tmp/#{params[:name]}")
    # ok: AIK_ruby_path-traversal
    Kernel.open("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    PStore.open("/tmp/#{params[:name]}")
    # ok: AIK_ruby_path-traversal
    PStore.open("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    Pathname.open("/tmp/#{params[:name]}")
    # ok: AIK_ruby_path-traversal
    Pathname.open("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    File.chdir("/tmp/#{params[:name]}")
    # ok: AIK_ruby_path-traversal
    File.chdir("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    Dir.chdir("/tmp/#{params[:name]}")
    # ok: AIK_ruby_path-traversal
    Dir.chdir("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    IO.chdir("/tmp/#{params[:name]}")
    # ok: AIK_ruby_path-traversal
    IO.chdir("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    Kernel.chdir("/tmp/#{params[:name]}")
    # ok: AIK_ruby_path-traversal
    Kernel.chdir("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    PStore.chdir("/tmp/#{params[:name]}")
    # ok: AIK_ruby_path-traversal
    PStore.chdir("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    Pathname.chdir("/tmp/#{params[:name]}")
    # ok: AIK_ruby_path-traversal
    Pathname.chdir("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    File.chroot("/tmp/#{params[:name]}")
    # ok: AIK_ruby_path-traversal
    File.chroot("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    Dir.chroot("/tmp/#{params[:name]}")
    # ok: AIK_ruby_path-traversal
    Dir.chroot("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    IO.chroot("/tmp/#{params[:name]}")
    # ok: AIK_ruby_path-traversal
    IO.chroot("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    Kernel.chroot("/tmp/#{params[:name]}")
    # ok: AIK_ruby_path-traversal
    Kernel.chroot("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    PStore.chroot("/tmp/#{params[:name]}")
    # ok: AIK_ruby_path-traversal
    PStore.chroot("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    Pathname.chroot("/tmp/#{params[:name]}")
    # ok: AIK_ruby_path-traversal
    Pathname.chroot("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    File.delete("/tmp/#{params[:name]}")
    # ok: AIK_ruby_path-traversal
    File.delete("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    Dir.delete("/tmp/#{params[:name]}")
    # ok: AIK_ruby_path-traversal
    Dir.delete("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    IO.delete("/tmp/#{params[:name]}")
    # ok: AIK_ruby_path-traversal
    IO.delete("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    Kernel.delete("/tmp/#{params[:name]}")
    # ok: AIK_ruby_path-traversal
    Kernel.delete("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    PStore.delete("/tmp/#{params[:name]}")
    # ok: AIK_ruby_path-traversal
    PStore.delete("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    Pathname.delete("/tmp/#{params[:name]}")
    # ok: AIK_ruby_path-traversal
    Pathname.delete("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    File.lchmod("/tmp/#{params[:name]}")
    # ok: AIK_ruby_path-traversal
    File.lchmod("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    Dir.lchmod("/tmp/#{params[:name]}")
    # ok: AIK_ruby_path-traversal
    Dir.lchmod("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    IO.lchmod("/tmp/#{params[:name]}")
    # ok: AIK_ruby_path-traversal
    IO.lchmod("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    Kernel.lchmod("/tmp/#{params[:name]}")
    # ok: AIK_ruby_path-traversal
    Kernel.lchmod("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    PStore.lchmod("/tmp/#{params[:name]}")
    # ok: AIK_ruby_path-traversal
    PStore.lchmod("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    Pathname.lchmod("/tmp/#{params[:name]}")
    # ok: AIK_ruby_path-traversal
    Pathname.lchmod("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    File.open("/tmp/#{params[:name]}")
    # ok: AIK_ruby_path-traversal
    File.open("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    Dir.open("/tmp/#{params[:name]}")
    # ok: AIK_ruby_path-traversal
    Dir.open("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    IO.open("/tmp/#{params[:name]}")
    # ok: AIK_ruby_path-traversal
    IO.open("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    Kernel.open("/tmp/#{params[:name]}")
    # ok: AIK_ruby_path-traversal
    Kernel.open("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    PStore.open("/tmp/#{params[:name]}")
    # ok: AIK_ruby_path-traversal
    PStore.open("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    Pathname.open("/tmp/#{params[:name]}")
    # ok: AIK_ruby_path-traversal
    Pathname.open("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    File.readlines("/tmp/#{params[:name]}")
    # ok: AIK_ruby_path-traversal
    File.readlines("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    Dir.readlines("/tmp/#{params[:name]}")
    # ok: AIK_ruby_path-traversal
    Dir.readlines("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    IO.readlines("/tmp/#{params[:name]}")
    # ok: AIK_ruby_path-traversal
    IO.readlines("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    Kernel.readlines("/tmp/#{params[:name]}")
    # ok: AIK_ruby_path-traversal
    Kernel.readlines("/tmp/usr/bin")

    # ruleid: AIK_ruby_path-traversal
    PStore.readlines("/tmp/#{cookies[:name]}")
    # ok: AIK_ruby_path-traversal
    PStore.readlines("/tmp/#{anything}/bin")

    # ruleid: AIK_ruby_path-traversal
    Pathname.readlines("/tmp/#{request.env[:name]}")
    # ok: AIK_ruby_path-traversal
    Pathname.readlines("/tmp/#{anything}/bin")

    # ok: AIK_ruby_path-traversal
    File.basename("/tmp/#{params[:name]}")

end

def test_send_file
    # ruleid: AIK_ruby_path-traversal
    send_file params[:file]
end

def test_send_file2
    # ruleid: AIK_ruby_path-traversal
    send_file cookies[:something]
end

def test_send_file3
    # ruleid: AIK_ruby_path-traversal
    send_file cookies.permanent[:something]
end

def test_send_file4
    # ruleid: AIK_ruby_path-traversal
    send_file cookies.permanent[:something]
end

def test_send_file5
    # ok: AIK_ruby_path-traversal
    send_file cookies.encrypted[:something]
end

def test_send_file6
    # ruleid: AIK_ruby_path-traversal
    send_file cookies.signed.permanent[:something]
end

def test_send_file7
    # ok: AIK_ruby_path-traversal
    send_file cookies.permanent.signed[:something]
end

def test_send_file8
    # ruleid: AIK_ruby_path-traversal
    send_file request.env[:badheader]
end

def test_send_file_ok
    # ok: AIK_ruby_path-traversal
    send_file "some_safe_file.txt"
end

def download
    file_path = params[:file_path]
    # ruleid: AIK_ruby_path-traversal
    send_file file_path
end

#ruleid: AIK_ruby_path-traversal
render(action => params[:action], {})

#ruleid: AIK_ruby_path-traversal
render(action => cookies[:name], {})

#ruleid: AIK_ruby_path-traversal
render(action => h(request.env['HTTP_REFERRER']), {})

#ruleid: AIK_ruby_path-traversal
render(template => foo(request.env['HTTP_REFERRER']), {})

#ok: AIK_ruby_path-traversal
render(inline => params[:action], {})

#ok: AIK_ruby_path-traversal
render(action => my_action, {})

#ok: AIK_ruby_path-traversal
render(my_json)

class DeliveryImageUploader < CarrierWave::Uploader::Base
  include CarrierWave::MiniMagick
  process :validate_dimensions
  process :validate_image_mime_type

  def store_path(for_file = filename)
    style = version_name || :original
    #ruleid: AIK_ruby_path-traversal
    File.join(*[store_dir, style.to_s, for_file].compact)
  end

end