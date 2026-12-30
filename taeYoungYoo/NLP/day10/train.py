import mlflow
import mlflow.sklearn
import optuna

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

from mlflow.models import infer_signature


# ============================================================
# 1. MLflow Tracking Server 설정
# ============================================================

mlflow.set_tracking_uri(
    "http://127.0.0.1:5000"
)


# ============================================================
# 2. MLflow Experiment 설정
# ============================================================

mlflow.set_experiment(
    "iris-randomforest-optuna"
)


# ============================================================
# 3. 데이터 불러오기
# ============================================================

iris = load_iris(as_frame=True)

X = iris.data
y = iris.target


# ============================================================
# 4. Train / Validation / Test 분리
# ============================================================

# 우선 Test 데이터 20% 분리
X_train_val, X_test, y_train_val, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    shuffle=True,
    stratify=y
)


# 남은 80%에서 Validation 데이터 분리
X_train, X_valid, y_train, y_valid = train_test_split(
    X_train_val,
    y_train_val,
    test_size=0.25,
    random_state=42,
    shuffle=True,
    stratify=y_train_val
)


print("Train size:", len(X_train))
print("Validation size:", len(X_valid))
print("Test size:", len(X_test))


# ============================================================
# 5. Optuna Objective 함수
# ============================================================

def objective(trial):

    # --------------------------------------------------------
    # 5-1. Optuna가 탐색할 하이퍼파라미터
    # --------------------------------------------------------

    n_estimators = trial.suggest_int(
        "n_estimators",
        50,
        300,
        step=50
    )

    max_depth = trial.suggest_int(
        "max_depth",
        1,
        10
    )

    min_samples_split = trial.suggest_int(
        "min_samples_split",
        2,
        10
    )

    min_samples_leaf = trial.suggest_int(
        "min_samples_leaf",
        1,
        5
    )


    # --------------------------------------------------------
    # 5-2. MLflow Run 시작
    # --------------------------------------------------------

    with mlflow.start_run(
        run_name=f"trial_{trial.number}"
    ):

        # ----------------------------------------------------
        # 5-3. 모델 생성
        # ----------------------------------------------------

        model = RandomForestClassifier(
            n_estimators=n_estimators,
            max_depth=max_depth,
            min_samples_split=min_samples_split,
            min_samples_leaf=min_samples_leaf,
            random_state=42
        )


        # ----------------------------------------------------
        # 5-4. 모델 학습
        # ----------------------------------------------------

        model.fit(
            X_train,
            y_train
        )


        # ----------------------------------------------------
        # 5-5. Validation 예측
        # ----------------------------------------------------

        valid_predictions = model.predict(
            X_valid
        )


        # ----------------------------------------------------
        # 5-6. Validation Accuracy
        # ----------------------------------------------------

        valid_accuracy = accuracy_score(
            y_valid,
            valid_predictions
        )


        # ----------------------------------------------------
        # 5-7. MLflow Parameter 기록
        # ----------------------------------------------------

        mlflow.log_param(
            "n_estimators",
            n_estimators
        )

        mlflow.log_param(
            "max_depth",
            max_depth
        )

        mlflow.log_param(
            "min_samples_split",
            min_samples_split
        )

        mlflow.log_param(
            "min_samples_leaf",
            min_samples_leaf
        )


        # ----------------------------------------------------
        # 5-8. MLflow Metric 기록
        # ----------------------------------------------------

        mlflow.log_metric(
            "valid_accuracy",
            valid_accuracy
        )


        print(
            f"Trial {trial.number} | "
            f"Accuracy: {valid_accuracy:.4f}"
        )


        # ----------------------------------------------------
        # Optuna에게 점수 반환
        # ----------------------------------------------------

        return valid_accuracy


# ============================================================
# 6. Optuna Study 생성
# ============================================================

study = optuna.create_study(
    direction="maximize"
)


# ============================================================
# 7. 하이퍼파라미터 탐색
# ============================================================

study.optimize(
    objective,
    n_trials=20
)


# ============================================================
# 8. Best Parameter 확인
# ============================================================

print("\n")
print("===================================")
print("Optuna Search Finished")
print("===================================")

print(
    f"Best Validation Accuracy: "
    f"{study.best_value:.4f}"
)

print(
    "Best Parameters:"
)

for key, value in study.best_params.items():
    print(
        f"{key}: {value}"
    )


# ============================================================
# 9. Best Parameter로 최종 모델 생성
# ============================================================

best_model = RandomForestClassifier(
    **study.best_params,
    random_state=42
)


# ============================================================
# 10. Train + Validation 데이터로 다시 학습
# ============================================================

best_model.fit(
    X_train_val,
    y_train_val
)


# ============================================================
# 11. Test 데이터로 최종 평가
# ============================================================

test_predictions = best_model.predict(
    X_test
)

test_accuracy = accuracy_score(
    y_test,
    test_predictions
)


print(
    f"Final Test Accuracy: "
    f"{test_accuracy:.4f}"
)


# ============================================================
# 12. 최종 Best Model MLflow 저장
# ============================================================

with mlflow.start_run(
    run_name="BEST_MODEL"
):

    # Best Parameter 저장
    mlflow.log_params(
        study.best_params
    )

    # Validation 성능
    mlflow.log_metric(
        "best_valid_accuracy",
        study.best_value
    )

    # 최종 Test 성능
    mlflow.log_metric(
        "test_accuracy",
        test_accuracy
    )


    # --------------------------------------------------------
    # Model Signature
    # --------------------------------------------------------

    signature = infer_signature(
        X_train_val,
        best_model.predict(X_train_val)
    )


    # --------------------------------------------------------
    # Best Model 저장
    # --------------------------------------------------------

    mlflow.sklearn.log_model(
        sk_model=best_model,
        name="best_iris_randomforest",
        signature=signature,
        input_example=X_train_val.head(3),
        skops_trusted_types=[
            "sklearn.tree._tree.Tree"
        ]
    )


print("===================================")
print("Best Model Saved to MLflow!")
print("===================================")