"""Parameterized selective epitaxy geometry/process bookkeeping; not a reactor simulator."""
from dataclasses import dataclass, asdict
@dataclass
class EpitaxyRecipe:
    temperature_k: float
    pressure_pa: float
    growth_rate_nm_min: float
    duration_min: float
    selectivity: float
    loading_factor: float=1.0
    def validate(self):
        if min(self.temperature_k,self.pressure_pa,self.growth_rate_nm_min,self.duration_min)<=0:
            raise ValueError("process conditions and growth rate/time must be positive")
        if not 0<=self.selectivity<=1 or self.loading_factor<=0:
            raise ValueError("selectivity must be [0,1] and loading factor positive")
    def predicted_thickness_nm(self):
        self.validate()
        return self.growth_rate_nm_min*self.duration_min*self.loading_factor
    def report(self):
        self.validate()
        return {**asdict(self),"predicted_thickness_nm":self.predicted_thickness_nm(),
                "model_status":"parameterized first-order estimate"}
