import numpy as np

def conv(arr1, arr2):
    h1, w1 = arr1.shape
    h2, w2 = arr2.shape

    h = h1 - h2 + 1
    w = w1 - w2 + 1

    output = np.zeros((h, w))
    for i in range(h):
        for j in range(w):
            tmp = arr1[i : i + h2, j : j + w2]
            output[i, j] = np.sum(tmp * arr2)

    return output


arr1 = np.array(eval(input()))
arr2 = np.array(eval(input()))
print(conv(arr1, arr2))