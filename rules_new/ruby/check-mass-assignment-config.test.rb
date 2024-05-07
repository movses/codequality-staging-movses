# config/initializers/action_controller_config.rb
# ruleid: AIK_check-mass-assignment-config
ActionController::Parameters.permit_all_parameters = true

# config/initializers/permit_all_params.rb
# ok: AIK_check-mass-assignment-config
Rails.configuration.action_controller.permit_all_parameters = false

# ok: AIK_check-mass-assignment-config
Rails.configuration.action_controller.permit_all_parameters = false

# config/initializers/parameters.rb
ActiveSupport.on_load(:action_controller) do
    # ruleid: AIK_check-mass-assignment-config
    ActionController::Parameters.permit_all_parameters = true # or true, but false is safer
  end