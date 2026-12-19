"""Compare generalisation on two small, bundled scikit-learn datasets."""
import argparse
import json
from sklearn.datasets import load_diabetes, load_wine
from sklearn.dummy import DummyClassifier, DummyRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import accuracy_score, f1_score, mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


def evaluate(seed=42):
    # Preserve each wine class in the holdout. Fit scaling on training rows only.
    x, y = load_wine(return_X_y=True)
    train, test, labels, actual = train_test_split(
        x, y, test_size=0.25, random_state=seed, stratify=y)
    classes = {}
    for name, estimator in [
        ('majority', DummyClassifier(strategy='most_frequent')),
        ('knn_5', make_pipeline(StandardScaler(), KNeighborsClassifier(5))),
        ('gaussian_nb', GaussianNB()),
    ]:
        predicted = estimator.fit(train, labels).predict(test)
        classes[name] = {
            'accuracy': round(accuracy_score(actual, predicted), 4),
            'macro_f1': round(f1_score(actual, predicted, average='macro'), 4)}
    # Separate continuous target. A classification score cannot evaluate regression.
    x, y = load_diabetes(return_X_y=True, scaled=False)
    train, test, labels, actual = train_test_split(
        x, y, test_size=0.25, random_state=seed)
    regression = {}
    for name, estimator in [
        ('median', DummyRegressor(strategy='median')),
        ('linear', LinearRegression()),
    ]:
        predicted = estimator.fit(train, labels).predict(test)
        regression[name] = {
            'mae': round(mean_absolute_error(actual, predicted), 4),
            'r2': round(r2_score(actual, predicted), 4)}
    return {'seed': seed, 'wine': classes, 'diabetes': regression}


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--seed', type=int, default=42)
    print(json.dumps(evaluate(parser.parse_args().seed), indent=2))
