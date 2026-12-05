"""Recommender Agent: retrieval (TF-IDF) + rule-based re-ranking over the catalog."""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from data.products import PRODUCTS


class ProductRetriever:
    def __init__(self, products=PRODUCTS):
        self.products = products
        docs = [
            " ".join([p["name"], p["category"], p["description"],
                      " ".join(p["ingredients"]), " ".join(p["concerns"]),
                      " ".join(p["skin_types"])])
            for p in products
        ]
        self.vec = TfidfVectorizer(stop_words="english")
        self.matrix = self.vec.fit_transform(docs)

    def recommend(self, skin_type, concerns, notes="", budget=None, top_k=12):
        query = f"{skin_type} skin {' '.join(concerns)} {notes}"
        sims = cosine_similarity(self.vec.transform([query]), self.matrix)[0]
        results = []
        for p, sim in zip(self.products, sims):
            if budget and p["price"] > budget:
                continue
            concern_hit = len(set(concerns) & set(p["concerns"])) / max(len(concerns), 1)
            type_hit = 1.0 if skin_type in p["skin_types"] else 0.0
            score = 0.40 * float(sim) + 0.40 * concern_hit + 0.20 * type_hit
            matched = sorted(set(concerns) & set(p["concerns"]))
            reason = (f"Targets {', '.join(matched)}" if matched else "General care") + \
                     (f"; suited to {skin_type} skin" if type_hit else "")
            results.append({**p, "score": round(score * 100, 1), "reason": reason})
        results.sort(key=lambda x: x["score"], reverse=True)
        return results[:top_k]