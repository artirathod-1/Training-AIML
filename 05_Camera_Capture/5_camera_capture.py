#openCV library is used here
import cv2

#for accessing the camera, 0 default laptop webcam
camera=cv2.VideoCapture(0)

photoCount = 0

if not camera.isOpened():
    print("Error while opeining camera")
else:
    print("Enter space to capture image")
    print("Press esc to exit")

    while True:
        #ret is boolean value which tells us whether fame was captured successfully or not
        ret,frame=camera.read()

        if not ret:
            print("Failed to capture image")
            break

        #imshow() display image/video in separate window, first argument is window name and second is image/video to be displayed
        cv2.imshow("camera",frame)

        #waitKey() waits for user to type key
        key=cv2.waitKey(1)
        
        if key==32:#space key=32

            #imwrite() saves image to folder, first argument is file name and second is image to be saved
            photoCount +=1
            cv2.imwrite(f"captured_image_{photoCount}.jpg",frame)
            print("Image captured successfully")
            break
        elif key==27: #esc key=27
            print("Camera closed")
            break

camera.release()#frees up the camera resource
cv2.destroyAllWindows()#closes all OpenCV windows
