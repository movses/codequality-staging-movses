class BaseController < ActionController::Base
  def test_redirect
    params[:action] = :index
    #ruleid: AIK_ruby_BRAKE0018
    redirect_to params
  end

  def test_redirect2
    params[:action] = :index
    #ok: AIK_ruby_BRAKE0018
    redirect_to "https://www.google/#{params}"
    #ok: AIK_ruby_BRAKE0018
    redirect_to "https://www.google/#{params}"
    #ruleid: AIK_ruby_BRAKE0018
    redirect_to "https://www.google" + params
    #ruleid: AIK_ruby_BRAKE0018
    redirect_to params[:redirect_uri] || workplace_start_path(success: true, org_install: true)
  end

  def redirect_to_strong_params
    # ruleid: AIK_ruby_BRAKE0018
    redirect_to params.permit(:domain) # should warn
    # ok: AIK_ruby_BRAKE0018
    redirect_to params.permit(:page, :sort) # should not warn
    # ok: AIK_ruby_BRAKE0018
    redirect_to [params.permit(:domain)]
  end

  def test_only_path_wrong
    # ruleid: AIK_ruby_BRAKE0018
    redirect_to params[:user], :only_path => true #This should still warn
  end
  def test_only_path_correct
    params.merge! :only_path => true
    # ok: AIK_ruby_BRAKE0018
    redirect_to params
  end

  def wrong_redirect_only_path
    # ruleid: AIK_ruby_BRAKE0018
    redirect_to(params.bla.merge(:only_path => true, :display => nil))
  end

  def wrong_redirect_only_path_param user_input
    # ruleid: AIK_ruby_BRAKE0018
    redirect_to(user_input)
  end

  def self.wrong_redirect_only_path_param_self user_input
    # ruleid: AIK_ruby_BRAKE0018
    redirect_to(user_input)
  end

  def redirect_only_path_with_unsafe_hash
    # ok: AIK_ruby_BRAKE0018
    redirect_to(params.to_unsafe_hash.merge(:only_path => true, :display => nil))
  end

  def redirect_only_path_with_unsafe_h
    # ok: AIK_ruby_BRAKE0018
    redirect_to(params.to_unsafe_h.merge(:only_path => true, :display => nil))
    end
end

class UsersController < ApplicationController

  def redirect_param_with_fallback
    # ruleid: AIK_ruby_BRAKE0018
    redirect_to params[:redirect_url] || "/"
  end

  def redirect_url_from_param_with_fallback
    # ruleid: AIK_ruby_BRAKE0018
    redirect_to url_from(params[:redirect_url]) || "/"
  end

  def redirect_with_allow_host
    # ruleid: AIK_ruby_BRAKE0018
    redirect_to params[:x], allow_other_host: true # low confidence warning
  end

  def redirect_with_explicit_not_allow
    # ok: AIK_ruby_BRAKE0018
    redirect_to params[:x], allow_other_host: false # no warning
  end

  def redirect_back_with_fallback
    # ruleid: AIK_ruby_BRAKE0018
    redirect_back fallback_location: params[:x]
  end

  def redirect_back_without_fallback
    # ok: AIK_ruby_BRAKE0018
    redirect_back params[:x]
  end

  def redirect_back_or_to_with_fallback
    # ruleid: AIK_ruby_BRAKE0018
    redirect_back_or_to params[:x]
  end

  def redirect_back_or_to_with_fallback_disallow_host
    # ok: AIK_ruby_BRAKE0018
    redirect_back_or_to params[:x], allow_other_host: false # no warning
  end

  def redirect_to_some_places
    if something
      # ok: AIK_ruby_BRAKE0018
      redirect_to params.merge(:host => "example.com") # Should not warn
    else
      # ruleid: AIK_ruby_BRAKE0018
      redirect_to params.merge(:host => params[:host]) # Should warn
    end
    # ruleid: AIK_ruby_BRAKE0018
    redirect_to params.merge(:action => :home)
  end

  def test_only_path_correct
    # ok: AIK_ruby_BRAKE0018
    params.merge! :only_path => true
    redirect_to params
    # ok: AIK_ruby_BRAKE0018
    redirect_to(params.merge(:only_path => true, :display => nil))
  end

  def redirect_to_model
    # None of these should warn in Rails 4
    if stuff
      # ok: AIK_ruby_BRAKE0018
      redirect_to User.find_by(:name => params[:name])
    elsif other_stuff
      # ok: AIK_ruby_BRAKE0018
      redirect_to User.find_by!(:name => params[:name])
    else
      # ok: AIK_ruby_BRAKE0018
      redirect_to User.where(:stuff => 1).take
    end
  end

  def redirect_to_board(bsn)
    pats = PatSearch.new({ ids: [bsn] }, current_user).call
    # ruleid: AIK_ruby_BRAKE0018
    return redirect_to "/cboards/new?%s" % { id: bsn, kidos: 1 }.to_query if pats.blank?
  end

  def redirect_back(taggable_type = @tab.filter)
    query = { type: taggable_type }.compact_blank
    # ruleid: AIK_ruby_BRAKE0018
    return redirect_to settings_tags_path(query)
  end

  def redirect_to_sso_subdomain
    sso_subdomain = cookies[:sso_subdomain]
    # ruleid: AIK_ruby_BRAKE0018
    redirect_to [request.protocol, sso_subdomain, ".", request.domain, request.port_string, request.fullpath].join, allow_other_host: true
  end

  page_action :create, :method => :post do
    user_email = params[:email]
    combo_app_id = params[:app_id].to_i

    url = File.join(AppConfig.core_url, "reset_password_url")
    body_hash = { email: user_email, app_id: combo_app_id }
    @response = HTTParty.post(url, headers: {'Accept' => 'application/json', 'Content-Type' => 'application/json'}, body: body_hash.to_json)

    parsed_body = JSON.parse(@response.body)
    url = parsed_body.has_key?('url') ? parsed_body['url'] : ''
    # ruleid: AIK_ruby_BRAKE0018
    redirect_to(url)
  end
end