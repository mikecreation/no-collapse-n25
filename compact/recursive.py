def h(n,a,b,c):
 if n:
  yield from h(n-1,a,c,b)
  yield n,a,c
  yield from h(n-1,b,a,c)
moves=h(25,0,1,2)
