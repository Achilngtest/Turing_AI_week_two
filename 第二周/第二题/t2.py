def conv(feature: list, kernel: list) -> list:
    """
    conv二维卷积计算  
    
    参数：
    - feature: 特征矩阵（二维）
    - kernel: 卷积核（二维）
    
    返回：
    - result: 卷积结果矩阵（二维）
    """
    # 尺寸
    m, n = len(feature), len(feature[0])
    km, kn = len(kernel), len(kernel[0])
    # 结果尺寸计算
    out_h, out_w = m - km + 1, n - kn + 1
    # 初始化结果矩阵（0矩阵）
    result = [[0 for _ in range(out_w)] for _ in range(out_h)]

    # 卷积计算
    for i in range(out_h):
        for j in range(out_w):
            s = 0
            for ki in range(km):
                for kj in range(kn):
                    s += feature[i + ki][j + kj] * kernel[ki][kj]
            result[i][j] = s
    return result


# 示例
feature = [[1, 3, 4, 0, 1], [6, 6, 0, 1, 2], [
    1, 2, 4, 2, 0], [3, 4, 3, 0, 1], [2, 0, 1, 5, 2]]

kernel = [[2, 5, 0], [0, 1, 3], [1, 0, 2]]

res = conv(feature, kernel)
print(res)
