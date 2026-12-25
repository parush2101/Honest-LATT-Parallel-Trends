suppressMessages({.libPaths(c("lib",.libPaths())); library(CohortHonestDiD)}); a<-commandArgs(TRUE)
# betas b (G x K), covariance V of vec by cohort, sizes; pre = -P..-1 with base 0 in his timing (last pre period = 0)
mk<-function(b,V,coh,sz,P){ G<-nrow(b);H<-ncol(b)-P; info<-do.call(rbind,lapply(1:G,function(g) data.frame(cohort=coh[g],relative_period=(-P):H))); nm<-paste0("c",info$cohort,"_",info$relative_period)
 info$coordinate<-nm; info$type<-ifelse(info$relative_period<=0,"pre","post"); n<-length(nm); keep<-info$relative_period!=0; x<-setNames(numeric(n),nm); x[keep]<-as.vector(t(b)); W<-matrix(0,n,n); W[keep,keep]<-V; dimnames(W)<-list(nm,nm); I<-diag(n); dimnames(I)<-list(nm,nm)
 cohort_input(x,W,info[c("coordinate","cohort","relative_period","type")],I,I[!keep,,drop=FALSE],setNames(sz,coh),"cs_nt") }
pr<-function(l,r) cat(l,sprintf("%.3f %.3f (%s)\n",r$intervals$lower,r$intervals$upper,r$intervals$status),sep=" ")
if(a[1]=="shale"){ for(k in c("pop","cou")){ b<-as.matrix(read.csv(paste0(k,"_b.csv"),header=FALSE)); V<-as.matrix(read.csv(paste0(k,"_V.csv"),header=FALSE)); z<-as.matrix(read.csv(paste0(k,"_n.csv"),header=FALSE)); f<-mk(b,V,as.integer(z[,1]),z[,2],4)
  for(M in c(0,.1,.5)) pr(paste(k,"SD",M),suppressWarnings(cohort_sensitivity(f,"SD",M=M,seed=1))) } }
if(a[1]=="sim"){ set.seed(1); sg<-as.numeric(a[2]); S<-sg^2*.5^abs(outer(1:8,1:8,"-")); e<-c(-5:-2,0:3); d<-matrix(0,12,8); for(g in 7:9) d[g,]<-.1*(e+1); for(g in 10:12) d[g,1:4]<- -.1*(e[1:4]+1); d[,5:8]<-d[,5:8]+1
 for(i in 1:3){ b<-d+matrix(rnorm(96),12)%*%chol(S); write.table(b,sprintf("sim_%s_%d.csv",a[2],i),sep=",",row.names=FALSE,col.names=FALSE); f<-mk(b,kronecker(diag(12),S),2001:2012,rep(1,12),4); for(M in c(0,.1)) pr(paste("SD",i,M),suppressWarnings(cohort_sensitivity(f,"SD",M=M,seed=1))) }
 for(i in 1:3){ b<-(d+matrix(rnorm(96),12)%*%chol(S))[c(1,7+(i>1)*3),]; write.table(b,sprintf("rm_%s_%d.csv",a[2],i),sep=",",row.names=FALSE,col.names=FALSE); f<-mk(b,kronecker(diag(2),S),2001:2002,c(1,1),4); t0<-proc.time()[3]; r<-suppressWarnings(cohort_sensitivity(f,"RM",M=1,seed=1,control=list(topology.audit=FALSE))); pr(paste("RM 2 cohorts",i,round(proc.time()[3]-t0),"s"),r) } }
