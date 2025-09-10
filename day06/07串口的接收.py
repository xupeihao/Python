import serial
# 加点延迟
import time

'''
pip install pyserial
'''
ser = serial.Serial('COM3', 115200)

print("ser.isopen:",ser.is_open)

while True:
    if ser.in_waiting:#返回接收缓存区的字节数
        # 读取缓存区中的数据
        data = ser.readline()
        for i in data:
            print(hex(i),end='')
        print()
    time.sleep(0.2)
