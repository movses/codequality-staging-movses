def signup
    # ruleid: AIK_mass-assignment
    @user = User.new(params.permit!)

    # ruleid: AIK_mass-assignment
    @user = User.new(params.permit(:name, :password, :first_name, :last_name, :is_admin))
    # ruleid: AIK_mass-assignment
    @user = User.save(params.permit!)
    # ruleid: AIK_mass-assignment
    @user = User.create!(params.permit!)
    # ruleid: AIK_mass-assignment
    @user = User.update(params.permit!)
    # ruleid: AIK_mass-assignment
    @user = User.destroy(params.permit!)
  end