# Project Flow: VisionAid AR for Visually Impaired People

## 1. Problem Statement
- **Context**: Over 36 million people worldwide are blind, and mobility remains a major challenge.
- **Current Solutions**: Guide sticks and dogs assist with navigation but fail to provide semantic information about the environment.
- **Goal**: Develop a system that enhances independence by integrating Augmented Reality (AR) for wayfinding and obstacle avoidance.

## 2. Existing Systems
- **Traditional Canes**: Provide tactile feedback but lack real-time information.
- **Smart Canes**: Incorporate sensors and GPS, offering enhanced obstacle detection and navigation assistance.
- **Guide Dogs**: Offer mobility and companionship but cannot communicate detailed environmental data.

## 3. Proposed System: VisionAid AR
- **Components**: Smart glasses and a glove with a camera and ultrasonic sensor.
- **Features**:
  - Real-time object detection using **YOLO v8/v9** and **OpenCV**.
  - Text-to-speech for text recognition via **Tesseract OCR** and **Google Cloud Vision**.
  - Spatial audio cues for navigation.
  - Social interaction features like facial recognition.
  - Family monitoring through a **Firebase** and **Node.js** web dashboard.

## 4. System Requirements
- **Languages**:
  - **Python**: For object detection, text-to-speech, and sensor data processing.
  - **Node.js**: For backend and web dashboard development.
  - **C++**: For low-level control of hardware components like sensors.
- **Frameworks**:
  - **Flask**: For developing the server-side logic.
  - **Express.js**: For handling the web dashboard.
- **Hardware**:
  - **Camera Module**: To capture real-time visual data.
  - **Ultrasonic Sensor (HC-SR04)**: For distance measurement.
  - **Accelerometer (MPU6050)**: To track movement.
- **Libraries**:
  - **OpenCV**, **YOLO v8/v9**: For object recognition.
  - **Tesseract OCR**: For converting text into speech.
  - **gTTS**, **pyttsx3**: For speech synthesis.
  - **Firebase Admin SDK**: For real-time family monitoring.
  - **PyAudio**, **Pygame**, **Socket.IO**: For real-time feedback and user interaction.

## 5. Development Phases

### Phase 1: Data Collection & Model Training
- **Collect Data**: For object detection models using camera feed.
- **Train Model**: Using the collected data to improve object recognition.
- **Testing & Validation**: Ensure the model's accuracy in recognizing objects.

### Phase 2: Hardware Integration
- **Configure Raspberry Pi**: Connect with sensors, camera, and other hardware components.
- **Test Object Detection**: Ensure sensors like ultrasonic and accelerometer provide accurate feedback.
  
### Phase 3: Feedback Mechanism
- **Audio Feedback**: Use **gTTS** and **Tesseract OCR** to respond with speech output when detecting objects and reading text.
  
### Phase 4: Dashboard & Control
- **Web Dashboard**: Develop a real-time interface using **Firebase** and **Node.js** for family members to monitor the user's location.
- **Testing**: Ensure all hardware and software components work together seamlessly.

### Phase 5: Final Testing & Deployment
- **Complete Testing**: Conduct field tests to validate the effectiveness of the AR glasses.
- **Adjust for Real-World Usage**: Refine based on feedback from visually impaired individuals.

## 6. Timeline

- **Aug - Sep**: Data collection and model training.
- **Oct**: Configuring Raspberry Pi and hardware testing.
- **Nov**: Feedback mechanisms testing with audio and text recognition.
- **Dec - Jan**: Dashboard development.
- **Feb - Mar**: Final testing and deployment.

## 7. Conclusion
The VisionAid AR project integrates advanced technologies to provide an enhanced navigation and interaction experience for visually impaired individuals, increasing independence and safety.
