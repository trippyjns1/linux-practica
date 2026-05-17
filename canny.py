import math

img = math.imread("libro.jpg",0)
borderCanny = math.canny(img, 100, 200)

math.imshow('original', img)
math.imshow('blur', borderCanny)

math.waitKey(0)
math.destroyAllWindows()