import numpy as np
import matplotlib.pyplot as plt
import cv2 
def gs(size,o):
    center=size//2
    filter=np.zeros((size,size))
    for i in range(0,size):
        for j in range(0,size):
            x=j-center
            y=i-center
            filter[i,j]=np.exp(-(x**2+y**2)/(2*o**2))/(2*np.pi*o**2)
    filter=filter/np.sum(filter)
    return filter

def convolute (image,filter):
    output=np.zeros_like(image)
    h,w=np.shape(image)
    x,y=np.shape(filter)
    x1=x//2
    y1=y//2
    padded_image = np.pad(image, ((x1,x1), (y1,y1)), mode='reflect')
    for i in range(x1,x1+h):
        for j in range(y1,y1+w):
            a=padded_image[i-x1:i+x1+1,j-y1:j+y1+1]
            result=np.sum(a*filter)
            output[i-x1,j-y1]=result
    return output


size=int(input('请输入大小'))

o=float(input('请输入标准差'))
if size%2==0:
    size+=1

filter=gs(size,o)
img=plt.imread('lena.jpg')
img_float = img.astype(float) / 255.0
img0=np.zeros_like(img_float)
for i in range(3):
    img0[:,:,i]=convolute(img_float[:,:,i],filter)
img0=np.clip(img0,0,1)

cv2_img = cv2.GaussianBlur(img, (size, size), o)

fig, axes = plt.subplots(1, 3, figsize=(18, 6))
axes[0].imshow(img)
axes[0].set_title('original')
axes[0].axis('off')

axes[1].imshow(img0)
axes[1].set_title(f'filter by hands {size}x{size}, σ: {o}')
axes[1].axis('off')

axes[2].imshow(cv2_img)
axes[2].set_title(f'filter by cv2 {size}x{size}, σ: {o}')
axes[2].axis('off')

plt.tight_layout()
plt.show()

