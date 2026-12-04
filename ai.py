
# ==========================================
# 1. Tube register
# ==========================================

tube_types = {
    "purple": {
        "color": "Purple",
        "additive": "EDTA"
    },
    "pink": {
        "color": "Pink",
        "additive": "FC-Mixture"
    },
    "blue": {
        "color": "Blue",
        "additive": "Sodium citrate"
    },
    "light_green": {
        "color": "Light green",
        "additive": "Lithium heparin with gel"
    },
    "dark_blue": {
        "color": "Dark blue",
        "additive": "Sodium heparin"
    },
    "yellow": {
        "color": "Yellow",
        "additive": "Serum gel and clot activator"
    },
    "grey": {
        "color": "Grey",
        "additive": "Sodium fluoride / potassium oxalate"
    },
    "green": {
        "color": "Green",
        "additive": "Heparin (sodium, lithium or ammonium)"
    }
}


# ==========================================
# 2. Blood analyses
# ==========================================

laboratory_procedures = {
    "coagulation": [
        "P-PK (INR)", "P-APTT", "P-D-dimer",
        "P-Fibrinogen", "P-Antithrombin"
    ],

    "special_analyses": [
        "S-TPO antibodies", "S-LD", "S-Ionized calcium"
    ],

    "drug_analyses": [
        "P-Digoxin", "P-Phenytoin", "P-Carbamazepine",
        "P-Paracetamol", "P-Salicylate", "P-Tobramycin",
        "S-Lithium", "S-Vancomycin", "S-S100B",
        "S-25-OH Vitamin D"
    ],

    "hormones_and_general_chemistry": [
        "P-TSH", "P-Free T4", "P-Free T3", "P-PTH",
        "P-PSA", "P-hCG beta", "P-Cortisol",
        "P-Procalcitonin", "P-Osmolality"
    ],

    "inflammation_and_infection": [
    "P-CRP"
    ],

    "electrolytes_and_kidney": [
        "P-Sodium", "P-Potassium", "P-Creatinine",
        "Pt-Mean eGFR", "P-Albumin", "P-Calcium",
        "P-Urea", "P-Phosphate", "P-Urate",
        "P-Magnesium", "P-Chloride"
    ],

    "cardiac_analyses": [
        "P-CK-MB", "P-Troponin T/I", "P-Myoglobin",
        "P-CK", "P-NT-proBNP"
    ],

    "liver_analyses": [
        "P-ASAT", "P-ALAT", "P-GT",
        "P-ALP", "P-Bilirubin", "P-Conjugated bilirubin"
    ],

    "lipids_iron_and_vitamins": [
        "P-Pancreatic amylase", "P-Cholesterol",
        "P-Triglycerides", "P-HDL / LDL",
        "P-Apolipoprotein A1 / B", "P-Iron",
        "P-TIBC", "P-Homocysteine", "P-Folate",
        "P-Vitamin B12", "P-Ferritin"
    ],

    "additional_analyses": [
        "P-Ethanol", "P-HbA1c", "P-Glucose",
        "P-Carbon dioxide", "Ecv-Base excess"
    ],

    "hematology_analyses": [
        "B-Hemoglobin", "B-Leukocytes", "B-Platelets",
        "B-MPV", "B-IPF", "B-IPC", "B-Neutrophils",
        "B-Differential count", "B-ESR",
        "B-Erythrocytes", "B-Hematocrit",
        "B-MCV", "B-MCH", "B-Reticulocytes",
        "B-Reticulocyte MCH"
    ]
}


# ==========================================
# 3. Analysis-to-tube connections
# ==========================================

analysis_tubes = {}

# Green is the default assignment

for category, analyses in laboratory_procedures.items():
    for analysis in analyses:
        analysis_tubes[analysis] = {"tube": "green"}


# Purple: hematology and HbA1c

purple_analyses = [
    "B-Hemoglobin", "B-Leukocytes", "B-Platelets",
    "B-MPV", "B-IPF", "B-IPC", "B-Neutrophils",
    "B-Differential count", "B-ESR",
    "B-Erythrocytes", "B-Hematocrit",
    "B-MCV", "B-MCH", "B-Reticulocytes",
    "B-Reticulocyte MCH", "P-HbA1c"
]

for analysis in purple_analyses:
    analysis_tubes[analysis] = {"tube": "purple"}


# Blue: coagulation

blue_analyses = [
    "P-PK (INR)", "P-APTT", "P-D-dimer",
    "P-Fibrinogen", "P-Antithrombin"
]

for analysis in blue_analyses:
    analysis_tubes[analysis] = {"tube": "blue"}


# Yellow: selected analyses

yellow_analyses = [
    "S-TPO antibodies", "S-LD", "S-Ionized calcium",
    "S-Lithium", "S-Vancomycin", "S-S100B",
    "S-25-OH Vitamin D"
]

for analysis in yellow_analyses:
    analysis_tubes[analysis] = {"tube": "yellow"}


# Pink: glucose

analysis_tubes["P-Glucose"] = {"tube": "pink"}


# Dark blue: Ecv-Base excess

analysis_tubes["Ecv-Base excess"] = {"tube": "dark_blue"}


# ==========================================
# 4. Analysis search aliases
# ==========================================

analysis_aliases = {

    # Hematology

    "B-Hemoglobin": ["hb", "b-hb", "hemoglobin"],
    "B-Leukocytes": ["wbc", "lkc", "b-lkc", "leukocytes"],
    "B-Platelets": ["plt", "trc", "b-trc", "platelets"],
    "B-MPV": ["mpv", "trc-mpv"],
    "B-IPF": ["ipf", "trc-ipf"],
    "B-IPC": ["ipc", "b-ipc"],
    "B-Neutrophils": ["neu", "b-neu", "neutrophils"],
    "B-Differential count": ["diff", "b-diff", "differential"],
    "B-ESR": ["esr", "sr", "b-sr", "sänka"],
    "B-Erythrocytes": ["rbc", "erc", "b-erc", "erythrocytes"],
    "B-Hematocrit": ["hct", "evf", "b-evf", "hematocrit"],
    "B-MCV": ["mcv", "erc-mcv"],
    "B-MCH": ["mch", "erc-mch"],
    "B-Reticulocytes": ["rtc", "b-rtc", "reticulocytes"],
    "B-Reticulocyte MCH": ["rtc-mch"],

    # HbA1c

    "P-HbA1c": ["hba1c", "hb-a1c", "p-hba1c"],

    # Coagulation

    "P-PK (INR)": ["pk", "inr", "pk-inr"],
    "P-APTT": ["aptt", "apt-tid", "p-apt-tid"],
    "P-D-dimer": ["d-dimer"],
    "P-Fibrinogen": ["fibrinogen"],
    "P-Antithrombin": ["antitrombin", "antithrombin"],

    # Special analyses

    "S-TPO antibodies": ["tpo", "tpo-ak", "tpo antibodies"],
    "S-LD": ["ld", "ldh"],
    "S-Ionized calcium": [
        "ca-jon", "ca-ion", "ionized calcium",
        "joniserat kalcium"
    ],

    # Drug analyses

    "P-Digoxin": ["digoxin"],
    "P-Phenytoin": ["fenytoin", "phenytoin"],
    "P-Carbamazepine": ["karbamazepin", "carbamazepine"],
    "P-Paracetamol": ["paracetamol"],
    "P-Salicylate": ["salicylat", "salicylate"],
    "P-Tobramycin": ["tobramycin"],
    "S-Lithium": ["litium", "lithium"],
    "S-Vancomycin": ["vankomycin", "vancomycin"],
    "S-S100B": ["s100b"],
    "S-25-OH Vitamin D": ["25-oh-vitamin d", "vitamin d"],

    # Hormones and general chemistry

    "P-TSH": ["tsh"],
    "P-Free T4": ["t4", "t4 fritt", "free t4"],
    "P-Free T3": ["t3", "t3 fritt", "free t3"],
    "P-PTH": ["pth"],
    "P-PSA": ["psa"],
    "P-Cortisol": ["kortisol", "cortisol"],
    "P-Procalcitonin": ["prokalcitonin", "procalcitonin"],
    "P-CRP": ["crp", "p-crp", "c-reactive protein"],
    "P-Osmolality": ["osmolalitet", "osmolality"],

    # Electrolytes and kidney

    "P-Sodium": ["natrium", "sodium"],
    "P-Potassium": ["kalium", "potassium"],
    "P-Creatinine": ["kreatinin", "creatinine"],
    "P-Albumin": ["albumin"],
    "P-Calcium": ["calcium"],
    "P-Urea": ["urea"],
    "P-Phosphate": ["fosfat", "phosphate"],
    "P-Urate": ["urat", "urate"],
    "P-Magnesium": ["magnesium"],
    "P-Chloride": ["klorid", "chloride"],

    # Cardiac analyses

    "P-Troponin T/I": ["troponin"],
    "P-Myoglobin": ["myoglobin"],
    "P-NT-proBNP": ["nt-probnp"],
    "P-CK-MB": ["ckmb", "ck-mb"],
    "P-CK": ["ck"],

    # Liver analyses

    "P-ASAT": ["asat"],
    "P-ALAT": ["alat"],
    "P-GT": ["gt"],
    "P-ALP": ["alp"],
    "P-Bilirubin": ["bilirubin"],
    "P-Conjugated bilirubin": [
        "bil, konj", "konjugerat bilirubin"
    ],

    # Lipids, iron and vitamins

    "P-Pancreatic amylase": [
        "pankr. amylas", "amylas", "pancreatic amylase"
    ],
    "P-Triglycerides": ["tg", "triglycerides"],
    "P-HDL / LDL": ["hdl", "ldl"],
    "P-Iron": ["järn", "iron"],
    "P-Folate": ["folat", "folate"],
    "P-Vitamin B12": ["kobalamin", "b12", "vitamin b12"],
    "P-Ferritin": ["ferritin"],

    # Additional analyses

    "P-Ethanol": ["etanol", "ethanol"],
    "P-Glucose": ["glukos", "glucose", "p-glukos"],
    "P-Carbon dioxide": ["koldioxid", "carbon dioxide"],
    "Ecv-Base excess": ["base excess", "ecv-base excess", "be"],
}

# ==========================================
# 5. Get all analyses
# ==========================================

def get_all_analyses():

    all_analyses = []

    for category, analyses in laboratory_procedures.items():
        for analysis in analyses:
            all_analyses.append((analysis, category))

    return all_analyses


# ==========================================
# 6. Search for an analysis
# ==========================================

def search_analysis(question):

    question = question.lower().strip()
    matches = []

    for analysis, category in get_all_analyses():

        aliases = analysis_aliases.get(analysis, [])

        if question == analysis.lower() or question in aliases:
            matches.append((analysis, category))

    return matches

# ==========================================
# 6.1. Understand natural language questions
# ==========================================

def search_natural_language(question):

    import re

    question = question.lower().strip()

    words = re.findall(r"[a-z0-9åäö-]+", question)

    normalized_question = " ".join(words)

    matches = []

    for analysis, category in get_all_analyses():

        aliases = analysis_aliases.get(analysis, [])

        search_terms = [analysis.lower()] + aliases

        for term in search_terms:

            normalized_term = " ".join(
                re.findall(r"[a-z0-9åäö-]+", term.lower())
            )

            if not normalized_term:
                continue

            pattern = (
                r"(?<![a-z0-9åäö-])"
                + re.escape(normalized_term)
                + r"(?![a-z0-9åäö-])"
            )

            if re.search(pattern, normalized_question):

                matches.append((analysis, category))
                break

    return matches

# ==========================================
# 6.2. Understand question type
# ==========================================

def understand_question(question):

    question = question.lower().strip()

    # Questions about analyses using a specific tube

    tube_question_phrases = [
        "which analyses",
        "what analyses",
        "which tests",
        "what tests",
        "show me analyses",
        "show analyses",
        "show me tests",
        "list analyses",
        "list tests"
    ]

    if any(phrase in question for phrase in tube_question_phrases):

        # Check longer tube colors first
        # This prevents dark blue from being confused with blue

        for tube_key, tube in sorted(
            tube_types.items(),
            key=lambda item: len(item[1]["color"]),
            reverse=True
        ):

            color = tube["color"].lower()

            if color in question:
                return "analyses_by_tube", tube_key

    # Questions about additives

    if "additive" in question:

        return "additive", None

    # Questions about categories

    if "category" in question:

        return "category", None

    # Questions about tube colors

    tube_words = [
        "tube",
        "blood tube",
        "sample tube",
        "collection tube"
    ]

    if any(word in question for word in tube_words):

        return "tube", None

    return "general", None

# ==========================================
# 6.3. Generate an answer
# ==========================================

def generate_answer(question):

    question_type, tube_key = understand_question(question)

    found_analyses = search_natural_language(question)

    if question_type == "analyses_by_tube":

        analyses = []

        for analysis, category in get_all_analyses():

            tube_info = analysis_tubes.get(analysis)

            if tube_info and tube_info["tube"] == tube_key:
                analyses.append(analysis)

        if analyses:
            return "Analyses using this tube:\n- " + "\n- ".join(analyses)

        return "No analyses found for this tube."

    if not found_analyses:
        return "Sorry, I could not find the analysis."

    analysis, category = found_analyses[0]

    tube_info = analysis_tubes.get(analysis)

    if question_type == "additive":

        if tube_info:
            tube = tube_types[tube_info["tube"]]
            return f"The additive for {analysis} is {tube['additive']}."

        return "Additive information is not verified."

    if question_type == "category":

        return f"The category of {analysis} is {category.replace('_', ' ').title()}."

    if question_type == "tube":

        if tube_info:
            tube = tube_types[tube_info["tube"]]
            return f"{analysis} uses a {tube['color']} tube."

        return "Tube information is not verified."

    return f"Analysis: {analysis}\nCategory: {category.replace('_', ' ').title()}"

# ==========================================
# 6.4. Compare analyses
# ==========================================

def compare_analyses(question):

    found_analyses = search_natural_language(question)

    if len(found_analyses) < 2:
        return None

    analysis_1, category_1 = found_analyses[0]
    analysis_2, category_2 = found_analyses[1]

    tube_1 = analysis_tubes.get(analysis_1)
    tube_2 = analysis_tubes.get(analysis_2)

    answer = "Analysis Comparison\n\n"

    answer += f"1. {analysis_1}\n"
    answer += f"Category: {category_1.replace('_', ' ').title()}\n"

    if tube_1:
        tube_info_1 = tube_types[tube_1["tube"]]
        answer += f"Tube: {tube_info_1['color']}\n"

    answer += "\n"

    answer += f"2. {analysis_2}\n"
    answer += f"Category: {category_2.replace('_', ' ').title()}\n"

    if tube_2:
        tube_info_2 = tube_types[tube_2["tube"]]
        answer += f"Tube: {tube_info_2['color']}\n"

    return answer


# ==========================================
# 7. Display analysis information
# ==========================================

def show_analysis(analysis, category):

    print("\nAssistant")
    print("-----------------------------")

    print("Analysis:", analysis)
    print("Category:", category.replace("_", " ").title())

    tube_info = analysis_tubes.get(analysis)

    if tube_info:
        tube = tube_types[tube_info["tube"]]
        print("Tube color:", tube["color"])
        print("Additive:", tube["additive"])
    else:
        print("Tube color: Not verified yet")
        print("Additive: Not verified yet")

    print("-----------------------------")


# ==========================================
# 8. Display all analyses
# ==========================================

def show_all_analyses():

    print("\nAvailable blood analyses")

    for category, analyses in laboratory_procedures.items():

        print("\n" + category.replace("_", " ").title())

        for analysis in analyses:
            print("-", analysis)


# ==========================================
# 9. Search for multiple analyses
# ==========================================

def search_multiple_analyses(user_input):

    requested_analyses = user_input.split(",")

    found_analyses = []
    not_found = []

    for item in requested_analyses:

        question = item.strip()

        if not question:
            continue

        results = search_analysis(question)

        if len(results) == 1:

            analysis, category = results[0]

            # Avoid adding the same analysis twice
            if analysis not in [a[0] for a in found_analyses]:
                found_analyses.append((analysis, category))

        elif len(results) > 1:

            print("\nSeveral analyses matched:", question)

            for analysis, category in results:
                print("-", analysis)

        else:

            not_found.append(question)

    return found_analyses, not_found


# ==========================================
# 10. Display tube summary
# ==========================================

def show_tube_summary(found_analyses):

    tubes_used = {}

    for analysis, category in found_analyses:

        tube_info = analysis_tubes.get(analysis)

        if tube_info:

            tube_key = tube_info["tube"]

            if tube_key not in tubes_used:
                tubes_used[tube_key] = []

            tubes_used[tube_key].append(analysis)

    print("\nTube Summary")
    print("=============================")

    if not tubes_used:
        print("No verified tube information available.")
        return

    for tube_key, analyses in tubes_used.items():

        tube = tube_types[tube_key]

        print("\nTube color:", tube["color"])
        print("Additive:", tube["additive"])
        print("Analyses:")

        for analysis in analyses:
            print("-", analysis)

    print("\nDifferent tube types:", len(tubes_used))
    print("=============================")

    print(
        "Note: This is a preliminary tube-type summary, "
        "not a confirmed number of physical tubes."
    )


# ==========================================
# 11. Main program
# ==========================================

def main():

    print("AI Laboratory Assistant")
    print("-----------------------------")

    print("Enter one analysis or several analyses separated by commas.")
    print("Type 'list' to display all analyses.")
    print("Type 'exit' to close the program.")

    while True:

        user_question = input("\nEnter analysis: ").strip()

        if user_question.lower() == "exit":

            print("Assistant: Goodbye!")
            break

        elif user_question.lower() == "list":

            show_all_analyses()

        else:

            found_analyses, not_found = search_multiple_analyses(
                user_question
            )

            if found_analyses:

                print("\nAnalysis Results")
                print("=============================")

                for analysis, category in found_analyses:
                    show_analysis(analysis, category)

                if len(found_analyses) > 1:
                    show_tube_summary(found_analyses)

            if not_found:

                print("\nNo matching analysis found for:")

                for question in not_found:
                    print("-", question)

            if not found_analyses and not not_found:
                print("Assistant: Please enter an analysis.")


if __name__ == "__main__":
    main()
