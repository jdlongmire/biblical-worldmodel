"""Age-structured illustrative demographic recurrence.
Inclusive year-zero indexing: founding couple present in year zero;
update u=1 is applied for year zero, update u for year u-1.
Population after u updates. Eligible women at update u: Eve plus
one half of births from updates s <= u-25 (female maturity 25),
subject to survival. Births B(u)=W(u)/interval(u).
Pre-Fall mortality zero; post-Fall scenarios may change interval
and apply constant annual mortality hazard mu to every cohort.
"""
def run(updates=131, fall_update=None, pre_interval=5.0, post_interval=5.0,
        post_mu=0.0, maturity=25):
    births=[]  # births[u-1]
    # survival of a cohort born at update s, evaluated after update u:
    # deaths apply only in post-Fall updates (update > fall_update)
    def surv(born_update, u):
        if fall_update is None or post_mu==0: return 1.0
        exposed=max(0, u-max(fall_update, born_update))
        return (1-post_mu)**exposed
    pops=[]
    for u in range(1, updates+1):
        interval = post_interval if (fall_update is not None and u>fall_update) else pre_interval
        W=surv(0,u)  # Eve, present from year zero (born_update 0)
        for s in range(1, u-maturity+1):
            W += 0.5*births[s-1]*surv(s,u)
        births.append(W/interval)
        pop=2*surv(0,u)+sum(births[s-1]*surv(s,u) for s in range(1,u+1))
        pops.append(pop)
    return pops, births

if __name__=="__main__":
    pops,_=run()
    print("baseline sequence (updates, rounded):",
          [(u, round(pops[u-1])) for u in (31,51,81,101,131)])
    print("baseline exact:", [(u, round(pops[u-1],2)) for u in (31,51,81,101,130,131)])
    print("\nH2 baseline, F timing varied, parameters unchanged:")
    for fy in (0,30,50,80,100,120):
        p,_=run(fall_update=fy+1)
        print(f" F in year {fy}: stock at F {p[fy]:.1f}, stock at Seth (131 updates) {p[130]:.1f}")
    print("\nSensitivity: post-Fall interval 7, mu=0.01")
    for fy in (30,80):
        p,_=run(fall_update=fy+1, post_interval=7.0, post_mu=0.01)
        print(f" F year {fy}: at F {p[fy]:.1f}, at Seth {p[130]:.1f}")
    print("\nSensitivity components, F year 80:")
    for label,kw in [("interval7 only",dict(post_interval=7.0)),
                     ("mu0.01 only",dict(post_mu=0.01)),
                     ("interval10+mu0.01",dict(post_interval=10.0,post_mu=0.01)),
                     ("pre interval10, post5",dict(pre_interval=10.0))]:
        p,_=run(fall_update=81, **kw)
        print(f" {label}: at F {p[80]:.1f}, at Seth {p[130]:.1f}")
    print("\nPre interval10 F year30 vs 80 (post5):")
    for fy in (30,80):
        p,_=run(fall_update=fy+1, pre_interval=10.0)
        print(f" F year {fy}: at F {p[fy]:.1f}, at Seth {p[130]:.1f}")
    # Cain timeline: stock at various elapsed updates
    print("\nStock by updates:", [(u,round(pops[u-1],1)) for u in (31,51,61,81,101,121,131)])
    # slow fill check
    import math
    print("doublings 2->20bn", math.log2(20e9/2), "per", 50000/math.log2(20e9/2))
    print("growth 2->423 doublings", math.log2(423/2))
    print("slow avg pop 1000y", 2*2**(1000/1505), "10000y",2*2**(10000/1505))
