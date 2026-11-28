# Inference v2 - H3 volume models with corporate-calendar controls

| Model                            |        N |   BBC_uplift_% |   CI95_low_% |   CI95_high_% |   z_HAC |   p_HAC_one_sided |   Results_window_uplift_% |   Index_expiry_uplift_% |   Dividend_window_uplift_% |
|:---------------------------------|---------:|---------------:|-------------:|--------------:|--------:|------------------:|--------------------------:|------------------------:|---------------------------:|
| M0: BBC + year effects           | 983.0000 |        29.4497 |       9.1820 |       53.4797 |  2.9712 |            0.0015 |                  nan      |                nan      |                   nan      |
| M1: + results days, index expiry | 983.0000 |        29.2271 |       7.7948 |       54.9207 |  2.7713 |            0.0028 |                   43.1487 |                 96.1541 |                   nan      |
| M2: + ex-dividend window         | 983.0000 |        10.3202 |      -1.9332 |       24.1047 |  1.6350 |            0.0510 |                   59.0467 |                108.2362 |                    95.8827 |
