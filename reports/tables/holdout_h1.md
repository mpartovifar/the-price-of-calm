# Holdout - H1 detail

|                                                   | Unit     |   N |   Estimate_bps |   SE_HAC_bps |   z_HAC |   p_HAC_one_sided |   p_iid_one_sided |   HAC_lags | Note                     |
|:--------------------------------------------------|:---------|----:|---------------:|-------------:|--------:|------------------:|------------------:|-----------:|:-------------------------|
| ('ITX.MC vs ^IBEX', 'BBC mean spread')            | bps/day  | 128 |        -6.2833 |      10.0814 | -0.6233 |            0.7334 |            0.7322 |          4 |                          |
| ('ITX.MC vs ^IBEX', 'BBC minus off-season')       | bps/day  | 514 |        -0.8447 |      11.8151 | -0.0715 |            0.5285 |            0.5269 |          5 |                          |
| ('ITX.MC vs PDD', 'BBC mean spread')              | bps/day  | 128 |        38.2517 |      28.1491 |  1.3589 |            0.0871 |            0.0810 |          4 |                          |
| ('ITX.MC vs PDD', 'BBC minus off-season')         | bps/day  | 514 |        38.8167 |      30.9383 |  1.2546 |            0.1048 |            0.0779 |          5 |                          |
| ('ITX.MC vs ^IBEX', 'Market-model BBC alpha')     | bps/day  | 514 |        -4.8191 |       9.8589 | -0.4888 |            0.6875 |            0.6716 |          5 | beta = 0.910             |
| ('ITX.MC vs ^IBEX', 'Market-model BBC minus off') | bps/day  | 514 |        -0.0240 |      11.8060 | -0.0020 |            0.5008 |            0.5008 |          5 | beta = 0.910             |
| ('ITX.MC vs PDD', 'Weekly BBC mean spread')       | bps/week |  26 |       176.7221 |     143.3260 |  1.2330 |            0.1088 |            0.1082 |          2 | Friday-to-Friday returns |
