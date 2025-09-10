import serial

#pip install pyserial
import time

#船舰一个串口对象
ser = serial.Serial('COM14',115200)
print(ser.is_open)

#5A 81 01 01 81 A5
open_cmd =[0x5A,0x81,0x01,0x01,0x81,0xA5]
close_cmd =[0x5A,0x81,0x01,0x00,0x80,0xA5]

ser.write(close_cmd)

while True:
    ser.write(open_cmd)
    time.sleep(1)
    ser.write(close_cmd)
    time.sleep(1)
#释放资源
ser.close()
