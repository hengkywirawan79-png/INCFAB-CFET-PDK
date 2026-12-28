"""Standard low-order SRH, radiative and Auger recombination rates."""
import numpy as np
def srh_recombination(n_m3,p_m3,ni_m3,tau_n_s,tau_p_s):
    n,p=np.broadcast_arrays(np.asarray(n_m3,float),np.asarray(p_m3,float))
    if np.any(n<0) or np.any(p<0) or ni_m3<=0 or tau_n_s<=0 or tau_p_s<=0: raise ValueError("invalid SRH inputs")
    return (n*p-ni_m3**2)/(tau_p_s*(n+ni_m3)+tau_n_s*(p+ni_m3))
def radiative_recombination(n_m3,p_m3,coefficient_m3_s):
    n,p=np.broadcast_arrays(np.asarray(n_m3,float),np.asarray(p_m3,float))
    if np.any(n<0) or np.any(p<0) or coefficient_m3_s<0: raise ValueError("invalid radiative inputs")
    return coefficient_m3_s*(n*p)
def auger_recombination(n_m3,p_m3,c_n_m6_s,c_p_m6_s):
    n,p=np.broadcast_arrays(np.asarray(n_m3,float),np.asarray(p_m3,float))
    if np.any(n<0) or np.any(p<0) or min(c_n_m6_s,c_p_m6_s)<0: raise ValueError("invalid Auger inputs")
    return (c_n_m6_s*n+c_p_m6_s*p)*(n*p)
def total_recombination(n_m3,p_m3,ni_m3,srh=None,radiative=None,auger=None):
    terms=[]
    if srh: terms.append(srh_recombination(n_m3,p_m3,ni_m3,**srh))
    if radiative: terms.append(radiative_recombination(n_m3,p_m3,**radiative))
    if auger: terms.append(auger_recombination(n_m3,p_m3,**auger))
    if not terms: return np.zeros_like(np.broadcast_arrays(n_m3,p_m3)[0],dtype=float)
    return sum(terms)
