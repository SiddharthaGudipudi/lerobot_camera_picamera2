import time 

class FakeCamera:
    def __init__(self, fps):
        self.fps = fps
        self.is_connected = False
        self.count =0

    def connect(self):
        self.is_connected = True

    def read(self):
        if not self.is_connected:
            raise RuntimeError("Camera is not connected.")
        time.sleep(1/self.fps)
        self.count += 1
        return f"Frame {self.count}"
    
    def disconnect(self):
        self.is_connected = False


cam = FakeCamera(fps=30)
print("Before:", cam.is_connected)
cam.connect()
print("After:", cam.is_connected)

start = time.time()
for i in range(60):
    frame = cam.read()
seconds = time.time() - start

print("Last:", frame)
print("Frames per second:", 60/seconds)
cam.disconnect()