"""Inner-spacer deposition and etch-back process window estimator."""
def spacer_dimensions(deposited_nm, etchback_nm, lateral_loss_nm=0.0, min_width_nm=0.0):
    if min(deposited_nm,etchback_nm,lateral_loss_nm,min_width_nm)<0:
        raise ValueError("dimensions/losses must be nonnegative")
    residual=deposited_nm-etchback_nm-lateral_loss_nm
    return {"residual_spacer_nm":max(0.0,residual),
            "meets_minimum":residual>=min_width_nm,
            "overetch_nm":max(0.0,-residual)}
