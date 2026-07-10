from .cosplace import CosPlaceExtractor


class FeatureExtractor:

    def __init__(self):
        self.extractor = CosPlaceExtractor()

    def extract(self, image):
        return self.extractor.extract(image)