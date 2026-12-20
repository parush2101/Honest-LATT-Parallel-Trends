for y in $(seq 1990 2023); do [ -s tri/$y.csv.gz ] || curl -s -m 170 "https://data.epa.gov/efservice/downloads/tri/mv_tri_basic_download/${y}_US/csv" -o tri/$y.csv && gzip -f tri/$y.csv; done
