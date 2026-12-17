b=list('R'*25+'_'+'B'*25)
moves=[]
i=25
d=1
for n in [*range(1,26),25,*range(25,0,-1)]:
 for _ in range(n):
  j=i-d
  if b[j]!='RB'[d<0]:j-=d
  moves.append([b[j],j,i])
  b[i],b[j]=b[j],'_'
  i=j
 d=-d
