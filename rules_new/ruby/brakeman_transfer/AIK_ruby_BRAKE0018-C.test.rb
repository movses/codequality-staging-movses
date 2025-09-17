module OpenFarm
  class Application

    def redirect_back_or_to_with_fallback
      # ok: AIK_ruby_BRAKE0018-C
      redirect_back_or_to params[:x]
    end

    def redirect_back_or_to_with_fallback_disallow_host
      # ruleid: AIK_ruby_BRAKE0018-C
      redirect_back_or_to params[:x], allow_other_host: true
    end

    def redirect_back_or_to_with_fallback_disallow_host2
      # ok: AIK_ruby_BRAKE0018-C
      redirect_back_or_to params[:x], allow_other_host: false
    end

    def self.wrong_redirect_only_path_param_self user_input
      # ruleid: AIK_ruby_BRAKE0018-C
      redirect_to user_input, allow_other_host: true
    end
  end
end