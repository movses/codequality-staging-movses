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