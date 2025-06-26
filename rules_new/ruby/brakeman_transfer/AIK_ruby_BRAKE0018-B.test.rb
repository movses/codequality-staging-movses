Bundler.require(:default, Rails.env)

module OpenFarm
  class Application < Rails::Application
    config.i18n.enforce_available_locales = false
    config.i18n.available_locales = ["en"]
    #ruleid: AIK_ruby_BRAKE0018-B
    config.action_controller.raise_on_open_redirects = false
  end
end