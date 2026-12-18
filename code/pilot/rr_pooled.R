# HonestDiD relative magnitudes (Mbar = 1) on the pooled event study. args: dir sigma scenario from to
# true effect (1) is subtracted so the package's default grid, centred at zero, contains it
suppressMessages(library(HonestDiD)); a<-commandArgs(TRUE)
B<-as.matrix(read.csv(sprintf("%s/pool_%s_%s.csv",a[1],a[2],a[3]),header=FALSE)); S<-as.matrix(read.csv(sprintf("%s/S_%s.csv",a[1],a[2]),header=FALSE)); dimnames(S)<-NULL
ii<-as.integer(a[4]):as.integer(a[5]); B[,5:8]<-B[,5:8]-1; l<-matrix(rep(.25,4))
r<-t(sapply(ii,function(i){x<-suppressWarnings(createSensitivityResults_relativeMagnitudes(betahat=as.numeric(B[i,]),sigma=S,numPrePeriods=4,numPostPeriods=4,l_vec=l,Mbarvec=1,gridPoints=200)); c(x$lb,x$ub)}))
cat(a[2],a[3],sprintf("%.4f %.4f;",r[,1],r[,2]),"\n")
