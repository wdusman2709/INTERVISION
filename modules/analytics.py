def summarize_scores(rows):
    scores=[float(r["overall_score"]) for r in rows if r.get("overall_score") is not None]
    if not scores: return {"count":0,"average":None,"best":None,"improvement":None}
    return {"count":len(scores),"average":round(sum(scores)/len(scores),1),"best":max(scores),"improvement":round(scores[-1]-scores[0],1) if len(scores)>1 else None}
