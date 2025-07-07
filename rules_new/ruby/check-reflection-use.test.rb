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

module Aikido::Agent
  # Converts an object into an Actor for reporting back to the Aikido Dashboard.
  #
  # @overload Actor(actor)
  #   @param actor [#to_aikido_actor] anything that implements #to_aikido_actor
  #     will have that method called and its value returned.
  #   @return Aikido::Agent::Actor
  #
  # @overload Actor(model)
  #   @param model [#to_model] any ActiveModel object that implements #to_model
  #     will have that method called, and the result will have its attributes
  #     mapped via {Aikido::Agent::Config#user_attribute_mappings} to build an
  #     Actor object.
  #   @return Aikido::Agent::Actor
  #
  # @overload Actor(data)
  #   @param data [Hash<Symbol, String>]
  #   @option data [String] :id a unique identifier for this user.
  #   @option data [String, nil] :name an optional name to display in the UI.
  #   @return Aikido::Agent::Actor
  def self.Actor(data)
    return if data.nil?
    return data.to_aikido_actor if data.respond_to?(:to_aikido_actor)

    attrs = {}
    if data.respond_to?(:to_model)
      model = data.to_model
      id_attr, name_attr = config.user_attribute_mappings.values_at(:id, :name)

      # Normalize objects with composite keys whose #id might be an Array.
      # ruleid: AIK_check-reflection-use
      id = Array(model.public_send(params[:id]))&.join(":")
      # ruleid: AIK_check-reflection-use
      name = model.public_send(params[:name]) if name_attr && model.respond_to?(name_attr)

      attrs = {id: id, name: name}
    elsif data.respond_to?(:to_hash)
      attrs = data.to_hash
        .slice("id", "name", :id, :name)
        .compact
        .transform_keys(&:to_sym)
        .transform_values(&:to_s)
    else
      return nil
    end

    return nil if attrs[:id].nil? || attrs[:id].to_s.strip.empty?

    Actor.new(**attrs)
  end
end