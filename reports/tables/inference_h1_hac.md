# Inference v2 - H1 with HAC errors

|                                                   | Unit     |   N |   Estimate_bps |   SE_HAC_bps |   z_HAC |   p_HAC_one_sided |   p_iid_one_sided |   HAC_lags | Note                     |
|:--------------------------------------------------|:---------|----:|---------------:|-------------:|--------:|------------------:|------------------:|-----------:|:-------------------------|
| ('ITX.MC vs ^IBEX', 'BBC mean spread')            | bps/day  | 257 |        13.5220 |       6.6413 |  2.0360 |            0.0209 |            0.0264 |          4 |                          |
| ('ITX.MC vs ^IBEX', 'BBC minus off-season')       | bps/day  | 990 |        10.7949 |       7.7445 |  1.3939 |            0.0817 |            0.0950 |          6 |                          |
| ('ITX.MC vs PDD', 'BBC mean spread')              | bps/day  | 257 |       -10.7480 |      24.3257 | -0.4418 |            0.6707 |            0.6587 |          4 |                          |
| ('ITX.MC vs PDD', 'BBC minus off-season')         | bps/day  | 990 |       -17.2571 |      29.8475 | -0.5782 |            0.7184 |            0.6911 |          6 |                          |
| ('ITX.MC vs ^IBEX', 'Market-model BBC alpha')     | bps/day  | 990 |        13.4431 |       6.6344 |  2.0263 |            0.0214 |            0.0286 |          6 | beta = 1.086             |
| ('ITX.MC vs ^IBEX', 'Market-model BBC minus off') | bps/day  | 990 |        11.1777 |       7.8358 |  1.4265 |            0.0769 |            0.0869 |          6 | beta = 1.086             |
| ('ITX.MC vs PDD', 'Weekly BBC mean spread')       | bps/week |  52 |       -42.6960 |     106.4886 | -0.4009 |            0.6558 |            0.6491 |          3 | Friday-to-Friday returns |
