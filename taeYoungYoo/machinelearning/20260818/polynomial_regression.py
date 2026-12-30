from sklearn.preprocessing import PolynomialFeatures
import numpy as np

# 다항식으로 변환한 단항식 생성, [[0, 1], [2, 3]]
X = np.arange(4).reshape(2, 2)
print('일차 다항식 계수 feature: \n', X)

# degree=2인 2차다항식으로 변환하기 위해 polynomial Features를 이용
poly = PolynomialFeatures(degree=2)
poly.fit(X)
poly_ftr = poly.transform(X)

print(f'변환된 2차 다항식 계수 features:\n', poly_ftr)


def polynomial_func(X):
    y = 1 + 2 * X[:, 0] + 3 * X[:, 0] ** 2 + 4 * X[:, 1] ** 3
    print(f'X[:, 0]: {X[:, 0]}')
    print(f'X[:, 1]: {X[:, 1]}')
    return y



X = np.arange(4).reshape(2, 2)
print('일차 다항식 계수: ', X)

y = polynomial_func(X)
print('삼차 다항식 결정값: ', y)


poly_ftr =	PolynomialFeatures(degree=3).fit_transform(X)
print('3차 다항식 계수 poly_ftr:	\n',poly_ftr)
from sklearn.linear_model import LinearRegression
#	LinearRegression에 3차 다항식 계수(poly_ftr)와 3차 다항식 결정값(y)으로 학습 후 회귀 계수 확인
model =	LinearRegression()
model.fit(poly_ftr, y)
print('Polynomial 회귀 계수\n'	,	np.round(model.coef_,	2))
print('Polynomial 회귀 Shape :',	model.coef_.shape)


from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import Pipeline
import numpy as np

def polynomial_func(X):
    y = 1 + 2 * X[:, 0] + 3 * X[:, 0] ** 2 + 4 * X[:, 1] ** 3
    return y

X = np.arange(4).reshape(2, 2)
y = polynomial_func(X)

model = Pipeline([
    ('poly', PolynomialFeatures(degree=3)),
    ('linear', LinearRegression())
])

# Pipeline 객체로  Polynomial Feature변환과  Linear Regression을 연결
model = model.fit(X, y)
print('Polynomial 회귀계수\n', np.round(model.named_steps['linear'].coef_, 2))