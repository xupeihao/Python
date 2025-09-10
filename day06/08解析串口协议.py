import serial
import time

ser = serial.Serial('COM17', 115200)
print("ser.isopen:", ser.is_open)

while True:
    if ser.in_waiting:
        # 读取缓存区中的数据
        data = ser.read(ser.in_waiting)
        
        # 确保至少有基本的帧结构（帧头、标志位、长度、校验和、帧尾）
        if len(data) >= 5 and data[0] == 0xA5:
            # 标志位
            flag = data[1]
            # 长度
            length = data[2]
            
            byte_data = data[3:3+length]
            
            check_code = data[3+length]
            
            tail = data[3+length+1]
            
            # 确保数据长度足够
            if len(raw_data) >= 3 + length + 2:  # 3(头+标志+长度) + length(数据) + 2(校验和+帧尾)
                # 数据部分
                data = raw_data[3:3+length]
                # 校验和
                checksum = raw_data[3+length]
                # 帧尾
                tail = raw_data[3+length+1]
                
                if tail == 0x5A:
                    # 重新计算校验和进行验证
                    check_code2 = 0
                    for d in data[1:3+length]:
                        check_code2 ^= d
                    
                    if checksum == check_code2:
                        if flag == 0x01:
                            # 数据处理
                            # 温度数据
                            temp = (data[0] << 8) | data[1]
                            # 湿度数据
                            humi = data[2]
                            # 灯的状态
                            led = data[3]
                            print("温度：%d.%d" % (temp >> 8, temp & 0xFF))
                            print("湿度：%d" % humi)
                            print("灯的状态：%d" % led)
                        else:
                            print("数据标志错误")
                    else:
                        print("校验和错误")
                else:
                    print("帧尾错误")
    time.sleep(0.1)