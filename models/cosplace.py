import sys
from pathlib import Path

import cv2
import numpy as np
import torch

# Add CosPlace repository to Python path
COSPLACE_DIR = Path.home() / "projects" / "CosPlace"
sys.path.append(str(COSPLACE_DIR))

from hubconf import get_trained_model


class CosPlaceExtractor:

    def __init__(self):
        self.device = torch.device(
            "cuda" if torch.cuda.is_available() else "cpu"
        )

        self.model = get_trained_model(
            backbone="ResNet18",
            fc_output_dim=512
        )

        weights = torch.load(
            Path(__file__).parent / "weights" / "ResNet18_512_cosplace.pth",
            map_location=self.device,
        )

        self.model.load_state_dict(weights)

        self.model.to(self.device)
        self.model.eval()

    def extract(self, image):

        image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

        image = cv2.resize(image, (512, 512))

        image = image.astype(np.float32) / 255.0

        image = torch.from_numpy(image)

        image = image.permute(2, 0, 1).unsqueeze(0)

        image = image.to(self.device)

        with torch.no_grad():
            descriptor = self.model(image)

        return descriptor.cpu().numpy()