#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sys

# 添加 protobuf 目录到 Python 路径
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'protobuf'))

from profiles import read_user_profile, modify_user_profile

def debug_level():
    player_id = 1
    profile = read_user_profile(player_id)
    
    if profile:
        print(f"当前 achievement_level 值: {getattr(profile, 'achievement_level', 0)}")
        print(f"显示等级: {getattr(profile, 'achievement_level', 0) // 100}")
        
        # 尝试设置一个更高的值
        new_level = 150 * 100  # 150级
        print(f"\n设置新等级为 150 (achievement_level = {new_level})")
        
        success = modify_user_profile(player_id, achievement_level=new_level)
        
        if success:
            # 重新读取验证
            updated_profile = read_user_profile(player_id)
            print(f"修改后 achievement_level 值: {getattr(updated_profile, 'achievement_level', 0)}")
            print(f"修改后显示等级: {getattr(updated_profile, 'achievement_level', 0) // 100}")

if __name__ == "__main__":
    debug_level()