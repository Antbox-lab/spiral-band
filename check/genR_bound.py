# 一般剖面 R(s)>=1：核 (1) 偶数性 (2) 咬窗 => |u_m|<R** (3) rho2 <= 4+2 floor(T**)
import numpy as np
from scipy.stats import norm
a=4.560335895951
def R(s):
    return np.exp(0.3*np.sqrt(2*np.pi)*0.6*(norm.cdf((s-4)/0.6)-norm.cdf(-4/0.6)))
def D2(u,s0,w):
    R0=R(s0); R1=R(s0+u); phi=w*(2*s0+u)
    return a*a*u*u+R1*R1+R0*R0-2*R1*R0*np.cos(phi)
def Rstar(w):
    K=w*w/a/a; z=(np.sqrt(K*K+K+1)-1)/K
    return w*np.sqrt(1-z*z)/a**2+np.arccos(z)/w
print('R range: R(0.3)=%.6f R(4)=%.6f R(7.5)=%.12f'%(R(0.3),R(4),R(7.5)))
W=1.0/a
print('\n%6s %10s %12s %6s %6s %6s %6s'%('mu','T**','R**','maxSeg','bound','rho2max','viol'))
for mu in [0,2,4,6,7.0,7.29,7.90,10,20]:
    w=2*np.pi+mu; Rs=Rstar(w); T=Rs*w/np.pi
    segmax=0; viol_even=0; viol_bite=0; viol_bound=0; rows=[]
    for s0 in np.linspace(0.3,7.5,361):
        us=np.linspace(-W,W,200001)
        f=D2(us,s0,w)-1.0
        neg=f<0
        nseg=int(np.sum(neg[1:]&~neg[:-1])+ (1 if neg[0] else 0))
        segmax=max(segmax,nseg)
        if nseg*2%2!=0: viol_even+=1
        # 每个负段对应的谷心距
        idx=np.where(neg[1:]&~neg[:-1])[0]
        if neg[0]: idx=np.r_[0,idx]
        for i in idx:
            # 段中心附近找谷心 u_m = 2 pi m/w - 2 s0 最近者
            um_theory=None
            val=us[i:i+1]
            # 找该负段覆盖的 u 范围中点
        # 咬窗判据: 若某 m 的谷被咬 ||u_m| 必 < R**
        for m in range(-40,41):
            um=2*np.pi*m/w-2*s0
            if abs(um)>W+1e-12: continue
            # 该谷是否让窗口内某点变负? 用谷心邻域近似: 检查 u 落在 um 附近 0.02 内是否有负
            lo=max(-W,um-0.02); hi=min(W,um+0.02)
            if lo>=hi: continue
            uu=np.linspace(lo,hi,41)
            if np.any(D2(uu,s0,w)-1<0) and abs(um)>=Rs: viol_bite+=1
        cnt=sum(1 for m in range(-40,41) if abs(2*np.pi*m/w-2*s0)<Rs)
        if 2*(1+cnt)>4+2*int(np.floor(T))+1e-9: viol_bound+=1
    print('%6.2f %10.6f %12.9f %6d %6d %6d %6d/%d/%d'%(mu,T,Rs,segmax,2+int(np.floor(T)),2*(1+segmax),viol_even,viol_bite,viol_bound))
