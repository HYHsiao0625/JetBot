import cv2
import numpy as np

def cropped(img):
    # 取得圖片寬度和高度
    height, width = img.shape[:2]

    # 建立一個與原圖相同大小的黑色背景
    mask = np.zeros((height, width, 3), dtype=np.uint8)

    # 定義五個點的座標
    center_x = width // 2
    center_y = height // 3
    left_center_x = 0
    left_center_y = 3 * height // 4
    right_center_x = width
    right_center_y = 3 * height // 4

    # 建立五個點的座標陣列
    points = np.array([[center_x, center_y], [left_center_x, left_center_y], [0, height], [width, height], [right_center_x, right_center_y]], np.int32)

    # 在黑色背景上繪製填充多邊形
    cv2.fillPoly(mask, [points], (255, 255, 255))

    # 將原圖與遮罩圖進行位元運算，保留多邊形區域
    result = cv2.bitwise_and(img, mask)

    # 顯示結果
    #cv2.imshow('Result', result)
    #cv2.waitKey(0)
    #cv2.destroyAllWindows()
    cv2.imwrite('cropped_1.jpg', result)
    return result

image = cv2.imread('1.jpg')

cropped_image = cropped(image)

gray = cv2.cvtColor(cropped_image, cv2.COLOR_BGR2GRAY) #灰階轉換函式
cv2.imwrite("gray_1.jpg", gray)

filter = cv2.blur(gray, (5, 5)) #濾波轉換函式 (5, 5) 為模糊程度的參數
cv2.imwrite("filter_1.jpg", filter)


#以下為各種二值化轉換函式，可以一次取得多種結果比較
#ret, threshold = cv2.threshold(filter, 120, 240, cv2.THRESH_TOZERO)
"""
ret, output1 = cv2.threshold(filter, 160, 240, cv2.THRESH_BINARY)     # 如果大於 127 就等於 255，反之等於 0。
ret, output2 = cv2.threshold(filter, 160, 240, cv2.THRESH_BINARY_INV) # 如果大於 127 就等於 0，反之等於 255。
ret, output3 = cv2.threshold(filter, 160, 240, cv2.THRESH_TRUNC)      # 如果大於 127 就等於 127，反之數值不變。
ret, output4 = cv2.threshold(filter, 160, 240, cv2.THRESH_TOZERO)     # 如果大於 127 數值不變，反之數值等於 0。
ret, output5 = cv2.threshold(filter, 160, 240, cv2.THRESH_TOZERO_INV) # 如果大於 127 等於 0，反之數值不變。

output6 = cv2.adaptiveThreshold(filter, 240, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 5, 2)
output7 = cv2.adaptiveThreshold(filter, 240, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 5, 2)

cv2.imwrite('oxxostudio1.jpg', output1)
cv2.imwrite('oxxostudio2.jpg', output2)
cv2.imwrite('oxxostudio3.jpg', output3)
cv2.imwrite('oxxostudio4.jpg', output4)
cv2.imwrite('oxxostudio5.jpg', output5)
cv2.imwrite('oxxostudio6.jpg', output6)
cv2.imwrite('oxxostudio7.jpg', output7)
"""


ret, threshold = cv2.threshold(filter, 160, 255, cv2.THRESH_BINARY) #選出最佳的二值化結果
## 如果大於 160 就等於 255，反之等於 0。
cv2.imwrite("threshold_1.jpg", threshold)

kernel = np.ones((3, 5), dtype=np.uint8) #形態學運算參數
#kernel為一個3X5元素皆為1的numpy陣列
begin = cv2.morphologyEx(threshold, cv2.MORPH_OPEN, kernel, iterations=1)
#執行形態學開運算，迭代次數為1
end = cv2.morphologyEx(begin, cv2.MORPH_CLOSE, kernel, iterations=20)
#執行形態學閉運算，迭代次數為20
cv2.imwrite("morphology_1.jpg", end)

edge = cv2.Canny(end, 30, 100)
cv2.imwrite("edge_1.jpg", edge)

linesP = cv2.HoughLinesP(edge, 1, np.pi / 180, 80, None, 150, 38)
#使用Hough變換以檢測直線

line = np.copy(image)   
if linesP is not None:
    print(len(linesP))
    for i in range(0, len(linesP)):
        l = linesP[i][0]
        cv2.line(line, (l[0], l[1]), (l[2], l[3]), (0,0,255), 10, cv2.LINE_AA)
   
#cv2.imshow("Detected Lines", edge)
cv2.imwrite("Result_1.jpg", line)
cv2.waitKey(0)
cv2.destroyAllWindows()
