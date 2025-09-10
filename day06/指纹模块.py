import serial
import time
import struct

ser = serial.Serial("COM5",57600)
print("ser.isopen:",ser.is_open)

def finger_ReadSysParam():
    data = bytearray()
    data.extend(b'\xEF\x01')
    data.extend(0xffffffff.to_bytes(4,byteorder="big"))
    # 01
    data.append(0x01)
    # 0003
    data.extend(0x0003.to_bytes(2,byteorder="big"))
    # 0f
    data.append(0x0f)
    # 校验和(0013（01 + 00 + 03 + 0f）校验和是从包标识至校验和之间所有字节之和，包含包标识不包含校验和)
    data.extend(0x0013.to_bytes(2,byteorder="big"))
    print(data)
    
    ser.write(data)
    
    
    receive_data = bytearray()
    start_time = time.time()
    while time.time() - start_time < 1:
        if ser.in_waiting > 0:
            temp_data = ser.read(ser.in_waiting)
            receive_data.extend(temp_data)
    print(receive_data,len(receive_data))
    # 判断数据长度
    if len(receive_data) > 2+4+1+2+1: 
        # 查找包头
        head_idx = receive_data.find(b'\xEF\x01')
        if head_idx != -1: # 可能找到了包头
            # 对数据进行解析
            data = receive_data[0:10]
            result = struct.unpack(">HIBHB",data)
            print(f"{hex(result[0])} {hex(result[1])} {hex(result[2])} {hex(result[3])} {hex(result[4])}")
            
            # 判断确认码
            comfirm_code = result[4]
            if comfirm_code == 0x00:
                print("确认码正确")
                # 截取出数据部分
                data = receive_data[10:-2]
                # 解析数据
                result = struct.unpack(">HHHHIHH",data)
                sys_param = {
                    "注册次数：":result[0],
                    "指纹模板大小:":result[1],
                    "指纹库大小：":result[2],
                    "分数等级：":result[3],
                    "设备地址：":hex(result[4]),
                    "数据包大小：":result[5],
                    "波特率设置：":result[6]*9600,
                }
                print("系统参数：",sys_param)
                # 接收到的校验码
                receive_check_code = receive_data[-2:]
                # 自己重新去计算校验码
                check_code = sum(receive_data[6:-2])
                print(f"接收到的校验码:{receive_check_code} 计算的校验码:{hex(check_code)}")
            else:
                print("确认码错误")
            
def Read_data_from_finger(timeout):
    receive_data = bytearray()
    start_time = time.time()
    while time.time() - start_time < timeout:
        if ser.in_waiting > 0:
            temp_data = ser.read(ser.in_waiting)
            receive_data.extend(temp_data)
    # print(receive_data,len(receive_data))
    # 判断数据长度
    if len(receive_data) > 2+4+1+2+1: 
        # 查找包头
        head_idx = receive_data.find(b'\xEF\x01')
        if head_idx != -1: # 可能找到了包头
            # 对数据进行解析
            data = receive_data[0:10]
            result = struct.unpack(">HIBHB",data)
            # 判断确认码
            comfirm_code = result[4]
            
            data = receive_data[10:-2]
            receive_check_code = receive_data[-2:]
            # 自己重新去计算校验码
            check_code = sum(receive_data[6:-2])
            return receive_data , comfirm_code
        else:
            print("没有找到包头")
            return None,None
        
def finger_Register():
    data = bytearray()
    data.extend(b'\xEF\x01')
    data.extend(0xffffffff.to_bytes(4,byteorder="big"))
    # 01
    data.append(0x01)
    # 0003
    data.extend(0x0003.to_bytes(2,byteorder="big"))
    # 29
    data.append(0x29)
    # 校验和(002D（01 + 00 + 03 + 29）校验和是从包标识至校验和之间所有字节之和，包含包标识不包含校验和)
    data.extend(0x002D.to_bytes(2,byteorder="big"))
    # print(data)
    
    ser.write(data)
    
    finger_data , comfirm_code = Read_data_from_finger(1)
    if comfirm_code == 0x00:
        print("获取图像成功")
        return True
    elif comfirm_code == 0x01:
        print("收包失败")
    elif comfirm_code == 0x02:
        print("传感器上无手指")
    else:
        print("未知错误")
    return False

# 生成特征
def finger_GenerateFeature(BUFFERID):
    data = bytearray()
    data.extend(0xEF01.to_bytes(2,byteorder="big"))
    data.extend(0xffffffff.to_bytes(4,byteorder="big"))
    # 01
    data.append(0x01)
    # 0003
    data.extend(0x0004.to_bytes(2,byteorder="big"))
    # 02
    data.append(0x02)
    # BUFFERID
    data.append(BUFFERID)   
    # 校验和(002D（01 + 00 + 03 + 29）校验和是从包标识至校验和之间所有字节之和，包含包标识不包含校验和)
    check_code = sum(data[6:])
    data.extend(check_code.to_bytes(2,byteorder="big"))
    
    ser.write(data)
    
    data,comfirm_code = Read_data_from_finger(1)
    if comfirm_code == 0x00:
        print("生成特征成功")
        return True
    else:
        print("生成特征失败")
        return False
    
# 合并特征
def finger_RegModel():
    data = bytearray()
    data.extend(0xEF01.to_bytes(2,byteorder="big"))
    data.extend(0xffffffff.to_bytes(4,byteorder="big"))
    # 01
    data.append(0x01)
    # 0003
    data.extend(0x0003.to_bytes(2,byteorder="big"))
    # 02
    data.append(0x05)
    # 校验和(（01 + 00 + 03 + 05）校验和是从包标识至校验和之间所有字节之和，包含包标识不包含校验和)
    data.extend(0x0009.to_bytes(2,byteorder="big"))
    ser.write(data)
    data,comfirm_code = Read_data_from_finger(1)
    if comfirm_code == 0x00:
        print("合并特征成功")
        return True
    else:
        print("合并特征失败")
        return False
def StoreChar(BufferID,PageID):
    data = bytearray()
    data.extend(0xEF01.to_bytes(2,byteorder="big"))
    data.extend(0xffffffff.to_bytes(4,byteorder="big"))
    # 01
    data.append(0x01)
    # 0003
    data.extend(0x0006.to_bytes(2,byteorder="big"))
    # 02
    data.append(0x06)
    # 校验和(（01 + 00 + 03 + 06）校验和是从包标识至校验和之间所有字节之和，包含包标识不包含校验和)
    data.append(BufferID)
    data.extend(PageID.to_bytes(2,byteorder="big"))
    comfirm = sum(data[6:])
    data.extend(comfirm.to_bytes(2,byteorder="big"))
    ser.write(data)
    data,comfirm_code = Read_data_from_finger(1)
    if comfirm_code == 0x00:
        print("存储特征成功")
        return True
    else:
        print("存储特征失败")
        return False
    
def SearchChar(StartPage,PageNum):
    data = bytearray()
    data.extend(0xEF01.to_bytes(2,byteorder="big"))
    data.extend(0xffffffff.to_bytes(4,byteorder="big"))
    # 01
    data.append(0x01)
    # 0007
    data.extend(0x0008.to_bytes(2,byteorder="big"))
    # 3E
    data.append(0x3E)
    # 校验和校验和是从包标识至校验和之间所有字节之和，包含包标识不包含校验和)
    data.extend(StartPage.to_bytes(2,byteorder="big"))
    data.extend(PageNum.to_bytes(2,byteorder="big"))
    comfirm = sum(data[6:])
    data.extend(comfirm.to_bytes(2,byteorder="big"))
    ser.write(data)
    data,comfirm_code = Read_data_from_finger(1)
    if comfirm_code == 0x00:
        print("搜索特征成功")
    else:
        print("搜索特征失败")

# 数据的保存
# BUFFERID = 1
# while True:
#     if finger_Register():
#         if finger_GenerateFeature(BUFFERID):
#             BUFFERID += 1
#     else:
#         time.sleep(1)
#     if BUFFERID > 5:
#         finger_RegModel()
#         StoreChar(1,1)
#         break

# 搜索
while True:
    # 获取图像
    if finger_Register():
        # 生成特征
        if finger_GenerateFeature(1):
            SearchChar(1,1)
            break