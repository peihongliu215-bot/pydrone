'''
实验名称：电池电量（ADC）
版本：v1.0
日期：2022.4
作者：01Studio
说明：测量电池电压值。
'''

#导入相关模块
from machine import Pin,ADC,Timer

#电池电压测量引脚初始化
adc = ADC(Pin(2))

def ADC_Test(tim):

    #采集ADC值并计算电池电压值,0.96为误差调整值，用户可以自行调整，接近1即可。
    v = adc.read()/4095*5.02*0.96
    
    #串口REPL打印
    print('Battery: '+str('%.2f'%v)+'V  ')

#开启定时器
tim = Timer(1)
tim.init(period=1000, mode=Timer.PERIODIC, callback=ADC_Test) #周期1s
