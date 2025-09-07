#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
示例：如何修改用户配置文件
"""

import os
import sys

# 添加 protobuf 目录到 Python 路径
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'protobuf'))

# 导入 profiles 模块中的函数
from profiles import read_user_profile, modify_user_profile, show_detailed_profile

def main():
    """修改用户属性的示例"""
    player_id = 1
    
    print("=== 修改前的用户信息 ===")
    show_detailed_profile(player_id)
    
    print("\n=== 开始修改用户属性 ===")
    
    # 修改用户基本信息
    modifications = {
        'first_name': '伟明',           # 修改名字
        'last_name': '翟',            # 修改姓氏
        'is_male': True,               # 设置性别为男性
        'total_gold_drops': 100000000,    # 设置汗水积分为100,000
        'total_xp': 50000,             # 设置总经验值为50,000
        'weight': int(100 * 1000),      # 设置体重为70公斤 (需转换为克)
        'height': int(180 * 10),       # 设置身高为175厘米 (需转换为毫米)
        'ftp': 230,                    # 设置功率阈值为250W
        'total_distance_in_meters': int(500 * 1000),  # 设置总距离为500公里 (需转换为米)
        'time_ridden_in_minutes': 12000,  # 设置总骑行时间为12000分钟 (200小时)
        'elevation_gain_in_meters': 50000,  # 设置总爬升为50000米
        'achievement_level': 100 * 100,  # 设置等级为25 (需乘以100)
    }
    
    # 执行修改
    success = modify_user_profile(player_id, **modifications)
    
    if success:
        print("\n=== 修改后的用户信息 ===")
        show_detailed_profile(player_id)
    else:
        print("修改失败")

if __name__ == "__main__":
    main()