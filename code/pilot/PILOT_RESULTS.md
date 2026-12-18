# Pilot: cancelling cohort pre-trends (2026-12-18). Not in the paper.
12 equal cohorts (6 flat, 3 up, 3 down), true effect 1, c = 0.25, 20,000 draws, Sigma known. sigma = SE of one cohort coefficient.
"hidden" = flat cohorts violate by 0.10 after treatment, so M = 0.10 is the correct bound.

```
coverage/median length for LATT: fixed-set (ignores selection) | ours | sample split, at each M

sigma=0.03 none: pooled pre-test passes 95.0%  ATT bias +0.000 coverage 95.1 len 0.024 | LATT bias +0.000, trending cohorts kept 6.00, flat kept 6.00, empty 0.0%
   M=   0: fixed  95.1 0.024 | ours  95.1 0.024 (p90 0.02) | split  95.1 0.034 (p90 0.03)
   M= 0.1: fixed 100.0 0.220 | ours 100.0 0.224 (p90 0.22) | split 100.0 0.229 (p90 0.23)
   M=0.25: fixed 100.0 0.520 | ours 100.0 0.524 (p90 0.52) | split 100.0 0.529 (p90 0.53)

sigma=0.03 persists: pooled pre-test passes 95.0%  ATT bias +0.000 coverage 95.1 len 0.024 | LATT bias +0.000, trending cohorts kept 0.00, flat kept 6.00, empty 0.0%
   M=   0: fixed  95.0 0.034 | ours  95.0 0.034 (p90 0.03) | split  95.0 0.049 (p90 0.05)
   M= 0.1: fixed 100.0 0.229 | ours 100.0 0.234 (p90 0.23) | split 100.0 0.241 (p90 0.24)
   M=0.25: fixed 100.0 0.529 | ours 100.0 0.534 (p90 0.53) | split 100.0 0.541 (p90 0.54)

sigma=0.03 stops: pooled pre-test passes 95.0%  ATT bias +0.063 coverage 0.0 len 0.024 | LATT bias +0.000, trending cohorts kept 0.00, flat kept 6.00, empty 0.0%
   M=   0: fixed  95.0 0.034 | ours  95.0 0.034 (p90 0.03) | split  95.0 0.049 (p90 0.05)
   M= 0.1: fixed 100.0 0.229 | ours 100.0 0.234 (p90 0.23) | split 100.0 0.241 (p90 0.24)
   M=0.25: fixed 100.0 0.529 | ours 100.0 0.534 (p90 0.53) | split 100.0 0.541 (p90 0.54)

sigma=0.03 stops+hidden: pooled pre-test passes 95.0%  ATT bias +0.113 coverage 0.0 len 0.024 | LATT bias +0.100, trending cohorts kept 0.00, flat kept 6.00, empty 0.0%
   M=   0: fixed   0.0 0.034 | ours   0.0 0.034 (p90 0.03) | split   0.0 0.049 (p90 0.05)
   M= 0.1: fixed  95.1 0.229 | ours  97.4 0.234 (p90 0.23) | split  95.0 0.241 (p90 0.24)
   M=0.25: fixed 100.0 0.529 | ours 100.0 0.534 (p90 0.53) | split 100.0 0.541 (p90 0.54)

sigma=0.1 none: pooled pre-test passes 95.0%  ATT bias +0.000 coverage 95.1 len 0.081 | LATT bias +0.000, trending cohorts kept 5.73, flat kept 5.73, empty 0.0%
   M=   0: fixed  95.3 0.081 | ours  95.2 0.085 (p90 0.11) | split  95.0 0.133 (p90 0.15)
   M= 0.1: fixed 100.0 0.268 | ours 100.0 0.285 (p90 0.31) | split 100.0 0.311 (p90 0.33)
   M=0.25: fixed 100.0 0.568 | ours 100.0 0.585 (p90 0.61) | split 100.0 0.611 (p90 0.63)

sigma=0.1 persists: pooled pre-test passes 95.0%  ATT bias +0.000 coverage 95.1 len 0.081 | LATT bias -0.000, trending cohorts kept 0.25, flat kept 5.73, empty 0.0%
   M=   0: fixed  89.7 0.115 | ours  90.5 0.115 (p90 0.14) | split  89.3 0.178 (p90 0.23)
   M= 0.1: fixed 100.0 0.296 | ours 100.0 0.315 (p90 0.34) | split  99.8 0.349 (p90 0.39)
   M=0.25: fixed 100.0 0.596 | ours 100.0 0.615 (p90 0.64) | split 100.0 0.649 (p90 0.69)

sigma=0.1 stops: pooled pre-test passes 95.0%  ATT bias +0.063 coverage 14.7 len 0.081 | LATT bias +0.005, trending cohorts kept 0.25, flat kept 5.73, empty 0.0%
   M=   0: fixed  92.1 0.115 | ours  92.5 0.115 (p90 0.14) | split  91.4 0.178 (p90 0.23)
   M= 0.1: fixed 100.0 0.296 | ours 100.0 0.315 (p90 0.34) | split  99.9 0.349 (p90 0.39)
   M=0.25: fixed 100.0 0.596 | ours 100.0 0.615 (p90 0.64) | split 100.0 0.649 (p90 0.69)

sigma=0.1 stops+hidden: pooled pre-test passes 95.0%  ATT bias +0.113 coverage 0.0 len 0.081 | LATT bias +0.101, trending cohorts kept 0.25, flat kept 5.73, empty 0.0%
   M=   0: fixed   8.5 0.115 | ours  12.4 0.115 (p90 0.14) | split  40.4 0.178 (p90 0.23)
   M= 0.1: fixed  93.8 0.296 | ours  96.7 0.315 (p90 0.34) | split  93.2 0.349 (p90 0.39)
   M=0.25: fixed 100.0 0.596 | ours 100.0 0.615 (p90 0.64) | split 100.0 0.649 (p90 0.69)

sigma=0.15 none: pooled pre-test passes 95.0%  ATT bias +0.000 coverage 95.1 len 0.122 | LATT bias +0.000, trending cohorts kept 4.23, flat kept 4.24, empty 0.0%
   M=   0: fixed  95.6 0.141 | ours  95.2 0.175 (p90 0.53) | split  95.0 0.267 (p90 0.34)
   M= 0.1: fixed 100.0 0.318 | ours  99.7 0.375 (p90 0.73) | split  99.6 0.424 (p90 0.49)
   M=0.25: fixed 100.0 0.618 | ours  99.9 0.675 (p90 1.03) | split 100.0 0.724 (p90 0.79)

sigma=0.15 persists: pooled pre-test passes 95.0%  ATT bias +0.000 coverage 95.1 len 0.122 | LATT bias +0.000, trending cohorts kept 0.50, flat kept 4.24, empty 0.0%
   M=   0: fixed  89.2 0.189 | ours  91.0 0.235 (p90 0.61) | split  89.6 0.345 (p90 0.60)
   M= 0.1: fixed  99.6 0.358 | ours  99.5 0.435 (p90 0.81) | split  97.3 0.489 (p90 0.71)
   M=0.25: fixed 100.0 0.658 | ours  99.8 0.735 (p90 1.11) | split  99.9 0.789 (p90 1.00)

sigma=0.15 stops: pooled pre-test passes 95.0%  ATT bias +0.063 coverage 47.7 len 0.122 | LATT bias +0.012, trending cohorts kept 0.50, flat kept 4.24, empty 0.0%
   M=   0: fixed  91.7 0.189 | ours  92.6 0.235 (p90 0.61) | split  91.8 0.345 (p90 0.60)
   M= 0.1: fixed  99.8 0.358 | ours  99.5 0.435 (p90 0.81) | split  98.1 0.489 (p90 0.71)
   M=0.25: fixed 100.0 0.658 | ours  99.8 0.735 (p90 1.11) | split  99.9 0.789 (p90 1.00)

sigma=0.15 stops+hidden: pooled pre-test passes 95.0%  ATT bias +0.113 coverage 4.8 len 0.122 | LATT bias +0.102, trending cohorts kept 0.50, flat kept 4.24, empty 0.0%
   M=   0: fixed  46.9 0.189 | ours  57.3 0.235 (p90 0.61) | split  76.8 0.345 (p90 0.60)
   M= 0.1: fixed  93.5 0.358 | ours  96.6 0.435 (p90 0.81) | split  93.4 0.489 (p90 0.71)
   M=0.25: fixed 100.0 0.658 | ours  99.8 0.735 (p90 1.11) | split  99.8 0.789 (p90 1.00)

HonestDiD relative magnitudes, Mbar = 1, on the pooled study (few draws):
RR ('0.1', 'none') n 120 nonfinite 0 cover 100.0 med len 0.437
RR ('0.03', 'stops') n 60 nonfinite 0 cover 55.0 med len 0.122
RR ('0.1', 'persists') n 120 nonfinite 0 cover 100.0 med len 0.437
RR ('0.1', 'stops+hidden') n 120 nonfinite 0 cover 100.0 med len 0.437
RR ('0.1', 'stops') n 120 nonfinite 0 cover 100.0 med len 0.437
```
