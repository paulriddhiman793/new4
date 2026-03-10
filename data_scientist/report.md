DATASET_PATH: D:\\Downloads\\analyse5_20260311_025354\\shared\\datasets\\Housing.csv
DATASET_SHAPE: (545, 13)
COLUMNS: ['price', 'area', 'bedrooms', 'bathrooms', 'stories', 'mainroad', 'guestroom', 'basement', 'hotwaterheating', 'airconditioning', 'parking', 'prefarea', 'furnishingstatus']
INFERRED_TARGET_COL: price
TARGET_CONFIDENCE: HIGH
TARGET_REASON: score=123, margin=90  [exact strong match ('price'), int]
TARGET_COL: price
TASK_TYPE: regression

════════════════════════════════════════════════════════════════════════════════
═══════════════════════════ TARGET COLUMN INFERENCE ════════════════════════════
════════════════════════════════════════════════════════════════════════════════

────────────────────────────────────────────────────────────────────────────────
  ▶  Scoring all 13 column(s) for target likelihood
────────────────────────────────────────────────────────────────────────────────
  Column                           Score  Bar                         Notes
  ───────────────────────────────────────────────────────────────────────────
  price                            999.0  ██████████████████████████████  ← SELECTED
  area                               0.0                                
  bedrooms                           0.0                                
  bathrooms                          0.0                                
  stories                            0.0                                
  mainroad                           0.0                                
  guestroom                          0.0                                
  basement                           0.0                                
  hotwaterheating                    0.0                                
  airconditioning                    0.0                                
  parking                            0.0                                
  prefarea                           0.0                                
  furnishingstatus                   0.0                                

────────────────────────────────────────────────────────────────────────────────
  ▶  Decision
────────────────────────────────────────────────────────────────────────────────
  ❓  Target column  : 'price'
      Confidence   : USER-SUPPLIED
      Reason       : explicitly provided by caller

████████████████████████████████████████████████████████████████████████████████
███████████████████████████ ML TRANSPARENCY PIPELINE ███████████████████████████
████████████████████████████████████████████████████████████████████████████████
  Model   : CatBoostRegressor
  Task    : REGRESSION
  Samples : 545
  Features: 12
  XGBoost : available
  LightGBM: available
  CatBoost: available
  Optuna  : available

════════════════════════════════════════════════════════════════════════════════
═════════════════════════ CATEGORICAL COLUMNS DETECTED ═════════════════════════
════════════════════════════════════════════════════════════════════════════════
  Found 11 categorical column(s):

    • bedrooms                        (integer with 6 unique values)
    • bathrooms                       (integer with 4 unique values)
    • stories                         (integer with 4 unique values)
    • mainroad                        (string dtype  (2 unique values))
    • guestroom                       (string dtype  (2 unique values))
    • basement                        (string dtype  (2 unique values))
    • hotwaterheating                 (string dtype  (2 unique values))
    • airconditioning                 (string dtype  (2 unique values))
    • parking                         (integer with 4 unique values)
    • prefarea                        (string dtype  (2 unique values))
    • furnishingstatus                (string dtype  (3 unique values))

  ✅ CatBoost is installed.
     Model automatically swapped to CatBoostRegressor.
     StandardScaler disabled — CatBoost handles raw features natively.


════════════════════════════════════════════════════════════════════════════════
════════════════════════ STEP 0 — DATASET HEALTH REPORT ════════════════════════
════════════════════════════════════════════════════════════════════════════════

────────────────────────────────────────────────────────────────────────────────
  ▶  Missing Values
────────────────────────────────────────────────────────────────────────────────
  ✅ No missing values detected

────────────────────────────────────────────────────────────────────────────────
  ▶  Target Distribution
────────────────────────────────────────────────────────────────────────────────
  Target mean:    4766729.2477
  Target std:     1868722.8281
  Skewness:       1.2089
  ✅ Target distribution looks reasonable

────────────────────────────────────────────────────────────────────────────────
  ▶  Low-Variance / Constant Features
────────────────────────────────────────────────────────────────────────────────
  ✅ All features have reasonable variance

────────────────────────────────────────────────────────────────────────────────
  ▶  Multicollinearity (Feature–Feature Correlation)
────────────────────────────────────────────────────────────────────────────────
  Checking all feature pairs for high correlation (|r| > 0.85):

  ✅ No highly correlated feature pairs found (|r| ≤ 0.85)

────────────────────────────────────────────────────────────────────────────────
  ▶  Feature Leakage Risk
────────────────────────────────────────────────────────────────────────────────
  Checking if any feature correlates suspiciously strongly with target:

  ✅ No obvious leakage signals (no feature with |r| > 0.95 to target)

────────────────────────────────────────────────────────────────────────────────
  ▶  Dataset Size
────────────────────────────────────────────────────────────────────────────────
  Samples:                545
  Features:               12
  Samples per feature:    45.4
  ✅ Dataset size is adequate

────────────────────────────────────────────────────────────────────────────────
  ▶  Duplicate Rows
────────────────────────────────────────────────────────────────────────────────
  🟡 44 duplicate rows found (8.1% of data)

────────────────────────────────────────────────────────────────────────────────
  ▶  Outlier Detection (Z-score > 3.5)
────────────────────────────────────────────────────────────────────────────────
  🟡 area                     : 6 outlier(s)  max_z=5.10  ██████
  🟡 bedrooms                 : 2 outlier(s)  max_z=4.12  ██
  🟡 bathrooms                : 1 outlier(s)  max_z=5.41  █
 Total outlier samples: 9
  → Tree models are robust. Linear/KNN/SVM are sensitive to outliers.

────────────────────────────────────────────────────────────────────────────────
  ▶  Health Scorecard
────────────────────────────────────────────────────────────────────────────────
 🟡 2 WARNING(s) — worth investigating: 
     • 44 duplicate rows (8.1%)
       Fix: Duplicates can inflate CV scores — deduplicate before training
     • 9 outlier values detected
       Fix: Consider RobustScaler or winsorization for linear/SVM/KNN models

════════════════════════════════════════════════════════════════════════════════
════════════════════════════ STEP 1 — DATA ANALYSIS ════════════════════════════
════════════════════════════════════════════════════════════════════════════════

────────────────────────────────────────────────────────────────────────────────
  ▶  Dataset Shape
────────────────────────────────────────────────────────────────────────────────
    Total samples:                  545
    Features:                       12
    Feature names:                  area, bedrooms, bathrooms, stories, mainroad, guestroom, basement, hotwaterheating, airconditioning, parking...
    Task type:                      REGRESSION

────────────────────────────────────────────────────────────────────────────────
  ▶  Target Variable (y)
────────────────────────────────────────────────────────────────────────────────
    Min:                            1750000.0000
    Max:                            13300000.0000
    Mean:                           4766729.2477
    Std:                            1868722.8281
    Median:                         4340000.0000

────────────────────────────────────────────────────────────────────────────────
  ▶  Feature Statistics (first 8 features)
────────────────────────────────────────────────────────────────────────────────
  Feature           Mean              Std               Min               Max               NaNs              
  ────────────────────────────────────────────────────────────────────────────────────────────────────────────
  area              5.15e+03          2.17e+03          1.65e+03          1.62e+04          0                 
  bedrooms          2.97              0.737             1                 6                 0                 
  bathrooms         1.29              0.502             1                 4                 0                 
  stories           1.81              0.867             1                 4                 0                 
  mainroad          categorical       2 unique          -                 -                 -                 
  guestroom         categorical       2 unique          -                 -                 -                 
  basement          categorical       2 unique          -                 -                 -                 
  hotwaterheating   categorical       2 unique          -                 -                 -                 

────────────────────────────────────────────────────────────────────────────────
  ▶  Correlation with Target (top 8)
────────────────────────────────────────────────────────────────────────────────
  area                 +▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓ +0.5360
  bathrooms            +▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓ +0.5175
  stories              +▓▓▓▓▓▓▓▓▓▓▓▓ +0.4207
  parking              +▓▓▓▓▓▓▓▓▓▓▓ +0.3844
  bedrooms             +▓▓▓▓▓▓▓▓▓▓ +0.3665

════════════════════════════════════════════════════════════════════════════════
════════════════════════════ STEP 2 — PREPROCESSING ════════════════════════════
════════════════════════════════════════════════════════════════════════════════

────────────────────────────────────────────────────────────────────────────────
  ▶  Train/Test Split
────────────────────────────────────────────────────────────────────────────────
    Train samples:                  436
    Test  samples:                  109
    Train ratio:                    80%
    Test  ratio:                    20%
    Scaling:                        Skipped

════════════════════════════════════════════════════════════════════════════════
══════════════════════════════ STEP 3 — TRAINING ═══════════════════════════════
════════════════════════════════════════════════════════════════════════════════

────────────────────────────────────────────────────────────────────────────────
  ▶  Training CatBoostModel with native categorical handling
────────────────────────────────────────────────────────────────────────────────
    Training time:                  21.6786s
    Trees built:                    497
    Best iteration:                 496

════════════════════════════════════════════════════════════════════════════════
══════════════════ STEP 3.5 — TRAINING DECISION EXPLANATIONS ═══════════════════
════════════════════════════════════════════════════════════════════════════════

────────────────────────────────────────────────────────────────────────────────
  ▶  What This Section Shows
────────────────────────────────────────────────────────────────────────────────
    Explains WHY the model made each split or assigned each weight. For tree
  models: which feature gave the highest impurity reduction and why. For linear
  models: how regularization shaped the final coefficients.

────────────────────────────────────────────────────────────────────────────────
  ▶  Decision Explanations
────────────────────────────────────────────────────────────────────────────────
  No dedicated explainer for CatBoostRegressor.
  See Step 8 (Permutation Importance) for feature impact.

════════════════════════════════════════════════════════════════════════════════
══════════════════════ STEP 4 — MODEL INTERNALS DEEP DIVE ══════════════════════
════════════════════════════════════════════════════════════════════════════════

────────────────────────────────────────────────────────────────────────────────
  ▶  CatBoost Internals
────────────────────────────────────────────────────────────────────────────────
    iterations:                     500
    learning_rate:                  0.05
    depth:                          6
    l2_leaf_reg:                    3
    loss_function:                  RMSE
    eval_metric:                    RMSE

  ····  Why CatBoost was selected  ····
    CatBoost was automatically selected because categorical columns were
  detected in the dataset. CatBoost handles categorical features natively using
  ordered target statistics — no one-hot encoding or label encoding required.
  This avoids target leakage and often outperforms manual encoding.

  ····  Categorical Feature Handling — Ordered Target Statistics  ····
    For each categorical value CatBoost computes a running target mean using
  only rows that appeared BEFORE the current row in a random permutation
  (ordered boosting). This prevents the model from seeing the target when
  encoding the category, eliminating target leakage that affects naive mean-
  encoding approaches.

  ····  Feature Importances (PredictionValuesChange)  ····

  Feature                    Importance  Bar
  ───────────────────────────────────────────────────────
  area                          26.4928  ████████████████████████████████████████
  bathrooms                     17.6968  ██████████████████████████
  parking                        9.3539  ██████████████
  airconditioning                8.6628  █████████████
  furnishingstatus               8.6595  █████████████
  stories                        7.7280  ███████████
  bedrooms                       6.9572  ██████████
  basement                       5.3248  ████████
  prefarea                       3.9053  █████
  guestroom                      2.3457  ███
  hotwaterheating                1.5347  ██
  mainroad                       1.3386  ██

  ····  SHAP-style Interaction Importances (top pairs)  ····

  Feature A               Feature B                    Score
  ──────────────────────────────────────────────────────────
  area                    bathrooms                     7.69  ██████████████████████████████
  bathrooms               parking                       5.13  ████████████████████
  bedrooms                furnishingstatus              4.91  ███████████████████
  area                    parking                       4.77  ██████████████████
  bedrooms                parking                       4.77  ██████████████████
  area                    furnishingstatus              4.72  ██████████████████
  bathrooms               furnishingstatus              4.65  ██████████████████
  bathrooms               stories                       4.37  █████████████████

  ····  Boosting rounds summary  ····
    Total trees built:              497
    Best iteration:                 496

════════════════════════════════════════════════════════════════════════════════
══════════════ STEP 5 — PREDICTION WALKTHROUGH (Sample-by-Sample) ══════════════
════════════════════════════════════════════════════════════════════════════════

────────────────────────────────────────────────────────────────────────────────
  ▶  Showing first 2 test predictions in detail
────────────────────────────────────────────────────────────────────────────────

  ────────────────────────────────────────────────────────────
  Sample #1
  ────────────────────────────────────────────────────────────
  Input features:
    area                  : 5900.0000
    bedrooms              : 4.0000
    bathrooms             : 2.0000
    stories               : 2.0000
    mainroad              : no
    guestroom             : no
    basement              : yes
    hotwaterheating       : no
    ... (4 more features)

  Actual    target : 4060000
  Predicted target : 5369411.877904226
  Absolute error   : 1309411.8779

  ────────────────────────────────────────────────────────────
  Sample #2
  ────────────────────────────────────────────────────────────
  Input features:
    area                  : 6500.0000
    bedrooms              : 3.0000
    bathrooms             : 2.0000
    stories               : 3.0000
    mainroad              : yes
    guestroom             : no
    basement              : no
    hotwaterheating       : no
    ... (4 more features)

  Actual    target : 6650000
  Predicted target : 7487476.0686308965
  Absolute error   : 837476.0686

════════════════════════════════════════════════════════════════════════════════
═════════════════════════ STEP 6 — EVALUATION METRICS ══════════════════════════
════════════════════════════════════════════════════════════════════════════════

────────────────────────────────────────────────────────────────────────────────
  ▶  Regression Metrics
────────────────────────────────────────────────────────────────────────────────
    Train MSE:                      476780639774.538574
    Test  MSE:                      1831254842632.076172
    Train RMSE:                     690493.041076
    Test  RMSE:                     1353238.649549
    Train MAE:                      504708.417823
    Test  MAE:                      975090.727436
    Train R²:                       0.845371
    Test  R²:                       0.637703
    
  ⚠  R² gap:                   0.2077  — possible overfitting

────────────────────────────────────────────────────────────────────────────────
  ▶  Residuals (first 10 test samples)
────────────────────────────────────────────────────────────────────────────────
  Sample           Actual    Predicted     Residual    % Error
  ────────────────────────────────────────────────────────────
  0          4060000.0000 5369411.8779 -1309411.8779     32.25%
  1          6650000.0000 7487476.0686 -837476.0686     12.59%
  2          3710000.0000 3503253.1922  206746.8078      5.57%
  3          6440000.0000 4472141.1389 1967858.8611     30.56%
  4          2800000.0000 3773785.1020 -973785.1020     34.78%
  5          4900000.0000 3635501.6422 1264498.3578     25.81%
  6          5250000.0000 5799285.4808 -549285.4808     10.46%
  7          4543000.0000 5606741.6223 -1063741.6223     23.41%
  8          2450000.0000 2803146.6258 -353146.6258     14.41%
  9          3353000.0000 2945037.9658  407962.0342     12.17%

════════════════════════════════════════════════════════════════════════════════
═══════════════════ STEP 6.5 — OVERFITTING DIAGNOSIS ENGINE ════════════════════
════════════════════════════════════════════════════════════════════════════════

────────────────────────────────────────────────────────────────────────────────
  ▶  Train vs Test Gap Analysis
────────────────────────────────────────────────────────────────────────────────
  Train R²: 0.8454  █████████████████████████████████
  Test  R²: 0.6377  █████████████████████████
  Gap (train−test):  +0.2077

  Diagnosis: 🔴 OVERFITTING DETECTED

────────────────────────────────────────────────────────────────────────────────
  ▶  Causal Analysis — Why This Might Be Happening
────────────────────────────────────────────────────────────────────────────────
  Model:          CatBoost  (iters=500, depth=6, lr=0.05)

  Possible causes: 
    • Consider adding l2_leaf_reg (default=3) or bagging_fraction
 Recommended fixes: 
    → Set l2_leaf_reg=5-10, rsm=0.8 (random subspace method)

────────────────────────────────────────────────────────────────────────────────
  ▶  Mini Learning Curve — How Score Grows With More Data
────────────────────────────────────────────────────────────────────────────────
    Trains the model on increasing fractions of training data. Converging
  train/test lines = healthy. Persistent large gap = overfitting. Both lines low
  = underfitting.

    Frac      N     Train      Test       Gap  Fit bar (train=█  test=░)
  ─────────────────────────────────────────────────────────────────
     20%     87    0.9088    0.5585   +0.3503  ██████████████████░░░░░░░░░░░
     40%    174    0.8607    0.5393   +0.3214  █████████████████░░░░░░░░░░
     60%    261    0.8541    0.6340   +0.2202  █████████████████░░░░░░░░░░░░
     80%    348    0.8669    0.6157   +0.2511  █████████████████░░░░░░░░░░░░
    100%    436    0.8381    0.6017   +0.2364  ████████████████░░░░░░░░░░░░

────────────────────────────────────────────────────────────────────────────────
  ▶  Complexity vs Performance Summary
────────────────────────────────────────────────────────────────────────────────
  Model complexity proxies:
 Rule of thumb: a well-fitted model has train≈test, both at a level that reflects the true signal in the data.

════════════════════════════════════════════════════════════════════════════════
══════════════════════════ STEP 7 — SMART VALIDATION ═══════════════════════════
════════════════════════════════════════════════════════════════════════════════

────────────────────────────────────────────────────────────────────────────────
  ▶  Strategy Selection
────────────────────────────────────────────────────────────────────────────────
    Model:                          CatBoostRegressor
    Dataset size:                   545 samples
    Task:                           REGRESSION
    Method chosen:                  ✦ Manual 3-Fold CV (CatBoost — sklearn clone not supported)
    Reason:                         CatBoost stores cat_features internally; sklearn.clone() cannot reproduce it

────────────────────────────────────────────────────────────────────────────────
  ▶  Method: Manual 3-Fold CV (CatBoost — sklearn clone not supported)
────────────────────────────────────────────────────────────────────────────────
  Running 3 folds manually with CatBoost Pool objects.

  Fold 1/3: ███████████████████            r2=0.6448
  Fold 2/3: ███████████████████            r2=0.6356
  Fold 3/3: ███████████████████            r2=0.6608
    Time:                           74.568s  (24.856s per fold)
  Split 1: █████████████████████████                0.6448
  Split 2: █████████████████████████                0.6356
  Split 3: ██████████████████████████               0.6608
  ────────────────────────────────────────────────────────────────────────────
    Mean Score:                     0.6470
    Std  Score:                     0.0104
    Min  Score:                     0.6356
    Max  Score:                     0.6608
    95% CI:                         [0.6263,  0.6678]

  ····  Stability Verdict  ····
  ✅ STABLE    — std < 0.02, model is consistent across folds
    Std across folds:               0.0104

════════════════════════════════════════════════════════════════════════════════
═══════════════════════ STEP 8 — PERMUTATION IMPORTANCE ════════════════════════
════════════════════════════════════════════════════════════════════════════════

────────────────────────────────────────────────────────────────────────────────
  ▶  What happens when we shuffle each feature?
────────────────────────────────────────────────────────────────────────────────
  (Measures actual drop in performance — model-agnostic)

  Feature                  Importance      ±Std
  ──────────────────────────────────────────────────
   area                        0.1686  ±0.0378  ██████████
   bathrooms                   0.1266  ±0.0442  ███████
   parking                     0.0710  ±0.0125  ████
   stories                     0.0667  ±0.0111  ████
   airconditioning             0.0622  ±0.0140  ███
   furnishingstatus            0.0336  ±0.0135  ██
   prefarea                    0.0256  ±0.0069  █
   bedrooms                    0.0217  ±0.0124  █
   mainroad                    0.0149  ±0.0038  
   hotwaterheating             0.0084  ±0.0031  
   basement                    0.0078  ±0.0122  
   guestroom                   0.0060  ±0.0052  

════════════════════════════════════════════════════════════════════════════════
══════════════ STEP 9 -- LEARNING TRACE  (How the Model Learned) ═══════════════
════════════════════════════════════════════════════════════════════════════════

────────────────────────────────────────────────────────────────────────────────
  ▶  What This Section Shows
────────────────────────────────────────────────────────────────────────────────
    Traces the actual learning process: which splits were made and why, how each
  feature pushed the prediction up or down, where the decision boundaries are in
  feature space, and how errors shrank round by round.

────────────────────────────────────────────────────────────────────────────────
  ▶  A) CatBoost Training Log — Loss Per Round
────────────────────────────────────────────────────────────────────────────────
    CatBoost minimises log-loss (classification) or RMSE (regression) round by
  round. Each tree fits the gradient of the loss on a random permutation of the
  data — this 'ordered boosting' prevents overfitting and is unique to CatBoost.

    Round         Train           Val        Gap  Progress bar
  ─────────────────────────────────────────────────────────────────
        1  1717919.710791  2232137.088515  -514217.3777  
       34  1095099.582658  1660240.317612  -565140.7350  ███████
       67  919987.821701  1488871.726251  -568883.9046  █████████
      100  837551.434077  1430335.676751  -592784.2427  ██████████
      133  772264.168170  1404025.449033  -631761.2809  ███████████
      166  725699.134683  1385440.487440  -659741.3528  ███████████
      199  690426.056294  1375485.206349  -685059.1501  ███████████
      232  659138.046511  1368857.534154  -709719.4876  ████████████
      265  624877.554523  1368957.311379  -744079.7569  ████████████
      298  595535.151292  1363453.989824  -767918.8385  █████████████
      331  566838.790888  1358505.479120  -791666.6882  █████████████
      364  542165.213886  1355441.033401  -813275.8195  █████████████
      397  522531.130935  1355731.316105  -833200.1852  █████████████
      430  499891.159134  1356116.736573  -856225.5774  ██████████████
      463  480574.356789  1354730.990409  -874156.6336  ██████████████
      496  464446.282750  1353347.768416  -888901.4857  ██████████████

  Initial RMSE: 1717919.710791
  Final   RMSE: 462943.201898
  Reduction: 73.05%

────────────────────────────────────────────────────────────────────────────────
  ▶  B) Categorical Column Encoding — Learned Target Statistics
────────────────────────────────────────────────────────────────────────────────
    For each categorical feature, CatBoost builds an internal mapping: category
  → numeric statistic. Below shows how each category maps to the average target
  (a proxy for the internal encoding).


  Feature: 'bedrooms'  (6 categories)
  Category                     Count   Target mean  Distribution bar
  ────────────────────────────────────────────────────────────
  5                                8  5927250.0000  +████████████████████████
  4                               75  5652080.0000  +███████████████████████
  3                              238  4860306.4706  +████████████████████
  6                                2  4791500.0000  +████████████████████
  2                              111  3684333.3333  +███████████████
  1                                2  2712500.0000  +███████████

  Feature: 'bathrooms'  (4 categories)
  Category                     Count   Target mean  Distribution bar
  ────────────────────────────────────────────────────────────
  4                                1  12250000.0000  +████████████████████████
  3                                4  7542500.0000  +███████████████
  2                              105  6126394.6667  +████████████
  1                              326  4191271.4724  +████████

  Feature: 'stories'  (4 categories)
  Category                     Count   Target mean  Distribution bar
  ────────────────────────────────────────────────────────────
  4                               31  7200046.4516  +████████████████████████
  3                               30  5273566.6667  +██████████████████
  2                              188  4705750.0000  +████████████████
  1                              187  4202975.9358  +██████████████

  Feature: 'mainroad'  (2 categories)
  Category                     Count   Target mean  Distribution bar
  ────────────────────────────────────────────────────────────
  yes                            374  4923694.6257  +████████████████████████
  no                              62  3396518.5484  +█████████████████

────────────────────────────────────────────────────────────────────────────────
  ▶  C) Sample Predictions — Categorical Feature Contribution
────────────────────────────────────────────────────────────────────────────────
    For each sample, shows which categorical values were present and how
  confident the model was. CatBoost uses the learned target statistics for each
  category internally during the tree walk.


  ─────────────────────────────────────────────────────────────────
  Sample #1  |  True=4060000  |  Pred=5369411.877904226

  Categorical feature values for this sample:
    bedrooms                 : '4'  (train target mean for this category: 5652080.0000)
    bathrooms                : '2'  (train target mean for this category: 6126394.6667)
    stories                  : '2'  (train target mean for this category: 4705750.0000)
    mainroad                 : 'no'  (train target mean for this category: 3396518.5484)
    guestroom                : 'no'  (train target mean for this category: 4489843.4078)
    basement                 : 'yes'  (train target mean for this category: 5192698.7179)

  Numeric feature values:
    area                     : 5900.0000


  ─────────────────────────────────────────────────────────────────
  Sample #2  |  True=6650000  |  Pred=7487476.0686308965

  Categorical feature values for this sample:
    bedrooms                 : '3'  (train target mean for this category: 4860306.4706)
    bathrooms                : '2'  (train target mean for this category: 6126394.6667)
    stories                  : '3'  (train target mean for this category: 5273566.6667)
    mainroad                 : 'yes'  (train target mean for this category: 4923694.6257)
    guestroom                : 'no'  (train target mean for this category: 4489843.4078)
    basement                 : 'no'  (train target mean for this category: 4435660.5000)

  Numeric feature values:
    area                     : 6500.0000


  ─────────────────────────────────────────────────────────────────
  Sample #3  |  True=3710000  |  Pred=3503253.192193557

  Categorical feature values for this sample:
    bedrooms                 : '2'  (train target mean for this category: 3684333.3333)
    bathrooms                : '1'  (train target mean for this category: 4191271.4724)
    stories                  : '1'  (train target mean for this category: 4202975.9358)
    mainroad                 : 'yes'  (train target mean for this category: 4923694.6257)
    guestroom                : 'no'  (train target mean for this category: 4489843.4078)
    basement                 : 'no'  (train target mean for this category: 4435660.5000)

  Numeric feature values:
    area                     : 4040.0000


────────────────────────────────────────────────────────────────────────────────
  ▶  D) Categorical vs Numeric Feature Importance
────────────────────────────────────────────────────────────────────────────────

  Categorical features total importance:     73.51  (73.5%)  █████████████████████████████
  Numeric features total importance:         26.49  (26.5%)  ██████████

  ℹ  Categorical features drive >50% of predictive power.
     CatBoost's native encoding is giving them full weight.


████████████████████████████████████████████████████████████████████████████████
██████████████████████████████ PIPELINE COMPLETE ███████████████████████████████
████████████████████████████████████████████████████████████████████████████████
  Model          : CatBoostRegressor
  Training time  : 21.6786s
  Train samples  : 436
  Test  samples  : 109
  Scaler used    : None
  Categorical cols: 11  (bedrooms, bathrooms, stories, mainroad, guestroom)

  The model object is returned for further use.

NULL_RATE_TOP5:
  price: 0.0%
  area: 0.0%
  bedrooms: 0.0%
  bathrooms: 0.0%
  stories: 0.0%