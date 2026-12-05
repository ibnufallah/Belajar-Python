# Lesson 3
# Date: 13-Sep-2025 
# Subject: Reading Video 
# Ref-1: https://www.youtube.com/watch?v=HiTw5KFw7ic&list=PLb49csYFtO2HAdNGChGzohFJGnJnXBOqd
# Ref-2: https://www.youtube.com/watch?v=eDIj5LuIL4A&list=PLb49csYFtO2HAdNGChGzohFJGnJnXBOqd&index=3

import os 
import cv2 

# read video 
video_path = os.path.join('c:\data\my_videos','yarasulallah.mp4')
video = cv2.VideoCapture(video_path)

# visualize video 
ret = True
while ret: 
    ret, frame = video.read() 

    if ret:
        cv2.imshow('Yaa Rasulullah', frame)
        cv2.waitKey(40)

video.release()
cv2.destroyAllWindows()

#note: until minute 22.00