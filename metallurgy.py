"""
Metallurgical Algorithms for Steel Ingot Production
Core algorithms for charge optimization, trim adjustment, and furnace control
"""

from dataclasses import dataclass
from typing import Dict, List, Optional
from enum import Enum

# GOST 380-2005 Standard Specifications
GOST_SPECIFICATIONS = {
    "3SP": {
        "carbon": {"min": 0.14, "max": 0.22, "target": 0.18},
        "manganese": {"min": 0.40, "max": 0.65, "target": 0.525},
        "silicon": {"min": 0.15, "max": 0.30, "target": 0.225},
        "phosphorus": {"max": 0.040},
        "sulfur": {"max": 0.050},
    },
    "5SP": {
        "carbon": {"min": 0.28, "max": 0.37, "target": 0.325},
        "manganese": {"min": 0.50, "max": 0.80, "target": 0.65},
        "silicon": {"min": 0.15, "max": 0.30, "target": 0.225},
        "phosphorus": {"max": 0.040},
        "sulfur": {"max": 0.050},
    },
}

# Ferroalloy Compositions
FERROALLOY_COMPOSITIONS = {
    "FeMn": {"manganese": 78, "carbon": 0.5, "silicon": 0.2},
    "FeSi": {"silicon": 75, "manganese": 2, "carbon": 0.1},
    "graphite": {"carbon": 99, "manganese": 0, "silicon": 0},
    "coke": {"carbon": 85, "manganese": 0, "silicon": 0},
}

# Default Yield Factors
DEFAULT_YIELD_FACTORS = {
    "FeMn": {"manganese": 0.85, "carbon": 0.60},
    "FeSi": {"silicon": 0.80, "manganese": 0.40},
    "graphite": {"carbon": 0.75},
    "coke": {"carbon": 0.70},
}


@dataclass
class ChargeOptimizationResult:
    """Result of charge optimization calculation"""
    scrap_percentage: float
    dri_percentage: float
    scrap_mass: float
    dri_mass: float
    initial_composition: Dict[str, float]
    estimated_ferroalloy_addition: Dict[str, int]
    estimated_cost: int
    cost_savings: int


def optimize_charge(
    grade: str,
    target_tonnage: float,
    scrap_composition: Dict[str, float],
    dri_composition: Dict[str, float],
    scrap_cost: float,
    dri_cost: float,
    ferroalloy_cost: float,
) -> ChargeOptimizationResult:
    """
    Optimize charge composition to minimize ferroalloy additions and cost
    
    Args:
        grade: Steel grade ("3SP" or "5SP")
        target_tonnage: Target production tonnage
        scrap_composition: Current scrap composition {C, Mn, Si}
        dri_composition: DRI composition {C, Mn, Si}
        scrap_cost: Cost per ton of scrap
        dri_cost: Cost per ton of DRI
        ferroalloy_cost: Cost per kg of ferroalloy
    
    Returns:
        ChargeOptimizationResult with optimal charge composition
    """
    spec = GOST_SPECIFICATIONS[grade]
    target_c = spec["carbon"]["target"]
    target_mn = spec["manganese"]["target"]
    target_si = spec["silicon"]["target"]

    best_scrap_percentage = 50
    best_cost = float("inf")

    # Test different scrap/DRI ratios
    for scrap_pct in range(0, 101, 5):
        dri_pct = 100 - scrap_pct

        # Calculate initial composition
        avg_c = (scrap_composition["carbon"] * scrap_pct + dri_composition["carbon"] * dri_pct) / 100
        avg_mn = (scrap_composition["manganese"] * scrap_pct + dri_composition["manganese"] * dri_pct) / 100
        avg_si = (scrap_composition["silicon"] * scrap_pct + dri_composition["silicon"] * dri_pct) / 100

        # Calculate ferroalloy additions needed
        delta_c = target_c - avg_c
        delta_mn = target_mn - avg_mn
        delta_si = target_si - avg_si

        # Determine ferroalloy additions
        fe_mn_needed = 0
        fe_si_needed = 0
        graphite_needed = 0

        if delta_mn > 0:
            fe_mn_needed = (delta_mn * target_tonnage * 1000) / (
                FERROALLOY_COMPOSITIONS["FeMn"]["manganese"] / 100 * DEFAULT_YIELD_FACTORS["FeMn"]["manganese"]
            )

        if delta_si > 0:
            fe_si_needed = (delta_si * target_tonnage * 1000) / (
                FERROALLOY_COMPOSITIONS["FeSi"]["silicon"] / 100 * DEFAULT_YIELD_FACTORS["FeSi"]["silicon"]
            )

        if delta_c > 0:
            graphite_needed = (delta_c * target_tonnage * 1000) / (
                FERROALLOY_COMPOSITIONS["graphite"]["carbon"] / 100 * DEFAULT_YIELD_FACTORS["graphite"]["carbon"]
            )

        # Calculate total cost
        scrap_mass = (target_tonnage * scrap_pct) / 100
        dri_mass = (target_tonnage * dri_pct) / 100
        material_cost = scrap_mass * scrap_cost + dri_mass * dri_cost
        ferroalloy_cost_total = (fe_mn_needed + fe_si_needed + graphite_needed) * ferroalloy_cost
        total_cost = material_cost + ferroalloy_cost_total

        if total_cost < best_cost:
            best_cost = total_cost
            best_scrap_percentage = scrap_pct

    # Calculate final result
    dri_percentage = 100 - best_scrap_percentage
    scrap_mass = (target_tonnage * best_scrap_percentage) / 100
    dri_mass = (target_tonnage * dri_percentage) / 100

    avg_c = (scrap_composition["carbon"] * best_scrap_percentage + dri_composition["carbon"] * dri_percentage) / 100
    avg_mn = (scrap_composition["manganese"] * best_scrap_percentage + dri_composition["manganese"] * dri_percentage) / 100
    avg_si = (scrap_composition["silicon"] * best_scrap_percentage + dri_composition["silicon"] * dri_percentage) / 100

    delta_c = target_c - avg_c
    delta_mn = target_mn - avg_mn
    delta_si = target_si - avg_si

    fe_mn_needed = 0
    fe_si_needed = 0
    graphite_needed = 0

    if delta_mn > 0:
        fe_mn_needed = (delta_mn * target_tonnage * 1000) / (
            FERROALLOY_COMPOSITIONS["FeMn"]["manganese"] / 100 * DEFAULT_YIELD_FACTORS["FeMn"]["manganese"]
        )

    if delta_si > 0:
        fe_si_needed = (delta_si * target_tonnage * 1000) / (
            FERROALLOY_COMPOSITIONS["FeSi"]["silicon"] / 100 * DEFAULT_YIELD_FACTORS["FeSi"]["silicon"]
        )

    if delta_c > 0:
        graphite_needed = (delta_c * target_tonnage * 1000) / (
            FERROALLOY_COMPOSITIONS["graphite"]["carbon"] / 100 * DEFAULT_YIELD_FACTORS["graphite"]["carbon"]
        )

    estimated_cost = scrap_mass * scrap_cost + dri_mass * dri_cost + (fe_mn_needed + fe_si_needed + graphite_needed) * ferroalloy_cost
    standard_cost = target_tonnage * 0.7 * scrap_cost + target_tonnage * 0.3 * dri_cost + 50 * ferroalloy_cost

    return ChargeOptimizationResult(
        scrap_percentage=best_scrap_percentage,
        dri_percentage=dri_percentage,
        scrap_mass=scrap_mass,
        dri_mass=dri_mass,
        initial_composition={"carbon": avg_c, "manganese": avg_mn, "silicon": avg_si},
        estimated_ferroalloy_addition={
            "FeMn": int(fe_mn_needed),
            "FeSi": int(fe_si_needed),
            "graphite": int(graphite_needed),
        },
        estimated_cost=int(estimated_cost),
        cost_savings=int(standard_cost - estimated_cost),
    )


@dataclass
class TrimAdjustmentRecommendation:
    """Trim adjustment recommendation"""
    addition_type: str
    quantity: int
    target_element: str
    expected_recovery: float
    reason: str


@dataclass
class TrimAdjustmentResult:
    """Result of trim adjustment calculation"""
    recommendations: List[TrimAdjustmentRecommendation]
    furnace_frequency: int
    furnace_power: int
    mixing_duration: int
    expected_time_to_target: int
    next_analysis_time: int
    confidence: float


def calculate_trim_adjustment(
    grade: str,
    current_analysis: Dict[str, Optional[float]],
    furnace_temperature: float,
    total_melt_mass: float,
    yield_factors: Optional[Dict[str, Dict[str, float]]] = None,
) -> TrimAdjustmentResult:
    """
    Calculate trim adjustment recommendations
    
    Args:
        grade: Steel grade ("3SP" or "5SP")
        current_analysis: Current chemical analysis {C, Mn, Si, P, S}
        furnace_temperature: Current furnace temperature in Celsius
        total_melt_mass: Total melt mass in tons
        yield_factors: Custom yield factors (optional)
    
    Returns:
        TrimAdjustmentResult with recommendations and furnace control parameters
    """
    spec = GOST_SPECIFICATIONS[grade]
    user_yield_factors = yield_factors or DEFAULT_YIELD_FACTORS

    recommendations: List[TrimAdjustmentRecommendation] = []

    # Manganese adjustment
    if current_analysis.get("manganese") is not None:
        delta_mn = spec["manganese"]["target"] - current_analysis["manganese"]
        if abs(delta_mn) > 0.02:
            yield_mn = user_yield_factors.get("FeMn", {}).get("manganese", DEFAULT_YIELD_FACTORS["FeMn"]["manganese"])
            fe_mn_needed = (delta_mn * total_melt_mass * 1000) / (
                FERROALLOY_COMPOSITIONS["FeMn"]["manganese"] / 100 * yield_mn
            )

            if fe_mn_needed > 0:
                recommendations.append(
                    TrimAdjustmentRecommendation(
                        addition_type="FeMn",
                        quantity=int(fe_mn_needed),
                        target_element="Mn",
                        expected_recovery=yield_mn * 100,
                        reason=f"Manganese below target ({current_analysis['manganese']:.2f}% vs {spec['manganese']['target']:.2f}%)",
                    )
                )

    # Silicon adjustment
    if current_analysis.get("silicon") is not None:
        delta_si = spec["silicon"]["target"] - current_analysis["silicon"]
        if abs(delta_si) > 0.02:
            yield_si = user_yield_factors.get("FeSi", {}).get("silicon", DEFAULT_YIELD_FACTORS["FeSi"]["silicon"])
            fe_si_needed = (delta_si * total_melt_mass * 1000) / (
                FERROALLOY_COMPOSITIONS["FeSi"]["silicon"] / 100 * yield_si
            )

            if fe_si_needed > 0:
                recommendations.append(
                    TrimAdjustmentRecommendation(
                        addition_type="FeSi",
                        quantity=int(fe_si_needed),
                        target_element="Si",
                        expected_recovery=yield_si * 100,
                        reason=f"Silicon below target ({current_analysis['silicon']:.2f}% vs {spec['silicon']['target']:.2f}%)",
                    )
                )

    # Carbon adjustment
    if current_analysis.get("carbon") is not None:
        delta_c = spec["carbon"]["target"] - current_analysis["carbon"]
        if abs(delta_c) > 0.02:
            yield_c = user_yield_factors.get("graphite", {}).get("carbon", DEFAULT_YIELD_FACTORS["graphite"]["carbon"])
            graphite_needed = (delta_c * total_melt_mass * 1000) / (
                FERROALLOY_COMPOSITIONS["graphite"]["carbon"] / 100 * yield_c
            )

            if graphite_needed > 0:
                recommendations.append(
                    TrimAdjustmentRecommendation(
                        addition_type="graphite",
                        quantity=int(graphite_needed),
                        target_element="C",
                        expected_recovery=yield_c * 100,
                        reason=f"Carbon below target ({current_analysis['carbon']:.2f}% vs {spec['carbon']['target']:.2f}%)",
                    )
                )

    # Furnace control recommendations
    furnace_frequency = 950
    furnace_power = 75
    mixing_duration = 4
    expected_time_to_target = 6

    # Adjust based on temperature
    if furnace_temperature > 1640:
        furnace_power = 50
    elif furnace_temperature < 1580:
        furnace_power = 85

    if not recommendations:
        recommendations.append(
            TrimAdjustmentRecommendation(
                addition_type="none",
                quantity=0,
                target_element="All",
                expected_recovery=100,
                reason="Composition within specification - no additions needed",
            )
        )

    return TrimAdjustmentResult(
        recommendations=recommendations,
        furnace_frequency=furnace_frequency,
        furnace_power=furnace_power,
        mixing_duration=mixing_duration,
        expected_time_to_target=expected_time_to_target,
        next_analysis_time=5,
        confidence=85,
    )


@dataclass
class Alert:
    """Alert object"""
    type: str
    severity: str
    message: str
    threshold: str
    current_value: str
    recommended_action: str


def generate_alerts(
    grade: str,
    current_analysis: Dict[str, Optional[float]],
    furnace_temperature: Optional[float] = None,
    furnace_frequency: Optional[float] = None,
    furnace_power: Optional[float] = None,
) -> List[Alert]:
    """
    Generate alerts based on current conditions
    
    Args:
        grade: Steel grade
        current_analysis: Current chemical analysis
        furnace_temperature: Current furnace temperature
        furnace_frequency: Current furnace frequency
        furnace_power: Current furnace power
    
    Returns:
        List of Alert objects
    """
    alerts: List[Alert] = []
    spec = GOST_SPECIFICATIONS[grade]

    # Phosphorus check
    if current_analysis.get("phosphorus") is not None and current_analysis["phosphorus"] > 0.038:
        severity = "critical" if current_analysis["phosphorus"] > 0.040 else "warning"
        alerts.append(
            Alert(
                type="P_S_contamination",
                severity=severity,
                message=f"Phosphorus level critically high ({current_analysis['phosphorus']:.3f}%)",
                threshold="P ≤ 0.040%",
                current_value=f"{current_analysis['phosphorus']:.3f}%",
                recommended_action="STOP: Review charge materials immediately. Avoid adding scrap with high P content.",
            )
        )

    # Sulfur check
    if current_analysis.get("sulfur") is not None and current_analysis["sulfur"] > 0.045:
        severity = "critical" if current_analysis["sulfur"] > 0.050 else "warning"
        alerts.append(
            Alert(
                type="P_S_contamination",
                severity=severity,
                message=f"Sulfur level critically high ({current_analysis['sulfur']:.3f}%)",
                threshold="S ≤ 0.050%",
                current_value=f"{current_analysis['sulfur']:.3f}%",
                recommended_action="STOP: Verify raw material quality. Consider desulfurization treatment.",
            )
        )

    # Temperature check
    if furnace_temperature is not None and furnace_temperature > 1640:
        severity = "critical" if furnace_temperature > 1680 else "warning"
        alerts.append(
            Alert(
                type="temperature_excursion",
                severity=severity,
                message=f"Furnace temperature exceeds safe limit ({furnace_temperature}°C)",
                threshold="T ≤ 1640°C",
                current_value=f"{furnace_temperature}°C",
                recommended_action="Reduce power to 50% immediately to prevent refractory damage.",
            )
        )

    # Off-grade prediction
    if (
        current_analysis.get("carbon") is not None
        and current_analysis.get("manganese") is not None
    ):
        within_carbon = spec["carbon"]["min"] <= current_analysis["carbon"] <= spec["carbon"]["max"]
        within_manganese = spec["manganese"]["min"] <= current_analysis["manganese"] <= spec["manganese"]["max"]

        if not within_carbon or not within_manganese:
            predicted_grade = "3SP" if current_analysis["carbon"] < 0.25 else "5SP"
            if predicted_grade != grade:
                alerts.append(
                    Alert(
                        type="off_grade_prediction",
                        severity="warning",
                        message=f"Predicted final grade: {predicted_grade} (target: {grade})",
                        threshold=f"C: {spec['carbon']['min']}-{spec['carbon']['max']}%, Mn: {spec['manganese']['min']}-{spec['manganese']['max']}%",
                        current_value=f"C: {current_analysis['carbon']:.2f}%, Mn: {current_analysis['manganese']:.2f}%",
                        recommended_action=f"Adjust trim strategy or consider changing target grade to {predicted_grade}.",
                    )
                )

    return alerts

