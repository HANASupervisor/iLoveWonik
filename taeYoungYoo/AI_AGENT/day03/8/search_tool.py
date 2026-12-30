"""TF-IDF 기반 회사 규정 검색 Tool."""
import json
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

DATA_PATH = Path(__file__).parent / "data" / "company_policies.json"


class PolicySearch:
    def __init__(self, data_path=DATA_PATH):
        self.policies = json.loads(Path(data_path).read_text(encoding="utf-8"))
        if not self.policies:
            raise ValueError("회사 규정 데이터가 비어 있습니다.")
        # 한글 형태소 분석기 설치 없이 사용할 수 있는 문자 n-gram 검색
        self.vectorizer = TfidfVectorizer(analyzer="char", ngram_range=(2, 4))
        corpus = [f"{p['title']} {p['title']} {p['category']} {p['content']}" for p in self.policies]
        self.matrix = self.vectorizer.fit_transform(corpus)

    def search(self, question: str, top_k: int = 3, min_score: float = 0.08) -> list[dict]:
        if not question or not question.strip():
            return []
        query = self.vectorizer.transform([question])
        scores = cosine_similarity(query, self.matrix).ravel()
        indices = scores.argsort()[::-1][:max(1, top_k)]
        return [
            {**self.policies[int(i)], "score": round(float(scores[i]), 4)}
            for i in indices if scores[i] >= min_score
        ]
