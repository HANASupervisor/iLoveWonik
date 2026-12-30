from pathlib import Path
import joblib
from main import clean_text

# 경로 설정
ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / 'outputs' / 'final_model.joblib'

# 예측 함수
def predict(text: str, final_model):
    """새 문장 하나를 입력 받아 label을 반환합니다."""
    pass