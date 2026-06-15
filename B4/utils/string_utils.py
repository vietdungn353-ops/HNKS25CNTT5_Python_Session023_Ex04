def normalize_student_names(records):
    if not records:
        return
    for record in records:
        name = record.get("name", "")
        words = name.strip().split()
        normalized_name = " ".join([word.capitalize() for word in words])
        record["name"] = normalized_name