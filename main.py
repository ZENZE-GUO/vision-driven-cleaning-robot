#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import cv2
import numpy as np
import time
import sys
import serial


# 摄像头编号
CAMERA_ID = 0

# Arduino 串口端口
ARDUINO_PORT = "COM3"
BAUD_RATE = 9600


def init_camera():
    """初始化摄像头"""
    print("🔍 正在初始化摄像头...")
    cap = cv2.VideoCapture(CAMERA_ID)

    # 默认方式失败时，尝试使用 libcamera 后端
    if not cap.isOpened():
        print("⚠️ 默认摄像头打开失败，尝试使用 libcamera 后端...")
        cap = cv2.VideoCapture("libcamerify 0")

        if not cap.isOpened():
            print("❌ 无法打开摄像头！")
            sys.exit(1)

    # 设置分辨率（树莓派建议降低以提升性能）
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    return cap


def init_arduino():
    """初始化 Arduino 串口通信"""
    print("🔌 正在连接 Arduino...")
    try:
        ser = serial.Serial(ARDUINO_PORT, BAUD_RATE, timeout=1)
        time.sleep(2)  # 等待 Arduino 自动复位
        return ser
    except Exception:
        print("⚠️ 未检测到 Arduino，后续控制功能将不可用。")
        return None



def send_command(arduino, cmd: str):
    """
    向 Arduino 发送一条简单指令字符串。

    约定示例（可以在 Arduino 代码中自己定义协议）：
        "F\n" -> 前进
        "B\n" -> 后退
        "L\n" -> 左转
        "R\n" -> 右转
        "S\n" -> 停止
    """
    if arduino is None:
        # 如果没有连接 Arduino（例如只是调试摄像头），则直接跳过
        return

    try:
        # 注意：确保 Arduino 端使用 Serial.readStringUntil('\n') 或类似方式接收
        arduino.write(cmd.encode('utf-8'))
    except Exception as e:
        print(f"向 Arduino 发送指令失败：{e}")

# 向adrunio发送指令
def send_command(arduino, cmd: str):
    """
    向 Arduino 发送一条简单指令字符串。

    约定示例（可以在 Arduino 代码中自己定义协议）：
        "F\n" -> 前进
        "B\n" -> 后退
        "L\n" -> 左转
        "R\n" -> 右转
        "S\n" -> 停止
    """
    if arduino is None:
        # 如果没有连接 Arduino（例如只是调试摄像头），则直接跳过
        return

    try:
        # 注意：确保 Arduino 端使用 Serial.readStringUntil('\n') 或类似方式接收
        arduino.write(cmd.encode('utf-8'))
    except Exception as e:
        print(f"向 Arduino 发送指令失败：{e}")

def main():
    """主程序入口"""
    cap = init_camera()
    arduino = init_arduino()

    print("系统已启动，按 Q 键退出。")

    while True:
        # 读取摄像头画面
        ret, frame = cap.read()
        if not ret:
            continue

        # ================================
        # TODO: 视觉处理模块（物体检测 / 障碍物检测）
        # TODO: 地图构建或路径规划模块
        # TODO: 控制信号发送至 Arduino（运动控制）
        # ================================

        # 显示摄像头画面
        cv2.imshow("Robot Camera View", frame)

        # 按 Q 退出程序
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # 释放资源
    cap.release()
    cv2.destroyAllWindows()


if __name__ == '__main__':
    main()
