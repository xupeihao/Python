name_list = ['袁腾飞', '罗永浩', '俞敏洪', '李永乐', '王芳芳', '马云', '李彦宏', '马化腾']

room_list=[[],[],[]]

#每个办公室至少两个人
import random

for name in name_list:
    room = random.randint(0,2)
    room_list[room].append(name)

print(room_list)

for i in range(3):
    print(f"办公室{i+1}的人数为{len(room_list[i])}")
    for name in room_list[i]:
        print(name)
    print('*'*20)