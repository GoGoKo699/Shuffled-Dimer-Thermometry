from math import exp,cos
for k in (1,2,17,1000):
    for g in (0,.005,.5,1,2,10):
        b = k if not g else min(k,1+1/g)
        assert max(1+j*exp(-g*j) for j in range(k+1)) <= 2*b
        if g>1:
            continue
        j = min(k,int(1/g)) if g else k
        v = exp(-g*j)
        assert j>=b/4 and v>=exp(-1)
        for h in range(j+1):
            p = v*(1+cos(.2*h))/2+(1-v)/2
            assert abs((2*p-1)/v-cos(.2*h))<1e-12
print('Visibility, information and conditional means checked')
