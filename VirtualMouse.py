import cv2 as cv
import HandDetectionModule 
from cvzone.HandTrackingModule import HandDetector
import pyautogui as cursor

capture = cv.VideoCapture(0)

hand_detect = HandDetectionModule.handTracker(maxHands=1)
detector = HandDetector(maxHands=1, detectionCon=0.1)

width,height = cursor.size()
capture.set(cv.CAP_PROP_FRAME_WIDTH,width)
capture.set(cv.CAP_PROP_FRAME_HEIGHT,height)

while True:
    istrue, video = capture.read()
    video = cv.flip(video,1)
    video = cv.putText( video ,"By Vini & Team",(1600,1000),cv.FONT_HERSHEY_SIMPLEX,1,(245, 169, 228),2,cv.LINE_AA) #Credits info
    video = hand_detect.handsFinder(video)#to detect the hand(htm)
    hands,istrue = detector.findHands(video, draw=False) #to find all fingers(htm)
    Position= hand_detect.positionFinder(video,draw=False)#to find the postion of all finger(cvzone)
    
    if len(Position) != 0:
        pointer_x = Position[8][1]
        pointer_y = Position[8][2]
        #print(pointer_x,pointer_y)
        
        cv.circle(video,(pointer_x,pointer_y),10,(1,1,1),cv.FILLED)
        cursor.moveTo(pointer_x,pointer_y)
        cursor.FAILSAFE

        if hands:#to check if there is hands
            lmlist = hands[0]#hands[0] to get all fingers
            finger_up = detector.fingersUp(lmlist)
            if finger_up == [0,1,0,0,0]:#to check if all the fingers are lifted to click
                cursor.click() 
                #print("It is clicked")
            if finger_up == [0,0,1,0,0]:
                break
    cv.imshow("VirtualMouse",video)
    
    if(cv.waitKey(1) & 0xFF==ord("d")):
        break
 

