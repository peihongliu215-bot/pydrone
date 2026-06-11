'''
实验名称：摄像头无线图传
版本：v1.0
日期：2022.6
作者：01Studio
说明：编程实现OV2640摄像头图传。手机/PC连接pyDrone热点后浏览器输入：
      192.168.4.1即可进入图传界面。
'''

from machine import Pin
import network,sensor,time


#摄像头初始化，约3~5秒
cam = sensor.OV2640()
cam.reset()
cam.set_framesize(sensor.QVGA) #320*240分辨率
cam.set_hmirror(1) #后置摄像头模式


#开启AP热点
def startAP():
    
    wlan_ap = network.WLAN(network.AP_IF)
    
    print('Connect pyDrone AP to Config WiFi.')

    #启动热点，名称为pyDrone，不加密。
    wlan_ap.active(True)
    wlan_ap.config(essid='pyDrone',authmode=0)

    while not wlan_ap.isconnected(): #等待AP接入
        
        pass

#启动AP
startAP()

#开启图传功能等待浏览器连接。
print('Start camera stream!')
cam.stream() #进入图传

while True:
    
    pass