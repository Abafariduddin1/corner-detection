import cv2
import numpy

shapes = cv2.imread("L.4/shapes.jpg")
shapesg = cv2.cvtColor(shapes,cv2.COLOR_BGR2GRAY)
corners = cv2.goodFeaturesToTrack(shapesg,30,0.1,10,blockSize=3,useHarrisDetector=True,k=0.04)
corner = numpy.intp(corners)
for i in corner:
    x,y = i.ravel()
    cv2.circle(shapes,(x,y),5,(255,0,0),2)

cv2.imshow("window",shapes)
cv2.waitKey(0)
