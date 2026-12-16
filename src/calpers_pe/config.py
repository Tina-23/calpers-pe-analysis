from dataclasses import dataclass 
from pathlib import Path

@dataclass
class Config:
    raw_path: Path = Path("data/raw/calpers_pep_2026-12-11.mhtml")
    clean_path: Path = Path("data/processed/pep_funds_clean.csv")
    as_of_year: int = 2026