def recommendations(result):
    items=[]
    for x in result.get("improvements",[]): items.append({"area":"Improve", "action":x})
    for x in result.get("missing_concepts",[]): items.append({"area":"Review concept", "action":x})
    return items[:12]
