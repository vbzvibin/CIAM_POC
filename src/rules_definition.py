from enum import Enum
from dataclasses import dataclass
from typing import List, Optional

class RuleLevel(Enum):
    BLOCKER = "BLOCKER"   # Migration will fail
    WARNING = "WARNING"   # Risky but may work
    INFO = "INFO"         # Best practice

@dataclass
class ValidationRule:
    id: str
    description: str
    level: RuleLevel
    check_function: str  # Name of the function to execute (to be implemented in validator.py)

@dataclass
class ValidationResult:
    rule_id: str
    status: str          # PASS / FAIL
    level: RuleLevel
    message: str
    details: Optional[str] = None
