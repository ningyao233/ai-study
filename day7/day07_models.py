from dataclasses import dataclass


@dataclass
class DeliveryPlan:
    name: str
    distance: float
    weight: float
    is_feasible: bool

    def calc_cost(self) -> float:
        return self.distance * 3.5 + self.weight * 2.0