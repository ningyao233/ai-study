from dataclasses import dataclass

@dataclass
class DeliveryPlan:
    name: str
    distance: float
    weight: float
    is_feasible: bool = True

    def calc_cost(self,rate_per_km: float = 3.5, rate_per_kg: float = 2.0 ) -> float:
        return self.distance * rate_per_km+self.weight * rate_per_kg

    def is_under_budget(self,budget: float) -> bool:
        return self.calc_cost() <= budget


#
# plan_a = DeliveryPlan(name="方案A", distance=12.0, weight=8.0)
# plan_b = DeliveryPlan(name="方案B", distance=15.0, weight=12.0, is_feasible=False)

# print(f"{plan_a.name} 成本：{plan_a.calc_cost():.2f} 元")
# print(f"{plan_a.name} 预算 60 元够吗？{plan_a.is_under_budget(60.0)}")
# print(f"{plan_b.name} 成本：{plan_b.calc_cost():.2f} 元")
# print(f"{plan_b.name} 预算 60 元够吗？{plan_b.is_under_budget(60.0)}")
class PlanEvaluator:
    def __init__(self,plans: list[DeliveryPlan]) -> None:
        self.plans = plans

    def get_feasible_plans(self) -> list[DeliveryPlan]:
        return [p for p in self.plans if p.is_feasible]

    def find_best_plan(self) -> DeliveryPlan | None:
        feasible = self.get_feasible_plans()
        if not feasible:
            return None
        ranked = sorted(feasible,key=lambda p:p.calc_cost())

        return ranked[0]


if __name__ == "__main__":
    plans = [
        DeliveryPlan(name="方案A", distance=12.0, weight=8.0),
        DeliveryPlan(name="方案B", distance=10.0, weight=5.0),
        DeliveryPlan(name="方案C", distance=6.0, weight=4.0, is_feasible=False),
    ]

    evaluator = PlanEvaluator(plans)
    best = evaluator.find_best_plan()

    if best is not None:
        print(f"最优方案：{best.name}，最低成本：{best.calc_cost():.2f} 元")
    else:
        print("没有可行的配送方案")