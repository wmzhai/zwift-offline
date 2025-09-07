#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sys

# 添加 protobuf 目录到 Python 路径
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'protobuf'))
import pr ofile_pb2

def check_docker_profile():
    """检查Docker容器内的profile文件"""
    # 这是Docker容器内的路径
    docker_storage_dir = "/usr/src/app/zwift-offline/storage"
    player_id = 1
    
    profile_file = os.path.join(docker_storage_dir, str(player_id), 'profile.bin')
    
    print(f"检查Docker容器内的profile文件: {profile_file}")
    
    if os.path.exists(profile_file):
        try:
            profile = profile_pb2.PlayerProfile()
            with open(profile_file, 'rb') as f:
                profile.ParseFromString(f.read())
            
            print(f"姓名: {getattr(profile, 'first_name', '')} {getattr(profile, 'last_name', '')}")
            print(f"achievement_level: {getattr(profile, 'achievement_level', 0)}")
            print(f"显示等级: {getattr(profile, 'achievement_level', 0) // 100}")
            print(f"汗水积分: {getattr(profile, 'total_gold_drops', 0):,}")
            print(f"FTP: {getattr(profile, 'ftp', 0)}")
            
        except Exception as e:
            print(f"读取profile文件出错: {e}")
    else:
        print("profile.bin文件不存在!")

if __name__ == "__main__":
    check_docker_profile()