import cv2
from ultralytics import YOLO

# Load the YOLOv8 model (use your custom or pretrained model path here)
model = YOLO("yolov8n.pt")

# Initialize the video capture (0 = default webcam)
cap = cv2.VideoCapture(0)

# Check if the video stream is opened
if not cap.isOpened():
    print("Error: Could not open video stream.")
    exit()

# Main loop for real-time object detection
while cap.isOpened():
    ret, frame = cap.read()

    if not ret:
        print("Error: Failed to grab a frame.")
        break

    # Perform object detection
    results = model(frame)

    # Loop through detected objects and draw bounding boxes with labels
    for result in results[0].boxes:
        class_id = results[0].names[result.cls.item()]  # Get the class name of detected object
        cords = result.xyxy[0].tolist()  # Coordinates of the bounding box
        cords = [int(x) for x in cords]
        conf = round(result.conf.item(), 2)  # Confidence score

        # Draw bounding box
        pt1 = (cords[0], cords[1])
        pt2 = (cords[2], cords[3])
        cv2.rectangle(frame, pt1, pt2, (0, 255, 0), 2)

        # Add label and confidence score
        cv2.putText(frame, f"{class_id} {conf}", (cords[0], cords[1] - 10), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

    # Display the frame with detections
    cv2.imshow('YOLOv8 Object Detection', frame)

    # Exit the loop if 'q' is pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release the video capture object and close display window
cap.release()
cv2.destroyAllWindows()
