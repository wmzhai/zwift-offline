#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
修复等级显示问题 - 同时设置achievement_level和total_xp
"""

import os
import sys
import json

# 添加 protobuf 目录到 Python 路径
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'protobuf'))

from profiles import read_user_profile, save_user_profile

def fix_level_to_99():
    """将用户等级设置为99级"""
    player_id = 1
    
    # 读取economy_config.txt获取等级配置
    economy_config_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'storage', str(player_id), 'economy_config.txt')
    with open(economy_config_file, 'r') as f:
        economy_config = json.load(f)
    
    # 获取99级所需的经验值
    level_99_config = [x for x in economy_config['cycling_levels'] if x['level'] == 99][0]
    required_xp = level_99_config['xp']
    
    print(f"99级所需经验值: {required_xp:,}")
    
    # 读取profile
    profile = read_user_profile(player_id)
    if not profile:
        print("无法读取用户配置")
        return
    
    print(f"\n修改前:")
    print(f"achievement_level: {getattr(profile, 'achievement_level', 0)}")
    print(f"显示等级: {getattr(profile, 'achievement_level', 0) // 100}")
    print(f"total_xp: {getattr(profile, 'total_xp', 0):,}")
    
    # 设置等级为99 (99 * 100 = 9900)
    setattr(profile, 'achievement_level', 99 * 100)
    
    # 设置经验值稍微超过99级所需的值，避免服务器认为需要降级
    setattr(profile, 'total_xp', required_xp + 1000)
    
    # 保存配置
    if save_user_profile(player_id, profile):
        print(f"\n修改后:")
        print(f"achievement_level: {getattr(profile, 'achievement_level', 0)}")
        print(f"显示等级: {getattr(profile, 'achievement_level', 0) // 100}")
        print(f"total_xp: {getattr(profile, 'total_xp', 0):,}")
        print("\n✅ 等级已成功设置为99级！")
        print("注意：需要重启zwift-offline服务器才能生效")
    else:
        print("修改失败")

if __name__ == "__main__":
    fix_level_to_99()