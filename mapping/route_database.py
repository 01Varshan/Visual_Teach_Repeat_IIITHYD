import pickle


class RouteDatabase:

    def __init__(self):
        self.keyframes = []

    def add_keyframe(self, frame_id, global_descriptor, keypoints, descriptors, x, y, z):
        self.keyframes.append({
            "frame_id": frame_id,
            "global_descriptor": global_descriptor,
            "keypoints": keypoints,
            "descriptors": descriptors,
            "x": x,
    "y": y,
    "z": z,
})

    def save(self, filename):
        with open(filename, "wb") as f:
            "z": z,
        })

    def save(self, filename):
        with open(filename, "wb") as f:
            pickle.dump(self.keyframes, f)

    def load(self, filename):
        with open(filename, "rb") as f:
            self.keyframes = pickle.load(f)