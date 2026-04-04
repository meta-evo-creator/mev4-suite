#!/usr/bin/env python3
"""
mev技能启动器 - 修复版
"""
import sys
import os
import subprocess

def launch_self_learning():
    """启动mev-self-learning"""
    script = os.path.join(os.path.dirname(__file__), "..", "mev-self-learning", "scripts", "self_learning_engine_simple.py")
    if os.path.exists(script):
        print("启动 mev-self-learning...")
        result = subprocess.run(["python", script], capture_output=True, text=True, shell=True)
        print(result.stdout)
        if result.stderr:
            print("错误:", result.stderr)
    else:
        print(f"错误: 找不到脚本 {script}")

def launch_efficiency():
    """启动mev-efficiency"""
    script = os.path.join(os.path.dirname(__file__), "..", "mev-efficiency", "scripts", "mev_efficiency_simple.py")
    if os.path.exists(script):
        print("启动 mev-efficiency...")
        result = subprocess.run(["python", script], capture_output=True, text=True, shell=True)
        print(result.stdout)
        if result.stderr:
            print("错误:", result.stderr)
    else:
        print(f"错误: 找不到脚本 {script}")

def show_menu():
    """显示菜单"""
    print("=" * 50)
    print("MetaEvo 技能套件")
    print("=" * 50)
    print("1. mev-self-learning - AI自我学习进化")
    print("2. mev-efficiency - 开发效率优化")
    print("3. 退出")
    print("=" * 50)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        if sys.argv[1] == "--self-learning":
            launch_self_learning()
        elif sys.argv[1] == "--efficiency":
            launch_efficiency()
        else:
            print("用法: python launch.py [--self-learning|--efficiency]")
    else:
        show_menu()
        choice = input("请选择 (1-3): ")
        if choice == "1":
            launch_self_learning()
        elif choice == "2":
            launch_efficiency()
        elif choice == "3":
            print("退出")
        else:
            print("无效选择")