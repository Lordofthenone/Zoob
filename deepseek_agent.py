"""
Deepseek LLM Integration for Steel AI Agent
Uses Deepseek as the decision-making core for intelligent recommendations
"""

import os
import json
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
import requests
from dotenv import load_dotenv

load_dotenv()


@dataclass
class LLMResponse:
    """Response from LLM"""
    content: str
    reasoning: str
    recommendations: List[str]
    confidence: float
    raw_response: Dict[str, Any]


class DeepseekAgent:
    """
    Deepseek-based AI Agent for steel production decision-making
    """

    def __init__(self, api_key: Optional[str] = None, api_url: Optional[str] = None):
        """
        Initialize Deepseek Agent
        
        Args:
            api_key: Deepseek API key (defaults to DEEPSEEK_API_KEY env var)
            api_url: Deepseek API URL (defaults to DEEPSEEK_API_URL env var)
        """
        self.api_key = api_key or os.getenv("DEEPSEEK_API_KEY")
        self.api_url = api_url or os.getenv("DEEPSEEK_API_URL", "https://api.deepseek.com/v1")
        
        if not self.api_key:
            raise ValueError("DEEPSEEK_API_KEY not provided and not found in environment variables")
        
        self.model = "deepseek-chat"
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

    def analyze_melting_session(
        self,
        grade: str,
        target_tonnage: float,
        current_analysis: Dict[str, Optional[float]],
        furnace_temperature: float,
        furnace_frequency: float,
        furnace_power: float,
        previous_sessions: Optional[List[Dict[str, Any]]] = None,
    ) -> LLMResponse:
        """
        Analyze current melting session and provide AI-driven recommendations
        
        Args:
            grade: Steel grade (3SP or 5SP)
            target_tonnage: Target production tonnage
            current_analysis: Current chemical analysis
            furnace_temperature: Current furnace temperature
            furnace_frequency: Current furnace frequency
            furnace_power: Current furnace power percentage
            previous_sessions: Historical session data for context
        
        Returns:
            LLMResponse with AI analysis and recommendations
        """
        
        # Build context from current state
        context = self._build_analysis_context(
            grade=grade,
            target_tonnage=target_tonnage,
            current_analysis=current_analysis,
            furnace_temperature=furnace_temperature,
            furnace_frequency=furnace_frequency,
            furnace_power=furnace_power,
            previous_sessions=previous_sessions,
        )

        # Create prompt for Deepseek
        prompt = self._create_analysis_prompt(context)

        # Call Deepseek API
        response = self._call_deepseek(prompt)

        # Parse response
        parsed = self._parse_response(response)

        return parsed

    def optimize_charge_composition(
        self,
        grade: str,
        target_tonnage: float,
        available_materials: Dict[str, Dict[str, float]],
        cost_constraints: Dict[str, float],
        historical_data: Optional[List[Dict[str, Any]]] = None,
    ) -> LLMResponse:
        """
        Use AI to optimize charge composition
        
        Args:
            grade: Steel grade
            target_tonnage: Target tonnage
            available_materials: Available materials and their compositions
            cost_constraints: Cost constraints for materials
            historical_data: Historical data for pattern learning
        
        Returns:
            LLMResponse with optimization recommendations
        """
        
        context = {
            "grade": grade,
            "target_tonnage": target_tonnage,
            "available_materials": available_materials,
            "cost_constraints": cost_constraints,
            "historical_data": historical_data or [],
        }

        prompt = self._create_optimization_prompt(context)
        response = self._call_deepseek(prompt)
        parsed = self._parse_response(response)

        return parsed

    def predict_final_composition(
        self,
        grade: str,
        current_analysis: Dict[str, Optional[float]],
        planned_additions: Dict[str, int],
        furnace_conditions: Dict[str, float],
    ) -> LLMResponse:
        """
        Predict final composition after planned additions
        
        Args:
            grade: Steel grade
            current_analysis: Current chemical analysis
            planned_additions: Planned ferroalloy additions
            furnace_conditions: Current furnace conditions
        
        Returns:
            LLMResponse with prediction and confidence level
        """
        
        context = {
            "grade": grade,
            "current_analysis": current_analysis,
            "planned_additions": planned_additions,
            "furnace_conditions": furnace_conditions,
        }

        prompt = self._create_prediction_prompt(context)
        response = self._call_deepseek(prompt)
        parsed = self._parse_response(response)

        return parsed

    def diagnose_issues(
        self,
        grade: str,
        current_analysis: Dict[str, Optional[float]],
        furnace_parameters: Dict[str, float],
        alerts: List[Dict[str, str]],
        historical_context: Optional[List[Dict[str, Any]]] = None,
    ) -> LLMResponse:
        """
        Diagnose issues and provide corrective actions
        
        Args:
            grade: Steel grade
            current_analysis: Current chemical analysis
            furnace_parameters: Current furnace parameters
            alerts: Current alerts
            historical_context: Historical data for pattern analysis
        
        Returns:
            LLMResponse with diagnosis and corrective actions
        """
        
        context = {
            "grade": grade,
            "current_analysis": current_analysis,
            "furnace_parameters": furnace_parameters,
            "alerts": alerts,
            "historical_context": historical_context or [],
        }

        prompt = self._create_diagnosis_prompt(context)
        response = self._call_deepseek(prompt)
        parsed = self._parse_response(response)

        return parsed

    # =========================================================================
    # Private Helper Methods
    # =========================================================================

    def _build_analysis_context(
        self,
        grade: str,
        target_tonnage: float,
        current_analysis: Dict[str, Optional[float]],
        furnace_temperature: float,
        furnace_frequency: float,
        furnace_power: float,
        previous_sessions: Optional[List[Dict[str, Any]]] = None,
    ) -> Dict[str, Any]:
        """Build context for analysis"""
        return {
            "grade": grade,
            "target_tonnage": target_tonnage,
            "current_analysis": current_analysis,
            "furnace_temperature": furnace_temperature,
            "furnace_frequency": furnace_frequency,
            "furnace_power": furnace_power,
            "previous_sessions": previous_sessions or [],
        }

    def _create_analysis_prompt(self, context: Dict[str, Any]) -> str:
        """Create prompt for session analysis"""
        return f"""
You are an expert metallurgist and AI agent for steel ingot production optimization.

Current Melting Session Analysis:
- Grade: {context['grade']}
- Target Tonnage: {context['target_tonnage']} tons
- Current Analysis: C={context['current_analysis'].get('carbon', 'N/A')}%, Mn={context['current_analysis'].get('manganese', 'N/A')}%, Si={context['current_analysis'].get('silicon', 'N/A')}%
- Furnace Temperature: {context['furnace_temperature']}°C
- Furnace Frequency: {context['furnace_frequency']} Hz
- Furnace Power: {context['furnace_power']}%

GOST 380-2005 Specifications for {context['grade']}:
- Carbon: 0.14-0.22% (3SP) or 0.28-0.37% (5SP)
- Manganese: 0.40-0.65% (3SP) or 0.50-0.80% (5SP)
- Silicon: 0.15-0.30%
- Phosphorus: Max 0.040%
- Sulfur: Max 0.050%

Based on the current state and GOST specifications, provide:
1. Analysis of current composition status
2. Specific recommendations for trim adjustments
3. Furnace control parameters
4. Expected time to reach target composition
5. Confidence level (0-100%)

Format your response as JSON with keys: analysis, recommendations, furnace_control, eta_minutes, confidence
"""

    def _create_optimization_prompt(self, context: Dict[str, Any]) -> str:
        """Create prompt for charge optimization"""
        return f"""
You are an expert in steel production cost optimization.

Charge Optimization Task:
- Grade: {context['grade']}
- Target Tonnage: {context['target_tonnage']} tons
- Available Materials: {json.dumps(context['available_materials'], indent=2)}
- Cost Constraints: {json.dumps(context['cost_constraints'], indent=2)}

Provide optimal charge composition that:
1. Minimizes ferroalloy additions
2. Reduces total production cost
3. Ensures GOST 380-2005 compliance
4. Considers material availability

Format your response as JSON with keys: optimal_composition, cost_analysis, reasoning, confidence
"""

    def _create_prediction_prompt(self, context: Dict[str, Any]) -> str:
        """Create prompt for composition prediction"""
        return f"""
You are an expert in metallurgical calculations and element recovery.

Composition Prediction Task:
- Grade: {context['grade']}
- Current Analysis: {json.dumps(context['current_analysis'], indent=2)}
- Planned Additions: {json.dumps(context['planned_additions'], indent=2)}
- Furnace Conditions: {json.dumps(context['furnace_conditions'], indent=2)}

Predict the final composition after planned additions considering:
1. Element recovery rates (typically 75-85%)
2. Furnace temperature effects
3. Reaction kinetics
4. Historical patterns

Format your response as JSON with keys: predicted_composition, recovery_analysis, confidence, warnings
"""

    def _create_diagnosis_prompt(self, context: Dict[str, Any]) -> str:
        """Create prompt for issue diagnosis"""
        return f"""
You are an expert in steel production troubleshooting.

Diagnosis Task:
- Grade: {context['grade']}
- Current Analysis: {json.dumps(context['current_analysis'], indent=2)}
- Furnace Parameters: {json.dumps(context['furnace_parameters'], indent=2)}
- Active Alerts: {json.dumps(context['alerts'], indent=2)}

Analyze the situation and provide:
1. Root cause analysis
2. Severity assessment
3. Immediate corrective actions
4. Long-term preventive measures
5. Risk assessment

Format your response as JSON with keys: diagnosis, root_causes, immediate_actions, preventive_measures, risk_level
"""

    def _call_deepseek(self, prompt: str) -> Dict[str, Any]:
        """Call Deepseek API"""
        try:
            payload = {
                "model": self.model,
                "messages": [
                    {
                        "role": "system",
                        "content": "You are an expert AI agent for steel ingot production. Always provide responses in valid JSON format.",
                    },
                    {
                        "role": "user",
                        "content": prompt,
                    },
                ],
                "temperature": 0.7,
                "max_tokens": 2000,
            }

            response = requests.post(
                f"{self.api_url}/chat/completions",
                headers=self.headers,
                json=payload,
                timeout=30,
            )

            response.raise_for_status()
            return response.json()

        except requests.exceptions.RequestException as e:
            raise RuntimeError(f"Failed to call Deepseek API: {str(e)}")

    def _parse_response(self, response: Dict[str, Any]) -> LLMResponse:
        """Parse Deepseek API response"""
        try:
            # Extract content from response
            content = response["choices"][0]["message"]["content"]

            # Try to parse as JSON
            try:
                parsed = json.loads(content)
            except json.JSONDecodeError:
                # If not valid JSON, extract JSON from content
                import re
                json_match = re.search(r'\{.*\}', content, re.DOTALL)
                if json_match:
                    parsed = json.loads(json_match.group())
                else:
                    parsed = {"content": content}

            # Extract key information
            recommendations = []
            if isinstance(parsed.get("recommendations"), list):
                recommendations = parsed["recommendations"]
            elif isinstance(parsed.get("recommendations"), str):
                recommendations = [parsed["recommendations"]]

            confidence = float(parsed.get("confidence", 75))

            return LLMResponse(
                content=content,
                reasoning=parsed.get("analysis", parsed.get("reasoning", "")),
                recommendations=recommendations,
                confidence=confidence,
                raw_response=parsed,
            )

        except (KeyError, IndexError, ValueError) as e:
            raise RuntimeError(f"Failed to parse Deepseek response: {str(e)}")

