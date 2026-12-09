| design                          | regime   | method          |   units |   fdr |   power |   p_none |   bound |
|:--------------------------------|:---------|:----------------|--------:|------:|--------:|---------:|--------:|
| main (cal 0.35, m 60, dup 0.98) | random   | bayes_fdr_pev   |      17 | 0.092 |   0.145 |    0.569 |   0.159 |
| main (cal 0.35, m 60, dup 0.98) | random   | cs_clip_learned |      17 | 0.118 |   0.16  |    0.639 |   0.159 |
| main (cal 0.35, m 60, dup 0.98) | random   | cs_clip_pev     |      17 | 0.121 |   0.162 |    0.625 |   0.159 |
| main (cal 0.35, m 60, dup 0.98) | random   | cs_clip_raw     |      17 | 0.118 |   0.161 |    0.633 |   0.159 |
| main (cal 0.35, m 60, dup 0.98) | random   | truncation      |      17 | 0.524 |   0.481 |    0     |   0.159 |
| main (cal 0.35, m 60, dup 0.98) | random   | ucp_clip_raw    |      17 | 0.609 |   0.649 |    0     |   0.159 |
| main (cal 0.35, m 60, dup 0.98) | shift    | bayes_fdr_pev   |      85 | 0.022 |   0.043 |    0.843 |   0.158 |
| main (cal 0.35, m 60, dup 0.98) | shift    | cs_clip_learned |      85 | 0.161 |   0.227 |    0.707 |   0.158 |
| main (cal 0.35, m 60, dup 0.98) | shift    | cs_clip_pev     |      85 | 0.096 |   0.158 |    0.769 |   0.158 |
| main (cal 0.35, m 60, dup 0.98) | shift    | cs_clip_raw     |      85 | 0.093 |   0.154 |    0.769 |   0.158 |
| main (cal 0.35, m 60, dup 0.98) | shift    | truncation      |      85 | 0.639 |   0.389 |    0     |   0.158 |
| main (cal 0.35, m 60, dup 0.98) | shift    | ucp_clip_raw    |      85 | 0.527 |   0.446 |    0.182 |   0.158 |
| cal_frac 0.20                   | random   | bayes_fdr_pev   |      17 | 0.121 |   0.168 |    0.524 |   0.159 |
| cal_frac 0.20                   | random   | cs_clip_learned |      17 | 0.14  |   0.193 |    0.606 |   0.159 |
| cal_frac 0.20                   | random   | cs_clip_pev     |      17 | 0.13  |   0.184 |    0.629 |   0.159 |
| cal_frac 0.20                   | random   | cs_clip_raw     |      17 | 0.134 |   0.185 |    0.629 |   0.159 |
| cal_frac 0.20                   | random   | truncation      |      17 | 0.514 |   0.49  |    0     |   0.159 |
| cal_frac 0.20                   | random   | ucp_clip_raw    |      17 | 0.6   |   0.654 |    0     |   0.159 |
| cal_frac 0.20                   | shift    | bayes_fdr_pev   |      85 | 0.023 |   0.051 |    0.832 |   0.158 |
| cal_frac 0.20                   | shift    | cs_clip_learned |      85 | 0.165 |   0.232 |    0.7   |   0.158 |
| cal_frac 0.20                   | shift    | cs_clip_pev     |      85 | 0.087 |   0.151 |    0.788 |   0.158 |
| cal_frac 0.20                   | shift    | cs_clip_raw     |      85 | 0.084 |   0.15  |    0.788 |   0.158 |
| cal_frac 0.20                   | shift    | truncation      |      85 | 0.625 |   0.394 |    0     |   0.158 |
| cal_frac 0.20                   | shift    | ucp_clip_raw    |      85 | 0.516 |   0.454 |    0.171 |   0.158 |
| cal_frac 0.50                   | random   | bayes_fdr_pev   |      17 | 0.094 |   0.136 |    0.582 |   0.159 |
| cal_frac 0.50                   | random   | cs_clip_learned |      17 | 0.127 |   0.164 |    0.582 |   0.159 |
| cal_frac 0.50                   | random   | cs_clip_pev     |      17 | 0.138 |   0.165 |    0.559 |   0.159 |
| cal_frac 0.50                   | random   | cs_clip_raw     |      17 | 0.149 |   0.166 |    0.553 |   0.159 |
| cal_frac 0.50                   | random   | truncation      |      17 | 0.527 |   0.467 |    0     |   0.159 |
| cal_frac 0.50                   | random   | ucp_clip_raw    |      17 | 0.607 |   0.639 |    0     |   0.159 |
| cal_frac 0.50                   | shift    | bayes_fdr_pev   |      85 | 0.019 |   0.042 |    0.859 |   0.158 |
| cal_frac 0.50                   | shift    | cs_clip_learned |      85 | 0.164 |   0.228 |    0.697 |   0.158 |
| cal_frac 0.50                   | shift    | cs_clip_pev     |      85 | 0.087 |   0.144 |    0.776 |   0.158 |
| cal_frac 0.50                   | shift    | cs_clip_raw     |      85 | 0.08  |   0.133 |    0.788 |   0.158 |
| cal_frac 0.50                   | shift    | truncation      |      85 | 0.644 |   0.375 |    0     |   0.158 |
| cal_frac 0.50                   | shift    | ucp_clip_raw    |      85 | 0.533 |   0.44  |    0.179 |   0.158 |
| m_cap 30                        | random   | bayes_fdr_pev   |      17 | 0.064 |   0.125 |    0.676 |   0.159 |
| m_cap 30                        | random   | cs_clip_learned |      17 | 0.138 |   0.172 |    0.641 |   0.159 |
| m_cap 30                        | random   | cs_clip_pev     |      17 | 0.152 |   0.181 |    0.594 |   0.159 |
| m_cap 30                        | random   | cs_clip_raw     |      17 | 0.142 |   0.18  |    0.6   |   0.159 |
| m_cap 30                        | random   | truncation      |      17 | 0.531 |   0.469 |    0     |   0.159 |
| m_cap 30                        | random   | ucp_clip_raw    |      17 | 0.619 |   0.644 |    0     |   0.159 |
| m_cap 30                        | shift    | bayes_fdr_pev   |      85 | 0.015 |   0.043 |    0.891 |   0.158 |
| m_cap 30                        | shift    | cs_clip_learned |      85 | 0.15  |   0.22  |    0.724 |   0.158 |
| m_cap 30                        | shift    | cs_clip_pev     |      85 | 0.084 |   0.152 |    0.794 |   0.158 |
| m_cap 30                        | shift    | cs_clip_raw     |      85 | 0.086 |   0.148 |    0.788 |   0.158 |
| m_cap 30                        | shift    | truncation      |      85 | 0.635 |   0.383 |    0     |   0.158 |
| m_cap 30                        | shift    | ucp_clip_raw    |      85 | 0.494 |   0.448 |    0.224 |   0.158 |
| m_cap 120                       | random   | bayes_fdr_pev   |      17 | 0.097 |   0.158 |    0.524 |   0.16  |
| m_cap 120                       | random   | cs_clip_learned |      17 | 0.11  |   0.158 |    0.635 |   0.16  |
| m_cap 120                       | random   | cs_clip_pev     |      17 | 0.13  |   0.161 |    0.588 |   0.16  |
| m_cap 120                       | random   | cs_clip_raw     |      17 | 0.135 |   0.161 |    0.588 |   0.16  |
| m_cap 120                       | random   | truncation      |      17 | 0.525 |   0.478 |    0     |   0.16  |
| m_cap 120                       | random   | ucp_clip_raw    |      17 | 0.619 |   0.647 |    0     |   0.16  |
| m_cap 120                       | shift    | bayes_fdr_pev   |      85 | 0.026 |   0.046 |    0.835 |   0.159 |
| m_cap 120                       | shift    | cs_clip_learned |      85 | 0.154 |   0.216 |    0.709 |   0.159 |
| m_cap 120                       | shift    | cs_clip_pev     |      85 | 0.075 |   0.14  |    0.803 |   0.159 |
| m_cap 120                       | shift    | cs_clip_raw     |      85 | 0.075 |   0.135 |    0.8   |   0.159 |
| m_cap 120                       | shift    | truncation      |      85 | 0.637 |   0.388 |    0     |   0.159 |
| m_cap 120                       | shift    | ucp_clip_raw    |      85 | 0.528 |   0.442 |    0.176 |   0.159 |
| dup threshold 0.95              | random   | bayes_fdr_pev   |      17 | 0.096 |   0.143 |    0.588 |   0.16  |
| dup threshold 0.95              | random   | cs_clip_learned |      17 | 0.109 |   0.142 |    0.688 |   0.16  |
| dup threshold 0.95              | random   | cs_clip_pev     |      17 | 0.12  |   0.162 |    0.635 |   0.16  |
| dup threshold 0.95              | random   | cs_clip_raw     |      17 | 0.115 |   0.157 |    0.653 |   0.16  |
| dup threshold 0.95              | random   | truncation      |      17 | 0.531 |   0.478 |    0     |   0.16  |
| dup threshold 0.95              | random   | ucp_clip_raw    |      17 | 0.615 |   0.647 |    0     |   0.16  |
| dup threshold 0.95              | shift    | bayes_fdr_pev   |      85 | 0.022 |   0.048 |    0.847 |   0.158 |
| dup threshold 0.95              | shift    | cs_clip_learned |      85 | 0.154 |   0.225 |    0.709 |   0.158 |
| dup threshold 0.95              | shift    | cs_clip_pev     |      85 | 0.084 |   0.148 |    0.779 |   0.158 |
| dup threshold 0.95              | shift    | cs_clip_raw     |      85 | 0.083 |   0.144 |    0.776 |   0.158 |
| dup threshold 0.95              | shift    | truncation      |      85 | 0.636 |   0.379 |    0     |   0.158 |
| dup threshold 0.95              | shift    | ucp_clip_raw    |      85 | 0.54  |   0.447 |    0.162 |   0.158 |