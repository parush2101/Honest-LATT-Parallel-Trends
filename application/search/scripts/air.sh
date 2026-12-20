S='$select=year,quarter,citymarketid_1,citymarketid_2,airport_1,airport_2,nsmiles,passengers,fare,carrier_lg,large_ms,fare_lg,carrier_low,lf_ms,fare_low'
for y in $(seq 1993 2025); do [ $(wc -c < air/$y.csv 2>/dev/null || echo 0) -gt 10000 ] || curl -s -m 60 -g "https://data.transportation.gov/resource/tfrh-tu9e.csv?$S&\$where=year='$y'&\$limit=50000" -o air/$y.csv; done; wc -l air/* | tail -40
