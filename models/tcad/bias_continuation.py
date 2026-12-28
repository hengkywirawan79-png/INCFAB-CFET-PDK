"""Adaptive source/drain/gate bias continuation with rollback on failed solves."""
def run_bias_continuation(solve_point,start_v,stop_v,initial_step_v,min_step_v,
                          max_step_v,step_growth=1.5,max_points=1000):
    if initial_step_v<=0 or min_step_v<=0 or max_step_v<initial_step_v or min_step_v>initial_step_v:
        raise ValueError("invalid continuation step bounds")
    if step_growth<=1 or max_points<1: raise ValueError("step_growth must exceed one and max_points be positive")
    direction=1.0 if stop_v>=start_v else -1.0
    value=float(start_v); step=float(initial_step_v); accepted=[]; failures=0
    for _ in range(max_points):
        if (stop_v-value)*direction<=0: return accepted,{"reached_target":True,"failures":failures}
        trial=value+direction*min(step,abs(stop_v-value))
        result=solve_point(trial,accepted[-1]["solution"] if accepted else None)
        if bool(result.get("converged",False)):
            accepted.append({"bias_v":trial,"solution":result.get("solution"),"metadata":result})
            value=trial; step=min(max_step_v,step*step_growth)
        else:
            failures+=1; step*=0.5
            if step<min_step_v: return accepted,{"reached_target":False,"failures":failures,"failure":"minimum_step_reached","last_bias_v":value}
    return accepted,{"reached_target":False,"failures":failures,"failure":"point_limit","last_bias_v":value}
