'''
实验名称：点亮LED蓝灯
版本：v1.0
日期：2022.6
作者：01Studio
平台：pyDrone四轴飞行器
'''

from machine import Pin #导入Pin模块

led=Pin(46,Pin.OUT) #构建led对象，GPIO46,输出
led.value(1) #点亮LED，也可以使用led.on()

while True:

    pass
