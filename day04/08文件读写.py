f = open('abc.txt','w+')
f.write('hello world\n')
f.write('hello world\n')
f.write('hello world\n')
f.writelines(['hello world','hello world','hello world'])
f.close()

f = open('abc.txt','r')
data = f.read()
print(data)
f.close()


f = open('abc.txt','r')
data = f.readlines()
print(data)
for line in data:
    print(line)
f.close()



f = open('abc.txt','r')
data = f.readline()
print(data)
for line in data:
    print(line)
f.close()