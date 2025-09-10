import struct

buffer = b'\x01\x00\x00\x20\x00\x24\x00\x01\x5a'

result = struct.unpack(">I",buffer[3])
print(result)
