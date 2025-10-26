"""
Advanced LLM Analysis Module
Deep analysis and insights using Deepseek LLM
"""

import json
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from datetime import datetime
import os
from dotenv import load_dotenv
import requests

load_dotenv()


@dataclass
class ComprehensiveAnalysis:
    """Comprehensive analysis result"""
    summary: str
    technical_analysis: str
    recommendations: List[str]
    risk_assessment: str
    optimization_opportunities: List[str]
    predictive_insights: str
    confidence_score: float
    detailed_report: Dict[str, Any]


class AdvancedLLMAnalyzer:
    """Advanced analysis using Deepseek LLM"""

    def __init__(self, api_key: Optional[str] = None, api_url: Optional[str] = None):
        """Initialize Advanced LLM Analyzer"""
        self.api_key = api_key or os.getenv("DEEPSEEK_API_KEY")
        self.api_url = api_url or os.getenv("DEEPSEEK_API_URL", "https://api.deepseek.com/v1")
        
        if not self.api_key:
            raise ValueError("DEEPSEEK_API_KEY not provided")
        
        self.model = "deepseek-chat"
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

    def comprehensive_session_analysis(
        self,
        session_data: Dict[str, Any],
        historical_data: Optional[List[Dict[str, Any]]] = None,
        industry_benchmarks: Optional[Dict[str, Any]] = None,
    ) -> ComprehensiveAnalysis:
        """
        Perform comprehensive analysis of melting session
        
        Args:
            session_data: Current session data
            historical_data: Previous sessions for comparison
            industry_benchmarks: Industry standards and benchmarks
        
        Returns:
            ComprehensiveAnalysis with detailed insights
        """
        
        # Build comprehensive prompt
        prompt = self._build_comprehensive_prompt(
            session_data=session_data,
            historical_data=historical_data,
            industry_benchmarks=industry_benchmarks,
        )

        # Call LLM
        response = self._call_deepseek(prompt)

        # Parse response
        analysis = self._parse_comprehensive_response(response)

        return analysis

    def quality_prediction_analysis(
        self,
        current_analysis: Dict[str, float],
        planned_additions: Dict[str, int],
        furnace_conditions: Dict[str, float],
        historical_success_rate: Optional[float] = None,
    ) -> Dict[str, Any]:
        """
        Predict final quality and success probability
        
        Args:
            current_analysis: Current chemical analysis
            planned_additions: Planned ferroalloy additions
            furnace_conditions: Current furnace conditions
            historical_success_rate: Historical success rate
        
        Returns:
            Quality prediction analysis
        """
        
        prompt = f"""
You are an expert in steel metallurgy and quality prediction.

Quality Prediction Analysis:
Current Analysis: {json.dumps(current_analysis, indent=2)}
Planned Additions: {json.dumps(planned_additions, indent=2)}
Furnace Conditions: {json.dumps(furnace_conditions, indent=2)}
Historical Success Rate: {historical_success_rate or 'Unknown'}%

Provide detailed analysis including:
1. Predicted final composition
2. Probability of meeting GOST 380-2005 specifications
3. Risk factors and mitigation strategies
4. Expected quality level (A, B, C)
5. Confidence level (0-100%)
6. Recommended actions to improve quality

Format response as JSON with keys: predicted_composition, success_probability, quality_level, risk_factors, mitigation_strategies, confidence, recommendations
"""
        
        response = self._call_deepseek(prompt)
        return self._parse_json_response(response)

    def cost_benefit_analysis(
        self,
        optimization_scenarios: List[Dict[str, Any]],
        current_costs: Dict[str, float],
    ) -> Dict[str, Any]:
        """
        Analyze cost-benefit of different optimization scenarios
        
        Args:
            optimization_scenarios: Different optimization options
            current_costs: Current cost structure
        
        Returns:
            Cost-benefit analysis
        """
        
        prompt = f"""
You are an expert in steel production cost optimization.

Cost-Benefit Analysis:
Optimization Scenarios: {json.dumps(optimization_scenarios, indent=2)}
Current Costs: {json.dumps(current_costs, indent=2)}

Analyze each scenario and provide:
1. Total cost comparison
2. ROI calculation
3. Payback period
4. Risk assessment
5. Best scenario recommendation
6. Implementation timeline

Format response as JSON with keys: scenario_analysis, cost_comparison, roi, best_option, implementation_plan, risks
"""
        
        response = self._call_deepseek(prompt)
        return self._parse_json_response(response)

    def process_optimization_analysis(
        self,
        current_process: Dict[str, Any],
        operational_constraints: Dict[str, Any],
        performance_targets: Dict[str, float],
    ) -> Dict[str, Any]:
        """
        Analyze process optimization opportunities
        
        Args:
            current_process: Current process parameters
            operational_constraints: Constraints and limitations
            performance_targets: Target performance metrics
        
        Returns:
            Process optimization analysis
        """
        
        prompt = f"""
You are an expert in steel production process optimization.

Process Optimization Analysis:
Current Process: {json.dumps(current_process, indent=2)}
Operational Constraints: {json.dumps(operational_constraints, indent=2)}
Performance Targets: {json.dumps(performance_targets, indent=2)}

Provide detailed analysis including:
1. Current process efficiency assessment
2. Bottleneck identification
3. Optimization opportunities
4. Implementation steps
5. Expected improvements
6. Timeline and resources needed
7. Risk mitigation strategies

Format response as JSON with keys: efficiency_assessment, bottlenecks, opportunities, implementation_plan, expected_improvements, timeline, risks
"""
        
        response = self._call_deepseek(prompt)
        return self._parse_json_response(response)

    def comparative_analysis(
        self,
        session_a: Dict[str, Any],
        session_b: Dict[str, Any],
        metrics: List[str],
    ) -> Dict[str, Any]:
        """
        Compare two melting sessions
        
        Args:
            session_a: First session data
            session_b: Second session data
            metrics: Metrics to compare
        
        Returns:
            Comparative analysis
        """
        
        prompt = f"""
You are an expert in steel production analysis.

Comparative Session Analysis:
Session A: {json.dumps(session_a, indent=2)}
Session B: {json.dumps(session_b, indent=2)}
Metrics to Compare: {json.dumps(metrics, indent=2)}

Provide detailed comparison including:
1. Performance metrics comparison
2. Efficiency differences
3. Quality differences
4. Cost differences
5. Process differences
6. Lessons learned
7. Best practices from better session

Format response as JSON with keys: metrics_comparison, efficiency_analysis, quality_analysis, cost_analysis, process_differences, lessons_learned, best_practices
"""
        
        response = self._call_deepseek(prompt)
        return self._parse_json_response(response)

    def trend_analysis(
        self,
        historical_sessions: List[Dict[str, Any]],
        analysis_period: str = "monthly",
    ) -> Dict[str, Any]:
        """
        Analyze trends in historical data
        
        Args:
            historical_sessions: List of historical sessions
            analysis_period: Analysis period (daily, weekly, monthly)
        
        Returns:
            Trend analysis
        """
        
        prompt = f"""
You are an expert in data analysis and trend prediction.

Trend Analysis:
Historical Sessions: {json.dumps(historical_sessions[:10], indent=2)}  # Last 10 sessions
Analysis Period: {analysis_period}

Provide detailed trend analysis including:
1. Key performance trends
2. Quality trends
3. Cost trends
4. Process efficiency trends
5. Seasonal patterns (if applicable)
6. Anomalies and outliers
7. Predictions for next period
8. Recommendations based on trends

Format response as JSON with keys: performance_trends, quality_trends, cost_trends, efficiency_trends, patterns, anomalies, predictions, recommendations
"""
        
        response = self._call_deepseek(prompt)
        return self._parse_json_response(response)

    def problem_diagnosis_deep(
        self,
        symptoms: List[str],
        recent_data: Dict[str, Any],
        historical_context: Optional[List[Dict[str, Any]]] = None,
    ) -> Dict[str, Any]:
        """
        Deep problem diagnosis using historical context
        
        Args:
            symptoms: Observed symptoms
            recent_data: Recent operational data
            historical_context: Historical similar cases
        
        Returns:
            Deep diagnosis analysis
        """
        
        prompt = f"""
You are an expert in steel production troubleshooting and diagnostics.

Problem Diagnosis Analysis:
Symptoms: {json.dumps(symptoms, indent=2)}
Recent Data: {json.dumps(recent_data, indent=2)}
Historical Similar Cases: {json.dumps(historical_context or [], indent=2)}

Provide comprehensive diagnosis including:
1. Root cause analysis
2. Contributing factors
3. Probability of each cause
4. Immediate corrective actions
5. Long-term preventive measures
6. Similar historical cases and their solutions
7. Risk assessment
8. Timeline for resolution

Format response as JSON with keys: root_causes, contributing_factors, probabilities, immediate_actions, preventive_measures, historical_cases, risk_assessment, timeline
"""
        
        response = self._call_deepseek(prompt)
        return self._parse_json_response(response)

    # =========================================================================
    # Private Helper Methods
    # =========================================================================

    def _build_comprehensive_prompt(
        self,
        session_data: Dict[str, Any],
        historical_data: Optional[List[Dict[str, Any]]],
        industry_benchmarks: Optional[Dict[str, Any]],
    ) -> str:
        """Build comprehensive analysis prompt"""
        
        return f"""
You are an expert metallurgist and AI analyst for steel ingot production.

COMPREHENSIVE MELTING SESSION ANALYSIS

Current Session Data:
{json.dumps(session_data, indent=2)}

Historical Context (Last 5 Sessions):
{json.dumps(historical_data[:5] if historical_data else [], indent=2)}

Industry Benchmarks:
{json.dumps(industry_benchmarks or {}, indent=2)}

Provide comprehensive analysis covering:

1. TECHNICAL ANALYSIS
   - Current composition status vs GOST 380-2005
   - Element distribution and balance
   - Furnace condition assessment
   - Process efficiency evaluation

2. QUALITY ASSESSMENT
   - Predicted final quality
   - Risk factors for off-grade production
   - Quality improvement opportunities

3. COST ANALYSIS
   - Current cost efficiency
   - Ferroalloy usage optimization
   - Cost reduction opportunities

4. PROCESS OPTIMIZATION
   - Process bottlenecks
   - Efficiency improvement opportunities
   - Time optimization

5. PREDICTIVE INSIGHTS
   - Trend analysis
   - Future performance prediction
   - Seasonal patterns (if applicable)

6. RISK ASSESSMENT
   - Critical risk factors
   - Probability assessment
   - Mitigation strategies

7. STRATEGIC RECOMMENDATIONS
   - Immediate actions
   - Short-term improvements
   - Long-term optimization

Format your response as JSON with keys:
{{
  "summary": "Executive summary",
  "technical_analysis": "Detailed technical analysis",
  "recommendations": ["rec1", "rec2", ...],
  "risk_assessment": "Risk analysis",
  "optimization_opportunities": ["opp1", "opp2", ...],
  "predictive_insights": "Future predictions",
  "confidence_score": 85,
  "detailed_report": {{...}}
}}
"""

    def _call_deepseek(self, prompt: str) -> Dict[str, Any]:
        """Call Deepseek API"""
        try:
            payload = {
                "model": self.model,
                "messages": [
                    {
                        "role": "system",
                        "content": "You are an expert AI analyst for steel production. Provide detailed, technical, and actionable analysis. Always respond in valid JSON format.",
                    },
                    {
                        "role": "user",
                        "content": prompt,
                    },
                ],
                "temperature": 0.7,
                "max_tokens": 4000,
            }

            response = requests.post(
                f"{self.api_url}/chat/completions",
                headers=self.headers,
                json=payload,
                timeout=60,
            )

            response.raise_for_status()
            return response.json()

        except requests.exceptions.RequestException as e:
            raise RuntimeError(f"Failed to call Deepseek API: {str(e)}")

    def _parse_comprehensive_response(self, response: Dict[str, Any]) -> ComprehensiveAnalysis:
        """Parse comprehensive analysis response"""
        try:
            content = response["choices"][0]["message"]["content"]
            
            # Extract JSON
            import re
            json_match = re.search(r'\{.*\}', content, re.DOTALL)
            if json_match:
                parsed = json.loads(json_match.group())
            else:
                parsed = {"content": content}

            return ComprehensiveAnalysis(
                summary=parsed.get("summary", ""),
                technical_analysis=parsed.get("technical_analysis", ""),
                recommendations=parsed.get("recommendations", []),
                risk_assessment=parsed.get("risk_assessment", ""),
                optimization_opportunities=parsed.get("optimization_opportunities", []),
                predictive_insights=parsed.get("predictive_insights", ""),
                confidence_score=float(parsed.get("confidence_score", 75)),
                detailed_report=parsed.get("detailed_report", {}),
            )

        except Exception as e:
            raise RuntimeError(f"Failed to parse response: {str(e)}")

    def _parse_json_response(self, response: Dict[str, Any]) -> Dict[str, Any]:
        """Parse JSON response"""
        try:
            content = response["choices"][0]["message"]["content"]
            
            import re
            json_match = re.search(r'\{.*\}', content, re.DOTALL)
            if json_match:
                return json.loads(json_match.group())
            else:
                return {"content": content}

        except Exception as e:
            raise RuntimeError(f"Failed to parse response: {str(e)}")

