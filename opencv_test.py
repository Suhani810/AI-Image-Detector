import cv2

image = cv2.imread("dataset/cat.png")

cv2.imshow("Cat Image", image)

cv2.waitKey(0)

cv2.destroyAllWindows()