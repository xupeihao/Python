def create_user(name,password,is_admin=False,is_active = True,is_verified = False):
    print(f'创建用户{name},密码{password},是否管理员{is_admin},是否激活{is_active},是否验证{is_verified}')

create_user('张三','123456')

