class BaseController < ActionController::Base
  def test_redirect
    #ruleid: AIK_ruby_BRAKE0013
    matched_action = FullDocument.eval("#{params['access_action']}_PAYMENT_TYPE_ACTIONS").find { |action| action.key?(params['access_action']) }
    #ruleid: AIK_ruby_BRAKE0013
    Dog.class_eval(params[:parsable_type])
    #ruleid: AIK_ruby_BRAKE0013
    eval("ContentExporter::Record::#{params[:parsable_id]}::DataRetriever")
    #ruleid: AIK_ruby_BRAKE0013
    Dog.module_eval(params[:parsable_type])
    #ruleid: AIK_ruby_BRAKE0013
    Dog.instance_eval(params[:parsable_type])
  end

  def unsafe_reflection(dangerous)
    table = params["table"]
    # ruleid: AIK_ruby_BRAKE0013
    eval(dangerous)
  end

end