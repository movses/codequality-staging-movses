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

module Blabla::Concerns
  module Something
    def self.included(klass)
      klass.send :include, InstanceMethods

      # ok: AIK_ruby_BRAKE0013
      klass.class_eval do
        scope :active, ->{ where(active: true) }
        scope :without_omitted_functions, -> { without_function_types(:invoice_receipt) }
        scope :without_omitted, -> { no_liquidation_inventory.omitted_functions }
        scope :with_values, ->{ joins(:values) }
      end
    end
  end
end