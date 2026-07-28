import faiss
import numpy as np

from models.feature_extractor import FeatureExtractor
from models.faiss_index import FaissIndex
from mapping.route_database import RouteDatabase

_feature_extractor = None
_faiss_index = None
_route_db = None

def _initialize():
    global _feature_extractor, _faiss_index, _route_db
    if _feature_extractor is None:
        _feature_extractor = FeatureExtractor()
    if _faiss_index is None:
        _faiss_index = FaissIndex()
        _faiss_index.load("database/faiss.index")
    if _route_db is None:
        _route_db = RouteDatabase()
        _route_db.load("route_database/route.pkl")

def retrieve(image, k=5):
    _initialize()
    
    descriptor = _feature_extractor.extract(image).astype(np.float32)
    faiss.normalize_L2(descriptor)
    
    distances, indices = _faiss_index.search(descriptor, k)
    
    top_k_indices = [i for i in indices[0] if i != -1]
    frame_ids = [_route_db.keyframes[i]["frame_id"] for i in top_k_indices]
    
    return frame_ids
