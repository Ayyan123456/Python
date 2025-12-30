import cv2
image=cv2.imread('example.jpg')
cv2.namedWindow('Loaded image',cv2.Window_Normal)
cv2.resizeWindow('Loaded image',800 500)
cv2.imshow('loaded Image',image)
cv2.waitkey(0)
cv2.destroyALLWindows()
print(f"Image Dimentions.(image.shape)")