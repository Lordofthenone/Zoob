"""
Database Management for Steel AI Agent
SQLite-based storage for session data and historical records
"""

import sqlite3
import json
from datetime import datetime
from typing import Dict, List, Optional, Any
from pathlib import Path
import os


class SteelAgentDatabase:
    """Database manager for steel production sessions"""

    def __init__(self, db_path: str = "steel_agent.db"):
        """
        Initialize database
        
        Args:
            db_path: Path to SQLite database file
        """
        self.db_path = db_path
        self.init_database()

    def init_database(self):
        """Initialize database tables"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()

            # Melting Sessions Table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS melting_sessions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    grade TEXT NOT NULL,
                    target_tonnage REAL NOT NULL,
                    status TEXT DEFAULT 'planning',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    notes TEXT
                )
            """)

            # Chemical Analysis Table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS chemical_analysis (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    session_id INTEGER NOT NULL,
                    carbon REAL,
                    manganese REAL,
                    silicon REAL,
                    phosphorus REAL,
                    sulfur REAL,
                    nickel REAL,
                    copper REAL,
                    analysis_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    analysis_method TEXT,
                    FOREIGN KEY (session_id) REFERENCES melting_sessions(id)
                )
            """)

            # Furnace Parameters Table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS furnace_parameters (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    session_id INTEGER NOT NULL,
                    temperature REAL,
                    frequency REAL,
                    power_percentage REAL,
                    recorded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    notes TEXT,
                    FOREIGN KEY (session_id) REFERENCES melting_sessions(id)
                )
            """)

            # Charge Materials Table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS charge_materials (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    session_id INTEGER NOT NULL,
                    material_type TEXT NOT NULL,
                    quantity REAL NOT NULL,
                    carbon_content REAL,
                    manganese_content REAL,
                    silicon_content REAL,
                    phosphorus_content REAL,
                    sulfur_content REAL,
                    added_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (session_id) REFERENCES melting_sessions(id)
                )
            """)

            # Alloy Additions Table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS alloy_additions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    session_id INTEGER NOT NULL,
                    addition_type TEXT NOT NULL,
                    quantity REAL NOT NULL,
                    target_element TEXT,
                    expected_recovery REAL,
                    actual_recovery REAL,
                    added_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    notes TEXT,
                    FOREIGN KEY (session_id) REFERENCES melting_sessions(id)
                )
            """)

            # Recommendations Table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS recommendations (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    session_id INTEGER NOT NULL,
                    recommendation_type TEXT NOT NULL,
                    title TEXT NOT NULL,
                    description TEXT,
                    action_required TEXT,
                    severity TEXT DEFAULT 'info',
                    implemented BOOLEAN DEFAULT 0,
                    implemented_at TIMESTAMP,
                    result TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (session_id) REFERENCES melting_sessions(id)
                )
            """)

            # Alerts Table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS alerts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    session_id INTEGER NOT NULL,
                    alert_type TEXT NOT NULL,
                    severity TEXT NOT NULL,
                    message TEXT NOT NULL,
                    threshold TEXT,
                    current_value TEXT,
                    acknowledged BOOLEAN DEFAULT 0,
                    acknowledged_at TIMESTAMP,
                    acknowledged_by TEXT,
                    action TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (session_id) REFERENCES melting_sessions(id)
                )
            """)

            # LLM Interactions Table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS llm_interactions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    session_id INTEGER NOT NULL,
                    interaction_type TEXT NOT NULL,
                    prompt TEXT,
                    response TEXT,
                    confidence REAL,
                    tokens_used INTEGER,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (session_id) REFERENCES melting_sessions(id)
                )
            """)

            conn.commit()

    # =========================================================================
    # Melting Sessions
    # =========================================================================

    def create_session(self, grade: str, target_tonnage: float, notes: str = "") -> int:
        """Create a new melting session"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO melting_sessions (grade, target_tonnage, notes)
                VALUES (?, ?, ?)
                """,
                (grade, target_tonnage, notes),
            )
            conn.commit()
            return cursor.lastrowid

    def get_session(self, session_id: int) -> Optional[Dict[str, Any]]:
        """Get session details"""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM melting_sessions WHERE id = ?", (session_id,))
            row = cursor.fetchone()
            return dict(row) if row else None

    def get_all_sessions(self, limit: int = 50) -> List[Dict[str, Any]]:
        """Get all sessions"""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute(
                "SELECT * FROM melting_sessions ORDER BY created_at DESC LIMIT ?",
                (limit,),
            )
            return [dict(row) for row in cursor.fetchall()]

    def update_session_status(self, session_id: int, status: str):
        """Update session status"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE melting_sessions SET status = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ?",
                (status, session_id),
            )
            conn.commit()

    # =========================================================================
    # Chemical Analysis
    # =========================================================================

    def record_analysis(
        self,
        session_id: int,
        carbon: Optional[float] = None,
        manganese: Optional[float] = None,
        silicon: Optional[float] = None,
        phosphorus: Optional[float] = None,
        sulfur: Optional[float] = None,
        nickel: Optional[float] = None,
        copper: Optional[float] = None,
        analysis_method: str = "spectrometer",
    ) -> int:
        """Record chemical analysis"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO chemical_analysis
                (session_id, carbon, manganese, silicon, phosphorus, sulfur, nickel, copper, analysis_method)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (session_id, carbon, manganese, silicon, phosphorus, sulfur, nickel, copper, analysis_method),
            )
            conn.commit()
            return cursor.lastrowid

    def get_latest_analysis(self, session_id: int) -> Optional[Dict[str, Any]]:
        """Get latest chemical analysis"""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT * FROM chemical_analysis
                WHERE session_id = ?
                ORDER BY analysis_time DESC
                LIMIT 1
                """,
                (session_id,),
            )
            row = cursor.fetchone()
            return dict(row) if row else None

    def get_analysis_history(self, session_id: int, limit: int = 20) -> List[Dict[str, Any]]:
        """Get analysis history"""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT * FROM chemical_analysis
                WHERE session_id = ?
                ORDER BY analysis_time DESC
                LIMIT ?
                """,
                (session_id, limit),
            )
            return [dict(row) for row in cursor.fetchall()]

    # =========================================================================
    # Furnace Parameters
    # =========================================================================

    def record_furnace_parameter(
        self,
        session_id: int,
        temperature: Optional[float] = None,
        frequency: Optional[float] = None,
        power_percentage: Optional[float] = None,
        notes: str = "",
    ) -> int:
        """Record furnace parameters"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO furnace_parameters
                (session_id, temperature, frequency, power_percentage, notes)
                VALUES (?, ?, ?, ?, ?)
                """,
                (session_id, temperature, frequency, power_percentage, notes),
            )
            conn.commit()
            return cursor.lastrowid

    def get_latest_furnace_parameters(self, session_id: int) -> Optional[Dict[str, Any]]:
        """Get latest furnace parameters"""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT * FROM furnace_parameters
                WHERE session_id = ?
                ORDER BY recorded_at DESC
                LIMIT 1
                """,
                (session_id,),
            )
            row = cursor.fetchone()
            return dict(row) if row else None

    def get_furnace_history(self, session_id: int, limit: int = 50) -> List[Dict[str, Any]]:
        """Get furnace parameters history"""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT * FROM furnace_parameters
                WHERE session_id = ?
                ORDER BY recorded_at DESC
                LIMIT ?
                """,
                (session_id, limit),
            )
            return [dict(row) for row in cursor.fetchall()]

    # =========================================================================
    # Recommendations
    # =========================================================================

    def create_recommendation(
        self,
        session_id: int,
        recommendation_type: str,
        title: str,
        description: str,
        action_required: str,
        severity: str = "info",
    ) -> int:
        """Create a recommendation"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO recommendations
                (session_id, recommendation_type, title, description, action_required, severity)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (session_id, recommendation_type, title, description, action_required, severity),
            )
            conn.commit()
            return cursor.lastrowid

    def get_session_recommendations(self, session_id: int) -> List[Dict[str, Any]]:
        """Get all recommendations for a session"""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT * FROM recommendations
                WHERE session_id = ?
                ORDER BY created_at DESC
                """,
                (session_id,),
            )
            return [dict(row) for row in cursor.fetchall()]

    def mark_recommendation_implemented(self, recommendation_id: int, result: str):
        """Mark recommendation as implemented"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                UPDATE recommendations
                SET implemented = 1, implemented_at = CURRENT_TIMESTAMP, result = ?
                WHERE id = ?
                """,
                (result, recommendation_id),
            )
            conn.commit()

    # =========================================================================
    # Alerts
    # =========================================================================

    def create_alert(
        self,
        session_id: int,
        alert_type: str,
        severity: str,
        message: str,
        threshold: str = "",
        current_value: str = "",
    ) -> int:
        """Create an alert"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO alerts
                (session_id, alert_type, severity, message, threshold, current_value)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (session_id, alert_type, severity, message, threshold, current_value),
            )
            conn.commit()
            return cursor.lastrowid

    def get_unacknowledged_alerts(self, session_id: int) -> List[Dict[str, Any]]:
        """Get unacknowledged alerts"""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT * FROM alerts
                WHERE session_id = ? AND acknowledged = 0
                ORDER BY created_at DESC
                """,
                (session_id,),
            )
            return [dict(row) for row in cursor.fetchall()]

    def acknowledge_alert(self, alert_id: int, action: str = ""):
        """Acknowledge an alert"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                UPDATE alerts
                SET acknowledged = 1, acknowledged_at = CURRENT_TIMESTAMP, action = ?
                WHERE id = ?
                """,
                (action, alert_id),
            )
            conn.commit()

    # =========================================================================
    # LLM Interactions
    # =========================================================================

    def record_llm_interaction(
        self,
        session_id: int,
        interaction_type: str,
        prompt: str,
        response: str,
        confidence: float = 0.0,
        tokens_used: int = 0,
    ) -> int:
        """Record LLM interaction"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO llm_interactions
                (session_id, interaction_type, prompt, response, confidence, tokens_used)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (session_id, interaction_type, prompt, response, confidence, tokens_used),
            )
            conn.commit()
            return cursor.lastrowid

    def get_llm_history(self, session_id: int, limit: int = 20) -> List[Dict[str, Any]]:
        """Get LLM interaction history"""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT * FROM llm_interactions
                WHERE session_id = ?
                ORDER BY created_at DESC
                LIMIT ?
                """,
                (session_id, limit),
            )
            return [dict(row) for row in cursor.fetchall()]

