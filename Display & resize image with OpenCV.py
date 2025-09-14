import cv2
image=cv2.imread("hiffpy.jpg")
cv2.namedWindow("hiffpy",cv2.WINDOW_NORMAL)
gray_image=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
cv2.resizeWindow("hiffpy",800,800)
cv2.imshow("hiffpy",gray_image)
cv2.waitKey(0)
