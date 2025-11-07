import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt
from numpy.ma.core import resize
from numpy.ma.extras import average


# cv.imshow('Image', img)
# cv.waitKey(0)

# resizedImg = cv.resize(img, (600,600), interpolation=cv.INTER_CUBIC)
# cv.imshow('img', resizedImg)
# cv.waitKey(0)
#
# # canny Edge
# #    1.Convert to grayscale
#
# grayImg = cv.cvtColor(resizedImg, cv.COLOR_BGR2GRAY)
# # cv.imshow('GrayscaleImage', grayImg)
# # cv.waitKey(0)
#
# #    2. blur
# blurredImg = cv.GaussianBlur(grayImg,(5,5),cv.BORDER_DEFAULT)
# # cv.imshow('BlurredImage', blurredImg)
# cannyImg = cv.Canny(blurredImg, 100, 200)
# cv.imshow('Canny', cannyImg)
# cv.waitKey(0)

# One Canny Function-
def Canny(img):
    #    1.Convert to grayscale
    grayImg = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
    #    2. blur
    blurredImg = cv.GaussianBlur(grayImg, (5, 5), 0)
    cannyImg = cv.Canny(blurredImg, 50, 150)
    return cannyImg

# Region of Interest
def ROI(img):
    height = img.shape[0]
    width = img.shape[1]
    polygonTri = np.array([[
        (200, height), (1100, height), (550, 250)]])
    mask = np.zeros_like(img)
    cv.fillPoly(mask, polygonTri, 255)
    maskedImage = cv.bitwise_and(img, mask)
    return maskedImage

#display lines
def display_line(img, lines):
    line_image = np.zeros_like(img)
    if lines is not None:
        for line in lines:
            x1, y1, x2, y2 = line.reshape(4)
            cv.line(line_image, (x1, y1), (x2, y2), (255,0,0), 8)
    return line_image

def coordinates(img, line_params):
    # Expect [slope, intercept]
    if line_params is None:
        return None
    if len(line_params) != 2:
        return None

    slope, intercept = line_params

    # Guard against invalid values
    if slope == 0 or np.isinf(slope) or np.isnan(slope) or np.isnan(intercept):
        return None

    y1 = img.shape[0]
    y2 = int(y1 * (3/5))

    x1 = int((y1 - intercept) / slope)
    x2 = int((y2 - intercept) / slope)

    return np.array([x1, y1, x2, y2])

#average slope of lines
def average_slope(img, line):
    left_fit = []
    right_fit = []
    for line in lines:
        x1, y1, x2, y2 = line.reshape(4)
        parameters = np.polyfit((x1, x2), (y1, y2), 1)
        print(parameters)
        slope = parameters[0]
        intercept = parameters[1]
        if slope < 0:
            left_fit.append((slope,intercept))
        else:
            right_fit.append((slope,intercept))

    left_fit_average = np.average(left_fit, axis=0) if left_fit else None
    right_fit_average = np.average(right_fit, axis=0) if right_fit else None
    # print(left_fit_average, 'left')
    # print(right_fit_average, 'right')
    # print(left_fit)
    # print(right_fit)
    print("left_fit length:", len(left_fit))
    print("left_fit_average:", left_fit_average, "shape:", np.shape(left_fit_average))
    print("right_fit length:", len(right_fit))
    print("right_fit_average:", right_fit_average, "shape:", np.shape(right_fit_average))
    left_line = coordinates(img, left_fit_average)
    right_line = coordinates(img, right_fit_average)
    lane_lines = []
    if left_line is not None:
        lane_lines.append(left_line)
    if right_line is not None:
        lane_lines.append(right_line)

    return np.array(lane_lines) if lane_lines else None


# img = cv.imread('test_image.jpg')
# # -----resizedImg = cv.resize(img, (600, 600), interpolation=cv.INTER_CUBIC)
# lane_img = np.copy(img)
# canny = Canny(lane_img)
#
# croppedImg = ROI(canny)
# lines = cv.HoughLinesP(croppedImg, 2, np.pi/180, 100, np.array([]), minLineLength=30, maxLineGap=5)
# average_lines= average_slope(lane_img, lines)
# line_image = display_line(lane_img, average_lines)
# final_image = cv.addWeighted(lane_img, 0.8 , line_image, 1, 1)
# cv.imshow('Result', final_image)
# cv.waitKey(0)

# Over Video
cap = cv.VideoCapture("test2.mp4")
while (cap.isOpened()):
    _, frame = cap.read()
    canny = Canny(frame)
    croppedImg = ROI(canny)
    lines = cv.HoughLinesP(croppedImg, 2, np.pi / 180, 100, np.array([]), minLineLength=30, maxLineGap=5)
    average_lines = average_slope(frame, lines)
    line_image = display_line(frame, average_lines)
    final_image = cv.addWeighted(frame, 0.8, line_image, 1, 1)
    cv.imshow('Result', final_image)
    if cv.waitKey(1) == ord('q'):
        break
cap.release()
cv.destroyAllWindows()

# Region of Interest - matplotlib
# plt.imshow(canny)
# plt.show()
