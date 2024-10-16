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

module Accounting::Concerns
  module Relation
    def self.included(klass)
      klass.send :include, InstanceMethods

      # ok: AIK_ruby_BRAKE0013
      klass.class_eval do
        scope :active, ->{ where(active: true) }
        scope :without_omitted_functions, -> { without_function_types(:invoice_receipt, :inventory_for_vat, :refund_cash_register_tax_relief, :car_purchase_from_eu) }
        scope :without_omitted, -> { no_liquidation_inventory.no_cost_or_asset.without_omitted_functions }
        scope :with_values, ->{ joins(:values) }
      end
    end
  end
end