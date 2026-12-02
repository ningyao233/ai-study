from day07_models import DeliveryPlan


def find_best_plan(plans: list[DeliveryPlan]) -> DeliveryPlan | None:
    """从方案列表中筛出可行方案，返回成本最低的那一个"""
    feasible = [p for p in plans if p.is_feasible]
    return min(feasible, key=lambda p: p.calc_cost()) if feasible else None


def build_report(valid_plans: list[DeliveryPlan], skipped_count: int) -> dict:
    """根据清洗后的合法方案列表，组装统计报告字典"""
    feasible = [p for p in valid_plans if p.is_feasible]
    best = find_best_plan(valid_plans)

    return {
        "valid_count": len(valid_plans),
        "skipped_count": skipped_count,
        "feasible_count": len(feasible),
        "best_plan": best.name if best else None,
        "best_cost": round(best.calc_cost(), 2) if best else None,
    }