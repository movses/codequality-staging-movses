def signup
    # ruleid: AIK_mass-assignment
    @user = User.new(params.permit!)

    # ok: AIK_mass-assignment
    @user = User.new(params.permit(:name, :password, :first_name, :last_name, :is_admin))
  end