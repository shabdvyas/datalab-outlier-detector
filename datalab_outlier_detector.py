"""DataLab Outlier Detector - stdlib only."""
import statistics
DATA=[12,13,12,14,13,15,12,14,13,12,90,14,13,15,12,-40,13,14]

def quartiles(data):
    s=sorted(data); n=len(s)
    def q(p):
        pos=p*(n-1); lo=int(pos); hi=min(lo+1,n-1); return s[lo]+(s[hi]-s[lo])*(pos-lo)
    return q(0.25),q(0.75)

def iqr_outliers(data,k=1.5):
    q1,q3=quartiles(data); iqr=q3-q1
    return [x for x in data if x<q1-k*iqr or x>q3+k*iqr],(q1,q3,iqr)

def zscore_outliers(data,threshold=2.0):
    mu,sd=statistics.mean(data),statistics.pstdev(data)
    return [(x,round((x-mu)/sd,2)) for x in data if abs((x-mu)/sd)>threshold]

def mad_outliers(data,threshold=3.5):
    med=statistics.median(data); mad=statistics.median([abs(x-med) for x in data]) or 1e-9
    return [(x,round(0.6745*(x-med)/mad,2)) for x in data if abs(0.6745*(x-med)/mad)>threshold]

def main():
    print("DataLab Outlier Detector"); print("data:",DATA)
    print(f"mean={statistics.mean(DATA):.2f} median={statistics.median(DATA)} stdev={statistics.pstdev(DATA):.2f}")
    out,(q1,q3,iqr)=iqr_outliers(DATA); print(f"IQR q1={q1} q3={q3} iqr={iqr} outliers={out}")
    print("Z-score >2:",zscore_outliers(DATA))
    print("MAD modified z >3.5:",mad_outliers(DATA))
    clean=[x for x in DATA if x not in out]
    print(f"clean mean={statistics.mean(clean):.2f} (n={len(clean)})")

if __name__=="__main__": main()
