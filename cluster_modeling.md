# Shares vs Cluster control modeling

## Analyzing CoC Cost of corruption

### Perfect randomness & full validator set

Modelling CoC under different levels of share control assuming perfect randomness in share distribution as well as all shares are distributed in one round.

## Overview

The model samples validator shares at random and checks how much validators will the attacker controls.

Neither of these assumptions are realistic but give us a good benchmark to aim for. All the subsequent analysis where we model the actual share distribution and the attack vectors can be compared to this benchmark.

For implementation see `cluster_modeling.py` and the output for various scenarios.

**DVT breaking point**
The ratio of the controlled shares at which controlling shares gives you control over the same num. of validators compared to controlling validators directly without DKG. In our example it is ~ 66%. After this ratio it would have been in fact better if system did not use DKG.

## Results overview

- What portion of network validators attacker controls at various amounts of network shares?
- what is the breaking point until which DVT is beneficial?
    - **40% share control - Target**
        - ~2% network control, negligible
    - 45% share control - Still good
        - ~5.6% network control
    - 50% share control - Still good
        - ~10% network control
    - 60% share control
        - ~30% network control
    - 70% share control
        - ~66% network control, break even
            - **from this point DVT is detrimental**
    - 80% share control
        - 90% network control
    - 88% share control - **full network control**
        - 99% network control

- what is the breaking point until which DVT is beneficial? (assuming random distribution of shares 11/16 treshold) → 66%
- share vs network control
    - **40% share control - Target**
        - ~2% network control, negligible
    - 45% share control - Still good
        - ~5.6% network control
    - 50% share control - Still good
        - ~10% network control
    - 60% share control
        - ~30% network control
    - 70% share control
        - ~66% network control, break even
            - **from this point DVT is detrimental**
    - 80% share control
        - 90% network control
    - 88% share control - **full network control**
        - 99% network control
        
## Output

```bash
PS C:\\not-sync\\git2\\cluster-modelling> python .\\cluster_modeling.py
------------------------------------------------
TVL in ETH:  150000
------------------------------------------------
cluster_size 16
threshold_size: 11
Number of validators: 4687.0
Attacker controls ratio: 0.4
------------------------------------------------
val_shares_all 74992
val_shares_sample: 29996
------------------------------------------------
Number of attacker controlled single validators: 1874.75
Number of attacker controlled single validators %: 0.3999893321954342
------------------------------------------------
Number of attacker controlled validator clusters: 87
Number of attacker controlled validator clusters %: 0.018561979944527417
------------------------------------------------
Delta between single validators - validator clusters %: 0.3814273522509068
PS C:\\not-sync\\git2\\cluster-modelling> python .\\cluster_modeling.py
------------------------------------------------
TVL in ETH:  150000
------------------------------------------------
cluster_size 16
threshold_size: 11
Number of validators: 4687.0
Attacker controls ratio: 0.5
------------------------------------------------
val_shares_all 74992
val_shares_sample: 37496
------------------------------------------------
Number of attacker controlled single validators: 2343.5
Number of attacker controlled single validators %: 0.5
------------------------------------------------
Number of attacker controlled validator clusters: 483
Number of attacker controlled validator clusters %: 0.10305099210582462
------------------------------------------------
Delta between single validators - validator clusters %: 0.39694900789417537
PS C:\\not-sync\\git2\\cluster-modelling> python .\\cluster_modeling.py
------------------------------------------------
TVL in ETH:  150000
------------------------------------------------
cluster_size 16
threshold_size: 11
Number of validators: 4687.0
Attacker controls ratio: 0.5
------------------------------------------------
val_shares_all 74992
val_shares_sample: 37496
------------------------------------------------
Number of attacker controlled single validators: 2343.5
Number of attacker controlled single validators %: 0.5
------------------------------------------------
Number of attacker controlled validator clusters: 466
Number of attacker controlled validator clusters %: 0.0994239385534457
------------------------------------------------
Delta between single validators - validator clusters %: 0.40057606144655433
PS C:\\not-sync\\git2\\cluster-modelling> python .\\cluster_modeling.py
------------------------------------------------
TVL in ETH:  150000
------------------------------------------------
cluster_size 16
threshold_size: 11
Number of validators: 4687.0
Attacker controls ratio: 0.6
------------------------------------------------
val_shares_all 74992
val_shares_sample: 44995
------------------------------------------------
Number of attacker controlled single validators: 2812.1874999999995
Number of attacker controlled single validators %: 0.5999973330488585
------------------------------------------------
Number of attacker controlled validator clusters: 1524
Number of attacker controlled validator clusters %: 0.3251546831662044
------------------------------------------------
Delta between single validators - validator clusters %: 0.2748426498826541
PS C:\\not-sync\\git2\\cluster-modelling> python .\\cluster_modeling.py
------------------------------------------------
TVL in ETH:  150000
------------------------------------------------
cluster_size 16
threshold_size: 11
Number of validators: 4687.0
Attacker controls ratio: 0.7
------------------------------------------------
val_shares_all 74992
val_shares_sample: 52494
------------------------------------------------
Number of attacker controlled single validators: 3280.875
Number of attacker controlled single validators %: 0.6999946660977171
------------------------------------------------
Number of attacker controlled validator clusters: 3098
Number of attacker controlled validator clusters %: 0.6609771708982292
------------------------------------------------
Delta between single validators - validator clusters %: 0.03901749519948794
PS C:\\not-sync\\git2\\cluster-modelling> python .\\cluster_modeling.py
------------------------------------------------
TVL in ETH:  150000
------------------------------------------------
cluster_size 16
threshold_size: 11
Number of validators: 4687.0
Attacker controls ratio: 0.7
------------------------------------------------
val_shares_all 74992
val_shares_sample: 52494
------------------------------------------------
Number of attacker controlled single validators: 3280.875
Number of attacker controlled single validators %: 0.6999946660977171
------------------------------------------------
Number of attacker controlled validator clusters: 3104
Number of attacker controlled validator clusters %: 0.6622573074461275
------------------------------------------------
Delta between single validators - validator clusters %: 0.03773735865158956
PS C:\\not-sync\\git2\\cluster-modelling> python .\\cluster_modeling.py
------------------------------------------------
TVL in ETH:  150000
------------------------------------------------
cluster_size 16
threshold_size: 11
Number of validators: 4687.0
Attacker controls ratio: 0.75
------------------------------------------------
val_shares_all 74992
val_shares_sample: 56244
------------------------------------------------
Number of attacker controlled single validators: 3515.25
Number of attacker controlled single validators %: 0.75
------------------------------------------------
Number of attacker controlled validator clusters: 3776
Number of attacker controlled validator clusters %: 0.8056326008107532
------------------------------------------------
Delta between single validators - validator clusters %: -0.05563260081075316
PS C:\\not-sync\\git2\\cluster-modelling> python .\\cluster_modeling.py
------------------------------------------------
TVL in ETH:  150000
------------------------------------------------
cluster_size 16
threshold_size: 11
Number of validators: 4687.0
Attacker controls ratio: 0.8
------------------------------------------------
val_shares_all 74992
val_shares_sample: 59993
------------------------------------------------
Number of attacker controlled single validators: 3749.5625
Number of attacker controlled single validators %: 0.7999919991465756
------------------------------------------------
Number of attacker controlled validator clusters: 4287
Number of attacker controlled validator clusters %: 0.9146575634734372
------------------------------------------------
Delta between single validators - validator clusters %: -0.11466556432686159
PS C:\\not-sync\\git2\\cluster-modelling> python .\\cluster_modeling.py
------------------------------------------------
TVL in ETH:  150000
------------------------------------------------
cluster_size 16
threshold_size: 11
Number of validators: 4687.0
Attacker controls ratio: 0.85
------------------------------------------------
val_shares_all 74992
val_shares_sample: 63743
------------------------------------------------
Number of attacker controlled single validators: 3983.9374999999995
Number of attacker controlled single validators %: 0.8499973330488585
------------------------------------------------
Number of attacker controlled validator clusters: 4581
Number of attacker controlled validator clusters %: 0.9773842543204608
------------------------------------------------
Delta between single validators - validator clusters %: -0.12738692127160234
PS C:\\not-sync\\git2\\cluster-modelling> python .\\cluster_modeling.py
------------------------------------------------
TVL in ETH:  150000
------------------------------------------------
cluster_size 16
threshold_size: 11
Number of validators: 4687.0
Attacker controls ratio: 0.88
------------------------------------------------
val_shares_all 74992
Number of attacker controlled single validators: 4124.5
Number of attacker controlled single validators %: 0.879987198634521
------------------------------------------------
Number of attacker controlled validator clusters: 4659
Number of attacker controlled validator clusters %: 0.9940260294431406
------------------------------------------------
Delta between single validators - validator clusters %: -0.11403883080861954

```