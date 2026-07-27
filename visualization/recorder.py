import cv2


class DashboardRecorder:

    def __init__(self,
                 filename,
                 width,
                 height,
                 fps=20):

        fourcc = cv2.VideoWriter_fourcc(*'mp4v')

        self.writer = cv2.VideoWriter(
            filename,
            fourcc,
            fps,
            (width,height)
        )

    def write(self,image):

        self.writer.write(image)

    def close(self):

        self.writer.release()
