import pandas as pd
import matplotlib.pyplot as plt

# features.txt 파일에는 피처 이름 index와 피처명이 공백으로 분리되어있음.
# 이를 DataFrame으로 로드
feature_name_df = pd.read_csv('./human_activity/features.txt', sep=r'\s+',
                              header=None, names=['column_index', 'column_name'])

print(feature_name_df)

# 피처명 index를 제거하고, 피처명만 리스트 객체로 생성한 뒤 샘플로 10개만 추출
feature_name = feature_name_df.iloc[:, 1].values.tolist()
print('전체 피처명에서 18개만 추출:', feature_name[:10])

# 중복 피처명이 존재하는 지 확인
feature_dup_df = feature_name_df.groupby('column_name').count()

print(feature_dup_df[feature_dup_df['column_index'] > 1].count())
print(feature_dup_df[feature_dup_df['column_index'] > 1].head())

# 이거 함수 한번 까보자
def get_new_feature_name_df(old_feature_name_df):
    # groupby('column_name').cumcount(): 그룹별로 순차 카운트
    feature_dup_df = pd.DataFrame(data=old_feature_name_df.groupby('column_name').cumcount(),
                                columns=['dup_cnt'])
    feature_dup_df = feature_dup_df.reset_index()
    new_feature_name_df = pd.merge(old_feature_name_df.reset_index(), feature_dup_df, how='outer')
    # 단순 숫자 인덱스# x[0] -> x['column_name'], x[1] -> x['dup_cnt'] 로 수정
    new_feature_name_df['column_name'] = new_feature_name_df[['column_name', 'dup_cnt']].apply(
                                lambda x : x['column_name'] + '_' + str(x['dup_cnt'])
                                if x['dup_cnt'] > 0 else x['column_name'], axis=1)

    new_feature_name_df = new_feature_name_df.drop(['index'], axis=1)
    return new_feature_name_df


# def get_human_dataset()
def get_human_dataset():
    feature_name_df = pd.read_csv('./human_activity/features.txt', sep=r'\s+',
                                  header=None, names=['column_index', 'column_name'])

    # 중복된 피처명을 수정
    new_feature_name_df = get_new_feature_name_df(feature_name_df)

    # DataFrame에 피처명을 컬럼으로 부여하기위해 리스트 객체로 다시 변환
    feature_name = new_feature_name_df.iloc[:, 1].values.tolist()

    # 학습 피처 데이터 셋과 테스트 피처 데이터를 DataFrame으로 로딩, 컬럼은 feature_name 적용
    X_train = pd.read_csv('./human_activity/train/X_train.txt', sep=r'\s+', names=feature_name)
    X_test = pd.read_csv('./human_activity/test/X_test.txt', sep=r'\s+', names=feature_name)

    # 학습 레이블(정답)과 테스트 레이블(정답) 데이터를 DataFrame으로 로딩하고 컬럼명은 action으로 부여
    y_train = pd.read_csv('./human_activity/train/y_train.txt', sep=r'\s+', header=None, names=['action'])
    y_test = pd.read_csv('./human_activity/test/y_test.txt', sep=r'\s+', header=None, names=['action'])

    # 로드 된 학습/테스트용 DataFrame을 모두 반환
    return X_train, X_test, y_train, y_test


X_train, X_test, y_train, y_test = get_human_dataset()


print('학습 피처 데이터셋 info()')
print(X_train.info())

print(y_train['action'].value_counts())


from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import GridSearchCV

# 예제 반복시마다 동일한 예측 결과 도출을 위해 random_state 설정
dt_clf = DecisionTreeClassifier(random_state=156)
dt_clf.fit(X_train, y_train)
pred = dt_clf.predict(X_test)

accuracy = accuracy_score(y_test, pred)
print(f'결정 트리 예측 정확도: {accuracy:.4f}' )

# DecisionTreeClassifier의 하이퍼파라미터 추출
print(f'DecisionTreeClassifier 기본 하이퍼파라미터:\n {dt_clf.get_params()}')


params = {
    'max_depth': [6, 8, 10, 12, 16, 20, 24],
    'min_samples_split': [16]
}

grid_cv = GridSearchCV(dt_clf, param_grid=params, scoring='accuracy', cv=5, verbose=1)
grid_cv.fit(X_train, y_train)

print(f'GridSearchCV 최고 평균 정확도 수치: {grid_cv.best_score_:.4f}')
print(f'GridSearchCV 최적 하이퍼파라미터: {grid_cv.best_params_}')


max_depths = [6, 8, 10, 12, 16, 20, 24]

# max_depth 값을 변화시키면서 그때마다 학습과 테스트 셋에서의 예측 성능 측정
for depth in max_depths:
    dt_clf = DecisionTreeClassifier(max_depth=depth, min_samples_leaf=16, random_state=156)
    dt_clf.fit(X_train, y_train)
    pred1 = dt_clf.predict(X_test)
    accuracy = accuracy_score(y_test, pred1)
    print('max_depth = {0} 정확도: {1: 4f}'.format(depth, accuracy))


best_df_clf = grid_cv.best_estimator_
pred2 = best_df_clf.predict(X_test)
accuracy = accuracy_score(y_test, pred2)
print(f'결정 트리 예측 정확도: {accuracy:.4f}')


# HAR Dataset: 피처의 중요도 시각화
import seaborn as sns

ftr_importances_values = best_df_clf.feature_importances_

# Top 중요도로 정렬을 쉽게하고, 시본의 막대그래프로 쉽게 표현하기위해 Series 변환
ftr_importances = pd.Series(ftr_importances_values, index=X_train.columns)

# Top 중요도로 정렬을 쉽게하고, 사본(Seaborn)의 막대그래프로 쉽게 표현하기 위해 Series 변환
ftr_top20 = ftr_importances.sort_values(ascending=False)[:20]

plt.figure(figsize=(8, 6))
plt.title('Feature importances Top 20')
sns.barplot(x=ftr_top20, y=ftr_top20.index)
plt.tight_layout()
plt.show()