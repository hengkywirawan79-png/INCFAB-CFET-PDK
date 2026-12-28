"""Combine geometric checks into a machine-readable research report."""
def build_report(cell_name,checks,metrics=None,metadata=None):
    normalized=[]
    for name,result in checks.items():
        passed=bool(result.get("passed",result.get("pass",False)))
        normalized.append({"check":name,"passed":passed,"details":result})
    failures=[x["check"] for x in normalized if not x["passed"]]
    return {"report_schema":"INCFAB_PHYSICAL_LAYOUT_REPORT_1","cell":cell_name,
      "overall_geometry_pass":not failures,"check_count":len(normalized),
      "failed_checks":failures,"checks":normalized,"metrics":metrics or {},
      "metadata":metadata or {},"qualification":"research_only"}
