'''
实验名称：PWM
版本：v1.0
日期：2022.4
作者：01Studio
说明：通过不同频率的PWM信号输出，控制空心杯电机转速。
'''

from machine import Pin, PWM
import time

# 初始化PWM, 频率10000Hz，占空比0（占空比范围：0~1023）。
M1 = PWM(Pin(4), freq = 10000 ,duty=0) 

#占空比200输出
M1.duty(200)
time.sleep(1)

#占空比500输出
M1.duty(500)
time.sleep(1)

#占空比1000输出
M1.duty(1000)
time.sleep(1)

#停止
M1.deinit()
