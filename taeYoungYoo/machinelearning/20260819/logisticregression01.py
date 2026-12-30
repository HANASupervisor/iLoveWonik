from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, roc_auc_score

cancer = load_breast_cancer()
# StandardScaler()로 평균이 0, 분산이 1로 데이터 분포도 변환
scaler = StandardScaler()
data_scaled = scaler.fit_transform(cancer.data)

X_train, X_test, y_train, y_test = train_test_split(data_scaled, cancer.target, test_size=0.3, random_state=0)

# 로지스틱 회귀를 이용하여 학습 및 예측 수행
lr_clf = LogisticRegression(solver='lbfgs')
lr_clf.fit(X_train, y_train)
lr_preds = lr_clf.predict(X_test)

lr_preds_proba = lr_clf.predict_proba(X_test)[:, 1]

# accuracy와 roc_auc 측정
accuarcy = accuracy_score(y_test, lr_preds)
roc_auc = roc_auc_score(y_test, lr_preds_proba)
print(f'accuracy: {accuarcy:.3f}, roc_auc: {roc_auc:.3f}')


# 로지스틱 여러가지 튜닝을 통해 성능비교
solvers = ['lbfgs', 'liblinear', 'newton-cg', 'sag', 'saga']
for solver in solvers:
    lr_clf = LogisticRegression(solver=solver, max_iter=600)

    lr_clf.fit(X_train, y_train)
    lr_preds = lr_clf.predict(X_test)
    lr_preds_proba = lr_clf.predict_proba(X_test)[:, 1]

    # accuracy와 roc_auc 측정
    accuracy = accuracy_score(y_test, lr_preds)
    roc_auc = roc_auc_score(y_test, lr_preds_proba)
    print(f'{solver} accuracy: {accuracy:.3f}, roc_auc: {roc_auc:.3f}')


# 하이퍼 파라미터 튜닝
from sklearn.model_selection import GridSearchCV

params = [
    # liblinear는 L2, L1 규제 둘 다 가능, lbfgs는 L2 규제만 가능
    # l1_ratio: L2=0, L1=1
    {'solver': ['liblinear'], 'l1_ratio': [0, 1], 'C': [0.01, 0.1, 1, 5, 10]},
    {'solver': ['lbfgs'], 'l1_ratio': [0], 'C': [0.01, 0.1, 1, 5, 10]}
]

lr_clf = LogisticRegression()
grid_clf = GridSearchCV(lr_clf, param_grid=params, scoring='accuracy', cv=3)
grid_clf.fit(data_scaled, cancer.target)
print(f'최적 하이퍼 파라미터:{grid_clf.best_params_}, '
f'최적 평균 정확도:{grid_clf.best_score_:.3f}')


