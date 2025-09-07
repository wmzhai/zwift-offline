#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sys

# 添加 protobuf 目录到 Python 路径，以便导入 protobuf 模块
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'protobuf'))

import profile_pb2

# 设置 storage 目录
STORAGE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "storage")

def read_user_profile(player_id):
    """读取用户的 profile.bin 文件并返回 profile 对象"""
    profile_file = os.path.join(STORAGE_DIR, str(player_id), 'profile.bin')
    
    if not os.path.isfile(profile_file):
        return None
    
    try:
        profile = profile_pb2.PlayerProfile()
        with open(profile_file, 'rb') as f:
            profile.ParseFromString(f.read())
        return profile
    except Exception as e:
        print(f"错误：无法读取用户 {player_id} 的 profile 文件: {e}")
        return None

def list_all_profiles():
    """列出所有用户的 profile 信息和汗水积分"""
    if not os.path.exists(STORAGE_DIR):
        print(f"错误：storage 目录不存在: {STORAGE_DIR}")
        return
    
    print("=== Zwift-Offline 用户汗水积分统计 ===\n")
    print(f"Storage 目录: {STORAGE_DIR}\n")
    
    # 获取所有用户目录
    user_dirs = []
    for item in os.listdir(STORAGE_DIR):
        item_path = os.path.join(STORAGE_DIR, item)
        if os.path.isdir(item_path) and item.isdigit():
            user_dirs.append(int(item))
    
    if not user_dirs:
        print("没有找到任何用户数据。")
        return
    
    user_dirs.sort()
    total_users = 0
    total_drops = 0
    
    print("用户ID    | 姓名                    | 汗水积分 | 等级  | 总距离(km)")
    print("-" * 70)
    
    for player_id in user_dirs:
        profile = read_user_profile(player_id)
        if profile:
            total_users += 1
            drops = getattr(profile, 'total_gold_drops', 0)
            total_drops += drops
            
            # 获取用户姓名
            first_name = getattr(profile, 'first_name', '未知')
            last_name = getattr(profile, 'last_name', '')
            full_name = f"{first_name} {last_name}".strip()
            if not full_name:
                full_name = "匿名用户"
            
            # 获取等级
            level = getattr(profile, 'achievement_level', 0) // 100
            
            # 获取总距离（米转公里）
            distance_m = getattr(profile, 'total_distance_in_meters', 0)
            distance_km = distance_m / 1000
            
            print(f"{player_id:8} | {full_name:22} | {drops:8} | {level:4} | {distance_km:8.1f}")
    
    print("-" * 70)
    print(f"总计: {total_users} 个用户, 总汗水积分: {total_drops:,}")

def show_detailed_profile(player_id):
    """显示指定用户的详细信息"""
    profile = read_user_profile(player_id)
    if not profile:
        print(f"用户 {player_id} 的 profile 不存在或无法读取。")
        return
    
    print(f"\n=== 用户 {player_id} 详细信息 ===")
    print(f"姓名: {getattr(profile, 'first_name', '未知')} {getattr(profile, 'last_name', '')}")
    print(f"邮箱: {getattr(profile, 'email', '未设置')}")
    print(f"性别: {'男性' if getattr(profile, 'is_male', True) else '女性'}")
    print(f"汗水积分: {getattr(profile, 'total_gold_drops', 0):,}")
    print(f"总经验值: {getattr(profile, 'total_xp', 0):,}")
    print(f"等级: {getattr(profile, 'achievement_level', 0) // 100}")
    print(f"总距离: {getattr(profile, 'total_distance_in_meters', 0) / 1000:.1f} km")
    print(f"总爬升: {getattr(profile, 'elevation_gain_in_meters', 0)} m")
    print(f"总骑行时间: {getattr(profile, 'time_ridden_in_minutes', 0)} 分钟")
    print(f"功率阈值 (FTP): {getattr(profile, 'ftp', 0)} W")

def save_user_profile(player_id, profile):
    """保存用户的 profile.bin 文件"""
    profile_dir = os.path.join(STORAGE_DIR, str(player_id))
    if not os.path.exists(profile_dir):
        os.makedirs(profile_dir)
    
    profile_file = os.path.join(profile_dir, 'profile.bin')
    try:
        with open(profile_file, 'wb') as f:
            f.write(profile.SerializeToString())
        print(f"用户 {player_id} 的配置文件已保存")
        return True
    except Exception as e:
        print(f"错误：无法保存用户 {player_id} 的 profile 文件: {e}")
        return False

def modify_user_profile(player_id, **kwargs):
    """修改用户的基本属性
    
    支持的属性:
    - first_name: 名字
    - last_name: 姓氏
    - is_male: 性别 (True=男性, False=女性)
    - total_gold_drops: 汗水积分
    - total_xp: 总经验值
    - achievement_level: 等级 (需要乘以100)
    - weight: 体重 (克)
    - height: 身高 (毫米)
    - ftp: 功率阈值
    - total_distance_in_meters: 总距离 (米)
    - time_ridden_in_minutes: 总骑行时间 (分钟)
    - elevation_gain_in_meters: 总爬升 (米)
    """
    profile = read_user_profile(player_id)
    if not profile:
        print(f"用户 {player_id} 的 profile 不存在")
        return False
    
    print(f"\n=== 修改用户 {player_id} 的属性 ===")
    
    # 修改属性
    modified = False
    for attr, value in kwargs.items():
        if hasattr(profile, attr):
            old_value = getattr(profile, attr)
            setattr(profile, attr, value)
            print(f"{attr}: {old_value} → {value}")
            modified = True
        else:
            print(f"警告: 属性 '{attr}' 不存在")
    
    if modified:
        if save_user_profile(player_id, profile):
            print(f"用户 {player_id} 的属性修改成功！")
            return True
    
    return False

def interactive_modify():
    """交互式修改用户属性"""
    print("=== 交互式用户属性修改 ===\n")
    
    try:
        player_id = int(input("请输入用户ID: "))
    except ValueError:
        print("错误：用户ID必须是数字")
        return
    
    profile = read_user_profile(player_id)
    if not profile:
        print(f"用户 {player_id} 不存在")
        return
    
    print(f"\n当前用户信息:")
    show_detailed_profile(player_id)
    
    print(f"\n可修改的属性:")
    print("1. first_name - 名字")
    print("2. last_name - 姓氏") 
    print("3. is_male - 性别 (true/false)")
    print("4. total_gold_drops - 汗水积分")
    print("5. total_xp - 总经验值")
    print("6. achievement_level - 等级")
    print("7. weight - 体重 (公斤)")
    print("8. height - 身高 (厘米)")
    print("9. ftp - 功率阈值")
    print("10. total_distance_in_meters - 总距离 (公里)")
    print("11. time_ridden_in_minutes - 总骑行时间 (分钟)")
    print("12. elevation_gain_in_meters - 总爬升 (米)")
    
    modifications = {}
    
    while True:
        attr = input("\n请输入要修改的属性名 (或按回车结束): ").strip()
        if not attr:
            break
            
        if attr in ['first_name', 'last_name']:
            value = input(f"请输入新的{attr}: ").strip()
            modifications[attr] = value
        elif attr == 'is_male':
            value = input("请输入性别 (true=男性, false=女性): ").strip().lower()
            modifications[attr] = value in ['true', 't', '1', 'yes', 'y']
        elif attr in ['total_gold_drops', 'total_xp', 'ftp', 'time_ridden_in_minutes', 'elevation_gain_in_meters']:
            try:
                value = int(input(f"请输入新的{attr}: "))
                modifications[attr] = value
            except ValueError:
                print("错误：请输入有效的数字")
                continue
        elif attr == 'achievement_level':
            try:
                level = int(input("请输入新的等级: "))
                modifications[attr] = level * 100  # 等级需要乘以100
            except ValueError:
                print("错误：请输入有效的数字")
                continue
        elif attr == 'weight':
            try:
                kg = float(input("请输入新的体重 (公斤): "))
                modifications[attr] = int(kg * 1000)  # 转换为克
            except ValueError:
                print("错误：请输入有效的数字")
                continue
        elif attr == 'height':
            try:
                cm = float(input("请输入新的身高 (厘米): "))
                modifications[attr] = int(cm * 10)  # 转换为毫米
            except ValueError:
                print("错误：请输入有效的数字")
                continue
        elif attr == 'total_distance_in_meters':
            try:
                km = float(input("请输入新的总距离 (公里): "))
                modifications[attr] = int(km * 1000)  # 转换为米
            except ValueError:
                print("错误：请输入有效的数字")
                continue
        else:
            print(f"不支持的属性: {attr}")
    
    if modifications:
        modify_user_profile(player_id, **modifications)
    else:
        print("没有进行任何修改")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        if sys.argv[1] == "modify" or sys.argv[1] == "edit":
            # 交互式修改模式
            interactive_modify()
        else:
            # 显示指定用户的详细信息
            try:
                player_id = int(sys.argv[1])
                show_detailed_profile(player_id)
            except ValueError:
                print("错误：用户ID必须是数字")
                print("用法：")
                print("  python profiles.py          # 显示所有用户概览")
                print("  python profiles.py <ID>     # 显示指定用户详情")
                print("  python profiles.py modify   # 交互式修改用户属性")
                sys.exit(1)
    else:
        # 显示所有用户概览
        list_all_profiles()