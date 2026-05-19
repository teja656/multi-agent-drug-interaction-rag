"""Base agent class (CrewAI-inspired multi-agent pattern)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any, Dict, List


@dataclass
class AgentContext:
    drug_a: str
    drug_b: str
    evidence: List[Dict[str, Any]] = field(default_factory=list)
    interaction_detected: bool = False
    severity: str = "None"
    mechanism: str = ""
    clinical_explanation: str = ""
    simple_explanation: str = ""
    verified: bool = False
    verification_notes: str = ""
    confidence: float = 0.0
    confidence_rationale: str = ""
    recommendations: List[str] = field(default_factory=list)
    reasoning_chain: List[str] = field(default_factory=list)
    agent_logs: List[Dict[str, Any]] = field(default_factory=list)


class BaseAgent(ABC):
    name: str = "BaseAgent"
    role: str = ""
    goal: str = ""

    @abstractmethod
    def run(self, ctx: AgentContext) -> AgentContext:
        pass

    def log(self, ctx: AgentContext, output: str, details: Dict[str, Any] | None = None):
        entry = {"agent": self.name, "role": self.role, "output": output}
        if details:
            entry["details"] = details
        ctx.agent_logs.append(entry)
        ctx.reasoning_chain.append(f"[{self.name}] {output}")
