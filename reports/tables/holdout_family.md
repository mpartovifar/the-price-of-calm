# Holdout - confirmatory family, Holm-adjusted

| ID   | Test                                                  |   Estimate | Unit      |   p_HAC_one_sided |   p_Holm | Significant_after_Holm   |
|:-----|:------------------------------------------------------|-----------:|:----------|------------------:|---------:|:-------------------------|
| H1a  | Inditex beats IBEX in BBC season (mean spread, HAC)   |    -6.2833 | bps/day   |            0.7334 |   0.7334 | False                    |
| H1b  | Inditex beats PDD in BBC season (mean spread, HAC)    |    38.2517 | bps/day   |            0.0871 |   0.1742 | False                    |
| H2   | PDD more volatile than Inditex (squared returns, HAC) |     1.5136 | vol ratio |            0.0000 |   0.0000 | True                     |
| H3   | Apr-Jun volume uplift net of corporate calendar (HAC) |    12.6157 | % uplift  |            0.0222 |   0.0665 | False                    |
