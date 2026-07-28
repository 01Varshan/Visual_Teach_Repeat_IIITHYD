import faiss
import numpy as np

class FaissIndex:

    def __init__(self, dimension=None):
        if dimension is not None:
            self.index = faiss.IndexFlatIP(dimension)
        else:
            self.index = None

    def add(self, features):
        self.index.add(features)

    def search(self, query, k=5):
        return self.index.search(query, k)

    def save(self, filename):
        faiss.write_index(self.index, filename)

    def load(self, filename):
        self.index = faiss.read_index(filename)