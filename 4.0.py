import numpy as np
import matplotlib.pyplot as plt

def padding(image, filtersize,x):
    a, b, c = np.shape(image)
    add = filtersize // 2
    output = np.zeros((a + 2 * add, b + 2 * add, c), dtype=float)
    output[add:add + a, add:add + b] = image.astype(float)

    if x=='reflect':
        top_strip = output[add : add + add, add : add + b]
        bottom_strip = output[a : a + add, add : add + b]
        left_strip = output[add : add + a, add : add + add]
        right_strip = output[add : add + a, b : b + add]

        output[0:add, add : add + b] = np.flipud(top_strip)
        output[a + add : a + 2 * add, add : add + b] = np.flipud(bottom_strip)
        output[add : add + a, 0:add] = np.fliplr(left_strip)
        output[add : add + a, b + add : b + 2 * add] = np.fliplr(right_strip)

        top_left_corner = output[add : add + add, add : add + add]
        top_right_corner = output[add : add + add, b : b + add]
        bottom_left_corner = output[a : a + add, add : add + add]
        bottom_right_corner = output[a : a + add, b : b + add]

        output[0:add, 0:add] = np.flipud(np.fliplr(top_left_corner))
        output[0:add, b + add : b + 2 * add] = np.flipud(np.fliplr(top_right_corner))
        output[a + add : a + 2 * add, 0:add] = np.flipud(np.fliplr(bottom_left_corner))
        output[a + add : a + 2 * add, b + add : b + 2 * add] = np.flipud(np.fliplr(bottom_right_corner))

    if x=='copy':
        output[0:add, add : add + b] = output[add, add : add + b]
        output[a + add : a + 2 * add, add : add + b] = output[a + add - 1, add : add + b]
        output[add : add + a, 0:add] = output[add : add + a, add : add + 1]
        output[add : add + a, b + add : b + 2 * add] = output[add : add + a, b + add - 1 : b + add]

        output[0:add, 0:add] = output[add, add]
        output[0:add, b + add : b + 2 * add] = output[add, b + add - 1]
        output[a + add : a + 2 * add, 0:add] = output[a + add - 1, add]
        output[a + add : a + 2 * add, b + add : b + 2 * add] = output[a + add - 1, b + add - 1]

    if x=='wrap':
        output[0:add, add : add + b] = output[a : a + add, add : add + b]
        output[a + add : a + 2 * add, add : add + b] = output[add : add + add, add : add + b]
        output[add : add + a, 0:add] = output[add : add + a, b : b + add]
        output[add : add + a, b + add : b + 2 * add] = output[add : add + a, add : add + add]

        output[0:add, 0:add] = output[a : a + add, b : b + add]
        output[0:add, b + add : b + 2 * add] = output[a : a + add, add : add + add]
        output[a + add : a + 2 * add, 0:add] = output[add : add + add, b : b + add]
        output[a + add : a + 2 * add, b + add : b + 2 * add] = output[add : add + add, add : add + add]

    out = output / 255.0
    fig, axes = plt.subplots(1, 1, figsize=(6, 6))
    axes.imshow(out)
    axes.set_title(f'Optimized Padding (size={filtersize})')
    axes.axis('off')
    plt.show()

img = plt.imread('lena.jpg')
a=int(input("Enter filter size: "))
if a%2==0:
    a+=1
b=input("Enter padding type (reflect/copy/wrap): ")
padding(img, a,b)