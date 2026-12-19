# Predictive modelling
Portfolio reconstruction with two datasets bundled in scikit-learn. No external CSV is required. Use Python 3.11+ from this directory.

```sh
python -m pip install -r requirements.txt
python compare.py --seed 42
python -m unittest
```

**Wine classification.** A stratified 75/25 split preserves class balance. Compare five-neighbour voting and Gaussian Naive Bayes against a majority baseline. The k-NN pipeline learns scaling on training rows. Macro F1 weights each class equally.

**Regression.** Compare ordinary least squares with a median predictor on the diabetes benchmark. Lower MAE means smaller errors in target units. R² measures fit relative to predicting a constant mean. This is a statistical exercise only.

Change the seed to see sampling variability. A single holdout is a demonstration, not an estimate of production performance.
