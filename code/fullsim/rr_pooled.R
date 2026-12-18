# Rambachan-Roth relative magnitudes (Mbar=1) on the pooled study. args: dir sigma mode(cover|length) from to
# "stops+hidden" equals "stops" with .05 added after treatment (same noise draws), so one run at two points covers both:
# the truth is 0 for stops and -.05 (in stops units) for stops+hidden. The true effect of 1 is subtracted.
suppressMessages(library(HonestDiD)); a<-commandArgs(TRUE); sg<-as.numeric(a[2])
B<-as.matrix(read.csv(sprintf("%s/pool_%s_stops.csv",a[1],a[2]),header=FALSE)); S<-as.matrix(read.csv(sprintf("%s/S_%s.csv",a[1],a[2]),header=FALSE)); dimnames(S)<-NULL
B[,5:8]<-B[,5:8]-1; l<-matrix(rep(.25,4))
f<-function(i,g,lo,hi) suppressWarnings(computeConditionalCS_DeltaRM(betahat=as.numeric(B[i,]),sigma=S,numPrePeriods=4,numPostPeriods=4,l_vec=l,Mbar=1,hybrid_flag="LF",gridPoints=g,grid.lb=lo,grid.ub=hi))
for(i in as.integer(a[4]):as.integer(a[5])){
  if(a[3]=="cover"){x<-f(i,2,-.05,0); cat(a[2],i,x$accept[2],x$accept[1],"\n")}
  else {h<-max(.4,10*sg); x<-f(i,200,-h,h); g<-x$grid[x$accept==1]; cat(a[2],i,min(g),max(g),h,"\n")}}
