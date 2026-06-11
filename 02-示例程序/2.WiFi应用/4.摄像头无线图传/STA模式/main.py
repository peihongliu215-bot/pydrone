'''
实验名称：摄像头无线图传
版本：v1.0
日期：2022.6
作者：01Studio
说明：编程实现OV2640摄像头图传。
'''

from machine import Pin
import network,sensor,time


#摄像头初始化，约3~5秒
cam = sensor.OV2640()
cam.reset()
cam.set_framesize(sensor.QVGA) #320*240分辨率


#WIFI连接函数
def WIFI_Connect():

    WIFI_LED=Pin(2, Pin.OUT) #初始化WIFI指示灯

    wlan = network.WLAN(network.STA_IF) #STA模式
    wlan.active(True)                   #激活接口
    start_time=time.time()              #记录时间做超时判断

    if not wlan.isconnected():
        print('connecting to network...')
        wlan.connect('01Studio', '88888888') #输入WIFI账号密码

        while not wlan.isconnected():

            #LED闪烁提示
            WIFI_LED.value(1)
            time.sleep_ms(300)
            WIFI_LED.value(0)
            time.sleep_ms(300)

            #超时判断,15秒没连接成功判定为超时
            if time.time()-start_time > 15 :
                print('WIFI Connected Timeout!')
                wlan.active(False)
                break

    if wlan.isconnected():
        #LED点亮
        WIFI_LED.value(1)

        #串口打印信息
        print('network information:', wlan.ifconfig())
        
        return True #连接成功

#执行WIFI连接函数
if WIFI_Connect(): #连接成功

    cam.stream() #进入图传

while True:
    
    pass