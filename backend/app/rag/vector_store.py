# import faiss
# import pandas as pd
# from app.rag.embedder import embed

# class VectorStore:
#     def __init__(self, csv_path):
#         self.df = pd.read_csv(csv_path)
#         self.texts = self.df["question"].tolist()
#         self.answers = self.df["answer"].tolist()
#         embeddings = embed(self.texts)

#         self.index = faiss.IndexFlatL2(len(embeddings[0]))
#         self.index.add(embeddings)

#     def search(self, query_embedding, top_k=3):
#         distances, indices = self.index.search(query_embedding, top_k)
#         results = []
#         for i in indices[0]:
#             results.append({
#                 "question": self.texts[i],
#                 "answer": self.answers[i]
#             })
#         return results


import os
import pandas as pd
import faiss
from app.rag.embedder import embed

class VectorStore:
    def __init__(self, csv_path: str):
        """
        csv_path example: 'data/faqs.csv'
        """

        # Resolve project root directory
        project_root = os.path.abspath(
            os.path.join(os.path.dirname(__file__), "../../../")
        )

        full_path = os.path.join(project_root, csv_path)

        if not os.path.exists(full_path):
            raise FileNotFoundError(f"FAQ file not found at: {full_path}")

        self.df = pd.read_csv(full_path)
        self.texts = self.df["question"].tolist()
        self.answers = self.df["answer"].tolist()

        embeddings = embed(self.texts)
        self.index = faiss.IndexFlatL2(len(embeddings[0]))
        self.index.add(embeddings)

    def search(self, query_embedding, top_k=3):
        distances, indices = self.index.search(query_embedding, top_k)
        return [
            {
                "question": self.texts[i],
                "answer": self.answers[i]
            }
            for i in indices[0]
        ]
