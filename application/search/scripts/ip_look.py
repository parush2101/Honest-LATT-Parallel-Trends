from ip import *
for y in (2001,2005,2010,2014,2018,2023):
    for f in (f'IC{y}',f'ADM{y}',f'HD{y}',f'EFFY{y}',f'SFA{y%100:02d}{(y+1)%100:02d}'):
        try: d=rd(f); print(f,d.shape,[c for c in d.columns if re.match(r'admcon|applcn$|applc|admss|enrlt|enrlft|instnm|slo|pset4|distnc|^ft_ug|fyrace24|efytotlt|upgrnt|pgrnt|effylev|lstudy|confno|ropub|control|iclevel|opeflag|sport|tuition2$',c)][:45])
        except Exception as e: print(f,'ERR',str(e)[:80])
