class BaseController < ActionController::Base
  def test_redirect
    #ruleid: AIK_ruby_BRAKE0024
    matched_action = FullDocument.const_get("#{params['access_action']}_PAYMENT_TYPE_ACTIONS").find { |action| action.key?(params['access_action']) }
    #ruleid: AIK_ruby_BRAKE0024
    @parsable = params[:parsable_type].classify.constantize.find(params[:parsable_id])
    #ruleid: AIK_ruby_BRAKE0024
    "ContentExporter::Record::#{params[:parsable_id]}::DataRetriever".constantize
    #ruleid: AIK_ruby_BRAKE0024
    exportable_klass = params['access_action'].to_s.safe_constantize
    #ruleid: AIK_ruby_BRAKE0024
    @address_filter = params['access_action'].filter_type.constantize.new(current_ability)
    #ruleid: AIK_ruby_BRAKE0024
    klass.camelize.constantize.find(params[:"#{klass}_id"])
    #ruleid: AIK_ruby_BRAKE0024
    params[:resource_type].constantize
  end

  def unsafe_reflection
    table = params["table"]
    # ruleid: AIK_ruby_BRAKE0024
    model = table.classify.constantize
    @result = model.send(:method)
  end

  # safe
  def ok_reflection
    foo = "SomeClass"
    #ok: AIK_ruby_BRAKE0024
    foo.classify.constantize
  end

  def test_more_send_methods
    User.try(params[:meth])
    self.__send__(params[:meth])
    Account.public_send(params[:meth])

    table = params["table"]
    # ruleid: AIK_ruby_BRAKE0024
    table.classify.constantize.try(:meth)
  end

end