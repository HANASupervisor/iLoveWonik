"""NLP 종합실습 시작 코드. TODO를 작성하며 단계별로 실행하세요."""
from pathlib import Path
import pandas as pd
import re
import joblib

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, classification_report, confusion_matrix, f1_score)

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "sample_intents.csv"
OUTPUT_DIR = ROOT / "outputs"
MODEl_PATH = OUTPUT_DIR / "final_model.joblib"
SEED = 42


def clean_text(text: str) -> str:
    """Checkpoint 2: 실습자가 선택한 정제 규칙을 적용합니다."""
    # TODO: 공백, 특수문자 등을 처리하되 분류에 중요한 정보를 지우지 않도록 판단합니다.
    # 일단 구현해놨으니 고도화한다
    try:
        text = str(text)

        # 앞뒤 공백 제거
        text = text.strip()

        # 여러 공백 -> 하나의 공백
        text = re.sub(r"\s+", " ", text)
        return text
    except Exception as e:
        print(f"[clean_text 오류] {e}")
        return ""


def build_baseline():
    """Checkpoint 3: TF-IDF와 분류기로 Pipeline을 만듭니다."""
    # TODO: TF-IDF와 분류기를 선택하거나 BERT 선택하고 모델 설정값을 기록합니다.
    baseline_model = Pipeline([
        ('tfidf', TfidfVectorizer()),
        ('classifier', LogisticRegression(random_state=SEED, max_iter=1000))
    ])
    return baseline_model


def evaluate_model(model, texts, labels):
    """Checkpoint 4: 여러 분류 지표와 혼동행렬을 확인합니다."""
    # TODO: Accuracy, class별 Precision/Recall/F1, Macro F1, Confusion Matrix.
    predictions = model.predict(texts)

    # Class 순서 고정
    class_names = sorted(labels.unique())

    # Accuracy
    accuracy = accuracy_score(labels, predictions)

    # Macro F1
    macro_f1 = f1_score(labels,predictions,average="macro")

    # Classification Report
    report = classification_report(
        labels,
        predictions,
        labels=class_names,
        output_dict=True,
        zero_division=0
    )

    # Confusion Matrix
    cm = confusion_matrix(labels, predictions, labels=class_names)

    print("\n[Accuracy]")
    print(accuracy)

    print("\n[Macro F1]")
    print(macro_f1)

    print("\n[Classification Report]")
    print(
        classification_report(
            labels,
            predictions,
            zero_division=0
        )
    )

    print("\n[Confusion Matrix]")
    print("Label 순서:", class_names)
    print(cm)

    return {
        "predictions": predictions,
        "accuracy": accuracy,
        "macro_f1": macro_f1,
        "report": report,
        "confusion_matrix": cm,
        "class_names": class_names
    }


def build_improved_model():
    """Checkpoint 6: 오류 분석에 근거한 변경을 한 가지 이상 반영합니다."""
    # TODO: 무엇을 왜 바꾸었는지 report.md에 먼저 기록합니다.
    improved_model = Pipeline([
        ('tfidf', TfidfVectorizer(analyzer='char', ngram_range=(2, 4))),
        ('classifier', LogisticRegression(random_state=SEED, max_iter=1000))
    ])
    return improved_model


def predict(text: str, final_model):
    """Checkpoint 7: 학습 시와 같은 Pipeline으로 label을 예측합니다."""
    # TODO: 한 문장의 label을 반환합니다.
    # 학습 때와 동일한 정제 적용
    cleaned_text = clean_text(text)

    # Pipeline을 이용한 예측
    prediction = final_model.predict([cleaned_text])
    return prediction[0]


def main():
    OUTPUT_DIR.mkdir(exist_ok=True)
    df = pd.read_csv(DATA_PATH, encoding="utf-8-sig")
    print("행/열:", df.shape)
    print("컬럼:", df.columns.tolist())
    print("Label 분포:\n", df["label"].value_counts(dropna=False))
    # TODO 1: 결측·빈 문장·중복 처리와 Train/Validation/Test 분할.
    print('Text 결측:', df['text'].isnull().sum())
    print('Label 결측:', df['label'].isnull().sum())
    # 빈문장 검사하기
    blank_mask = df['text'].fillna("").str.strip().eq("")
    print('빈문장 수:', blank_mask.sum())
    # 중복 확인
    print('중복 행 수:', df.duplicated().sum())
    # 정제결과를 새로운 컬럼 만들어서 넣기
    # label이 없는 데이터는 학습할 수 없으므로 제거
    df = df.dropna(subset=["label"]).copy()
    # text 결측값은 빈 문자열로 변경
    df["text"] = df["text"].fillna("")

    # 텍스트 정제
    df['clean_text'] = df['text'].apply(clean_text)
    print('정제 후 빈 문장:', df['clean_text'].eq("").sum())
    print('정제 후 중복:', df['clean_text'].duplicated().sum())

    # 정제 후 빈문장 제거(빈문장 없긴하지만 코드 재사용위해 일단 만들어놓음)
    df = df[df["clean_text"] != ""].copy()
    
    # 같은 정제 문장에 서로 다른 label이 존재하는지 확인
    label_conflict = (
    df.groupby("clean_text")["label"]
    .nunique()
    )

    label_conflict = label_conflict[label_conflict > 1]

    print("\nLabel 충돌 문장 수:", len(label_conflict))

    # 중복 제거(중복없긴하지만 코드 재사용위해 일단 만들어놓음)
    df = df.drop_duplicates(
    subset=["clean_text", "label"]
    ).copy()
    
    # 데이터 전처리 전후 비교
    print("\n[정제 전/후 예시]")
    print(df[["text", "clean_text"]].head(3))
    
    # train/validation/test 분할
    train_df, temp_df = train_test_split(df, test_size=0.4, 
                                         stratify=df['label'], random_state=SEED)
    val_df, test_df = train_test_split(temp_df, test_size=0.5,
                                       stratify=temp_df['label'], random_state=SEED)
    print("Train:", train_df.shape)
    print(train_df["label"].value_counts())
    print("Validation:", val_df.shape)
    print(val_df["label"].value_counts())
    print("Test:", test_df.shape)
    print(test_df["label"].value_counts())
    # TODO 2: 정제 함수와 Pipeline. 학습 가능한 변환기는 Train에만 fit.
    baseline_model = build_baseline()
    print('\n[Baseline Pipeline]')
    print(baseline_model)
    
    # TODO 3: Baseline 학습.
    baseline_model.fit(train_df['clean_text'], train_df['label'])
    print("\nBaseline 학습 완료")
    
    # TODO 4: Validation 지표와 혼동행렬.
    baseline_result = evaluate_model(baseline_model, val_df['clean_text'], val_df['label'])
    val_pred = baseline_result["predictions"]
    print(f"validaton 예측 결과: {val_pred}")
    print(f"validation 실제 Label: {val_df['label'].to_numpy()}")
    
    # TODO 5: 오분류를 추출하고 수작업 분석 컬럼을 생성.
    # validation 결과를 복사
    error_df = val_df.copy()

    # 예측 label 추가
    error_df['predicted_label'] = val_pred

    # 실제 label과 예측 label이 다른 행만 추출
    error_df = error_df[error_df['label'] != error_df['predicted_label']].copy()

    # 제출 형식에 맞게 컬럼 이름 변경
    error_df = error_df.rename(columns={
        'label': 'true_label'
    })

    # 수작업 분석용 컬럼 생성
    error_df["error_type"] = ""
    error_df["cause"] = ""
    error_df["improvement_idea"] = ""

    # 필요한 컬럼만 선택
    error_df = error_df[
        [
            "text",
            "true_label",
            "predicted_label",
            "error_type",
            "cause",
            "improvement_idea"
        ]
    ]

    print("\n[Validation 오분류]")
    print(error_df)

    print("\n오분류 개수:", len(error_df))

    # CSV 저장
    error_path = OUTPUT_DIR / "error_analysis.csv"

    error_df.to_csv(
        error_path,
        index=False,
        encoding="utf-8-sig"
    )

    print("\nError Analysis 저장 완료:")
    print(error_path)


    # TODO 6: 한 가지 이상 개선한 모델 학습 및 같은 Validation 재평가.
    print("\n[Improved Model]")
    
    improved_model = build_improved_model()
    print('[Improved Pipeline]')
    print(improved_model)

    # Baseline과 동일한 Train 데이터로 학습
    improved_model.fit(train_df['clean_text'], train_df['label'])

    print("\nImproved Model 학습 완료")


    # Baseline과 동일한 Validation 데이터로 평가
    improved_result = evaluate_model(
        improved_model,
        val_df["clean_text"],
        val_df["label"]
    )

    comparison_df = pd.DataFrame([
        {
            "model": "baseline",
            "accuracy": baseline_result["accuracy"],
            "macro_f1": baseline_result["macro_f1"]
        },
        {
            "model": "improved",
            "accuracy": improved_result["accuracy"],
            "macro_f1": improved_result["macro_f1"]
        }
    ])

    print("\n[Baseline vs Improved]")
    print(comparison_df)

    comparison_path = OUTPUT_DIR / "model_comparison.csv"

    comparison_df.to_csv(
        comparison_path,
        index=False,
        encoding="utf-8-sig"
    )

    print("\nModel Comparison 저장 완료:")
    print(comparison_path)

    # TODO 7: 최종 모델 선택 후 새 문장 3건 이상 예측.
    final_model = improved_model

    joblib.dump(final_model, MODEL_PATH)
    print('\n Final Model 저장 완료:')
    print(MODEL_PATH)

    print("\n" + "=" * 60)
    print("[Final Model]")
    print("=" * 60)
    print("Improved Model 선택")


    # Test 데이터 최종 평가
    print("\n[Test Evaluation]")

    test_result = evaluate_model(
        final_model,
        test_df["clean_text"],
        test_df["label"]
    )
    # Test Confusion Matrix CSV 저장
    confusion_df = pd.DataFrame(
        test_result["confusion_matrix"],
        index=test_result["class_names"],
        columns=test_result["class_names"]
    )

    confusion_path = OUTPUT_DIR / "confusion_matrix.csv"

    confusion_df.to_csv(
        confusion_path,
        encoding="utf-8-sig"
    )

    print("\nConfusion Matrix 저장 완료:")
    print(confusion_path)

    print("\nTest Accuracy:")
    print(test_result["accuracy"])

    print("\nTest Macro F1:")
    print(test_result["macro_f1"])

    sample_texts = [
    "다음 수업은 언제 시작하나요?",
    "카드 결제가 가능한가요?",
    "강의 영상이 재생되지 않습니다."
    ]

    print("\n[새 문장 예측]")

    for text in sample_texts:

        result = predict(
            text,
            final_model
        )

        print(
            f"{text} -> {result}"
        )

    # TODO 8: 같은 기준 비교표 및 한계를 report.md에 기록.

if __name__ == "__main__":
    main()
