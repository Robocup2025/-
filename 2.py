import numpy as np
import cv2
import matplotlib.pyplot as plt

def gs(size,o):
    if size%2==0:
        size+=1
    center=size//2
    filter=np.zeros((size,size))
    for i in range(0,size):
        for j in range(0,size):
            x=j-center
            y=i-center
            filter[i,j]=np.exp(-(x**2+y**2)/(2*o**2))/(2*np.pi*o**2)
    filter=filter/np.sum(filter)
    return filter

def cv_gs(size,o):
    if size%2==0:
        size+=1
    g1=cv2.getGaussianKernel(size,o)
    g2=g1*g1.T
    return g2


size=int(input('请输入大小'))
o=float(input('请输入标准差'))

filter1=gs(size,o)
filter2=cv_gs(size,o)
if np.allclose(filter1, filter2)==True:
    print('两个核基本一样')

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
im1 = ax1.imshow(filter1, cmap='viridis')
ax1.set_title(f'by hands ( {size}x{size}, σ: {o})')
fig.colorbar(im1, ax=ax1, shrink=0.8) # 使用 shrink 调整颜色条大小
im2 = ax2.imshow(filter2, cmap='viridis')
ax2.set_title(f'by cv2 ({size}x{size}, σ: {o})')
fig.colorbar(im2, ax=ax2, shrink=0.8)
plt.tight_layout()
plt.show()