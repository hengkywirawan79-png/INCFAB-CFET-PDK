"""Generic quasi-static bias sweep wrapper around a supplied device evaluator."""
def dc_bias_sweep(bias_values_v, evaluator):
    values=[]
    for bias in bias_values_v:
        result=evaluator(float(bias))
        if not isinstance(result,dict): raise TypeError("evaluator must return a dictionary")
        row={"bias_v":float(bias),**result}
        values.append(row)
    return values
