class MarketData
  def print(*args)
    puts("Market: " + args.join(' '))
  end
end

obj = MarketData.new()
obj.print('New York Christmas Market') # => 'Hello World'
obj.send('print', 'California') # => 'Hello World'
# ruleid: AIK_check-reflection-use
obj.send(params[:id])

class HelloWorld
  def print(*args)
    puts("Hello " + args.join(' '))
  end

  def send_all(*args)
    puts("Hello " + args.join(' '))
  end
end

obj = HelloWorld.new()
obj.print('world') # => 'Hello World'
# ok: AIK_check-reflection-use
obj.__send__('print', 'world') # => 'Hello World'

 # ok: AIK_check-reflection-use
obj.send_all('print', 'world')

# ok: AIK_check-reflection-use
obj.__send__('echo', params[:name])

# ok: AIK_check-reflection-use
Kernel.send('echo', params[:name])

# ok: AIK_check-reflection-use
Kernel.__send__('print', 'world') # => 'Hello World'

# ruleid: AIK_check-reflection-use
Kernel.send(params[:name], '1')

# ruleid: AIK_check-reflection-use
obj.__send__(params[:name], '2')

# ruleid: AIK_check-reflection-use
obj.send(params[:name])

# ok: AIK_check-reflection-use
obj.sendaaaaa(params[:name])

# ok: AIK_check-reflection-use
obj.__send__aaaaa(params[:name])

# We will catch those in a separate rule with lower severity, since the methods you can call become limited if your input
# is concatenated.

# ok: AIK_check-reflection-use
user.send("zaaaaaf_#{params[:source]}_files")

# ok: AIK_check-reflection-use
user.send("zaaaaaf_aa" + params[:source])

# ok: AIK_check-reflection-use
user.send(params[:source] + "saf_aa")

# ok: AIK_check-reflection-use
user.send(params[:source] + "saf_aa", "test")

# ok: AIK_check-reflection-use
user.send("zaaaaaf_#{params[:source]}_files", "test")

# ok: AIK_check-reflection-use
user.send("#{params}_html".to_sym, id)