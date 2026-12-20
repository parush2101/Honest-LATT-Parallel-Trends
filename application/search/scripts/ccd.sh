curl -s -m 590 https://educationdata.urban.org/csv/ccd/schools_ccd_directory.csv | /private/tmp/claude-501/s/128456223115/scratchpad/v/bin/python -I -c "
import csv,sys,gzip
r=csv.DictReader(sys.stdin); K=['year','ncessch','leaid','fips','latitude','longitude','county_code','school_type','school_status','charter','magnet','virtual','enrollment','teachers_fte','free_or_reduced_price_lunch','free_lunch','title_i_status','title_i_schoolwide','lowest_grade_offered','highest_grade_offered','school_level','urban_centric_locale']
K=[k for k in K if k in r.fieldnames]; w=csv.writer(gzip.open('edu/ccd.csv.gz','wt')); w.writerow(K)
for x in r: w.writerow([x[k] for k in K])
"
echo done > edu/ccd.done
