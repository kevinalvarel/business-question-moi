from typing import Any, Dict, List, Optional, Set
import numpy as np
import pandas as pd

DEFAULT_WEIGHTS = {
    "skill": 0.50,
    "edu": 0.15,
    "exp": 0.15,
    "sal": 0.10,
    "loc": 0.10,
}

def parse_skills(skills_entry: Any) -> Set[str]:
    if pd.isna(skills_entry):
        return set()
    return {s.strip().lower() for s in str(skills_entry).split(",") if s.strip()}

def calculate_candidate_match(
    candidate: pd.Series,
    job: pd.Series,
    weights: Optional[Dict[str, float]] = None,
) -> Dict[str, Any]:
    w = weights or DEFAULT_WEIGHTS
    
    cand_skills = parse_skills(candidate.get("skills"))
    req_skills = parse_skills(job.get("required_skills"))
    
    matched = req_skills & cand_skills
    missing = req_skills - cand_skills
    extra = cand_skills - req_skills
    s_skill = len(matched) / max(len(req_skills), 1)
    
    cand_edu = candidate.get("edu_rank", 0)
    job_edu = job.get("min_edu_rank", 0)
    s_edu = 1.0 if cand_edu >= job_edu else max(0.0, cand_edu / max(job_edu, 1))
    
    cand_exp = candidate.get("experience_years", 0)
    job_exp = job.get("min_experience_years", 0)
    s_exp = 1.0 if cand_exp >= job_exp else max(0.0, cand_exp / max(job_exp, 1))
    
    cand_sal = candidate.get("expected_salary", 0)
    job_sal_max = job.get("salary_max", 0)
    if cand_sal <= job_sal_max:
        s_sal = 1.0
    else:
        over_ratio = (cand_sal - job_sal_max) / max(job_sal_max, 1)
        s_sal = max(0.0, 1.0 - over_ratio * 2.0)
        
    cand_city = str(candidate.get("city", "")).strip().lower()
    job_city = str(job.get("location_city", "")).strip().lower()
    willing_reloc = bool(candidate.get("willing_relocate", False))
    s_loc = 1.0 if (cand_city == job_city or willing_reloc) else 0.0
    
    total_score = 100.0 * (
        w["skill"] * s_skill
        + w["edu"] * s_edu
        + w["exp"] * s_exp
        + w["sal"] * s_sal
        + w["loc"] * s_loc
    )
    total_score = round(float(total_score), 1)
    
    if total_score >= 85.0:
        tier = "Qualified"
    elif total_score >= 70.0:
        tier = "Under Review"
    else:
        tier = "Not Qualified"
        
    return {
        "score": total_score,
        "tier": tier,
        "sub_scores": {
            "skill": round(s_skill * 100, 1),
            "edu": round(s_edu * 100, 1),
            "exp": round(s_exp * 100, 1),
            "sal": round(s_sal * 100, 1),
            "loc": round(s_loc * 100, 1),
        },
        "skills_detail": {
            "matched": sorted(list(matched)),
            "missing": sorted(list(missing)),
            "extra": sorted(list(extra)),
        },
    }

def rank_candidate_pool(
    job_row: pd.Series,
    candidates_df: pd.DataFrame,
    weights: Optional[Dict[str, float]] = None,
    filter_position: bool = True,
) -> pd.DataFrame:
    pool = candidates_df
    if filter_position and "desired_position" in pool.columns and "job_position" in job_row:
        matched_pool = pool[pool["desired_position"] == job_row["job_position"]]
        if not matched_pool.empty:
            pool = matched_pool
            
    records: List[Dict[str, Any]] = []
    for _, cand in pool.iterrows():
        res = calculate_candidate_match(cand, job_row, weights=weights)
        records.append({
            "candidate_id": cand.get("candidate_id"),
            "nama": cand.get("full_name"),
            "posisi_diminati": cand.get("desired_position"),
            "kota": cand.get("city"),
            "pendidikan": cand.get("education"),
            "pengalaman": cand.get("experience_years"),
            "gaji_harapan": cand.get("expected_salary"),
            "skor": res["score"],
            "tier": res["tier"],
            "skill_match": res["sub_scores"]["skill"],
            "edu_match": res["sub_scores"]["edu"],
            "exp_match": res["sub_scores"]["exp"],
            "sal_match": res["sub_scores"]["sal"],
            "loc_match": res["sub_scores"]["loc"],
            "matched_skills": res["skills_detail"]["matched"],
            "missing_skills": res["skills_detail"]["missing"],
            "extra_skills": res["skills_detail"]["extra"],
        })
        
    df_ranked = pd.DataFrame(records)
    if not df_ranked.empty:
        df_ranked = df_ranked.sort_values(by="skor", ascending=False).reset_index(drop=True)
        df_ranked["rank"] = df_ranked.index + 1
    return df_ranked

