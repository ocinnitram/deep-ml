import numpy as np

def similarity(search, doc):
    # search: what someone typed, doc: a document
    # both count words: [cat, dog, fish]
    # "cat cat fish" -> np.array([2., 0., 1.])
    # Return one number. Higher means more similar.
    
    search_norm = np.linalg.norm(search)
    doc_norm = np.linalg.norm(doc)
    if search_norm == 0 or doc_norm == 0:
        return 0.0
    return np.dot(search, doc) / (search_norm * doc_norm)
