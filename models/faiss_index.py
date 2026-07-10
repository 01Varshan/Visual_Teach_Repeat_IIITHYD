import faiss
import numpy as np

class FaissIndex:

    def __init__(self, dimension):
        self.index = faiss.IndexFlatIP(dimension)

    def add(self, features):
        self.index.add(features)

    def search(self, query, k=5):
        return self.index.search(query, k)