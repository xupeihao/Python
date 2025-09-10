import winreg
import sys

def rename_registry_value(key_path, old_value, new_value):
    """
    在指定的注册表路径中，将所有匹配的旧值替换为新值
    """
    try:
        # 打开注册表项
        key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, key_path, 0, winreg.KEY_ALL_ACCESS)
        
        # 获取子项数量
        i = 0
        while True:
            try:
                # 枚举值
                name, value, type = winreg.EnumValue(key, i)
                # 检查值是否包含要替换的字符串
                if isinstance(value, str) and old_value in value:
                    # 替换值
                    new_val = value.replace(old_value, new_value)
                    winreg.SetValueEx(key, name, 0, type, new_val)
                    print(f"已修改: {name} = {value} -> {new_val}")
                i += 1
            except WindowsError:
                # 没有更多值
                break
        
        winreg.CloseKey(key)
        print(f"已完成对 {key_path} 的处理")
        
    except Exception as e:
        print(f"处理 {key_path} 时出错: {e}")

def search_and_replace_in_registry(old_value, new_value):
    """
    在注册表中搜索并替换指定值
    """
    # 常见的注册表路径
    common_paths = [
        "Software",
        "Software\\Microsoft",
        "Software\\Classes",
        "Environment"
    ]
    
    print(f"开始将 '{old_value}' 替换为 '{new_value}'...")
    
    # 遍历常见路径
    for path in common_paths:
        try:
            rename_registry_value(path, old_value, new_value)
        except Exception as e:
            print(f"无法访问路径 {path}: {e}")
    
    print("处理完成。")

if __name__ == "__main__":
    old_name = "徐培皓"
    new_name = "XPH"
    
    # 注意：修改注册表需要管理员权限
    try:
        search_and_replace_in_registry(old_name, new_name)
    except Exception as e:
        print(f"操作失败: {e}")
        print("请确保以管理员身份运行此脚本。")
        sys.exit(1)