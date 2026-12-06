# Feature dictionary (all use data up to hour t only)
| Feature | Definition | Why |
|---|---|---|
| map_mean_6h | mean MAP, last 6 h | renal perfusion |
| map_min_12h | min MAP, last 12 h | worst hypotension |
| map_auc_lt65_6h | sum of (65 - MAP) where MAP < 65, last 6 h | depth and duration of hypoperfusion |
| uo_mean_6h | mean urine output (mL/kg/h), last 6 h | oliguria |
| uo_slope_6h | change in 6 h mean over 6 h | falling output |
| cr_last, cr_drawn | last creatinine (forward-fill up to 24 h), drawn this hour flag | lag marker, clinical suspicion |
| cr_delta_baseline | cr_last minus first creatinine | trend |
| lactate_last, lactate_drawn | same logic | hypoperfusion |
| vaso_cum_24h | cumulative vasopressor dose, 24 h | severity |
| nephrotoxic_24h | any nephrotoxic drug, 24 h | toxicity |
Planned: BUN/creatinine ratio, potassium, sodium, bicarbonate, age, comorbidities.
