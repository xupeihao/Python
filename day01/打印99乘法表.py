i = 0
while i<9:
    i += 1
    j = 1
    while j<=i:
        #print(f"{i}*{j}={i*j}",end="\t")
        print("%d*%d=%d"%(i,j,i*j),end="\t")
        j += 1
    print()
    