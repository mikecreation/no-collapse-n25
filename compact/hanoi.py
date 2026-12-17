moves = (((i&-i).bit_length(),(i&i-1)%3,((i|i-1)+1)%3) for i in range(1,1<<25))
