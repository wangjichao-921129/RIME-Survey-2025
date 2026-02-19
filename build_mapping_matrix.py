#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
从 rime_survey_classified.csv 生成 GitHub 仓库所需的 literature_mapping_matrix
"""

import os
import re
import pandas as pd

WORK_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(WORK_DIR)  # Rime研究综述/
os.chdir(BASE_DIR)

# ============================================================
# 映射规则
# ============================================================

# ImprovementStrategy → Enhancement_Category
STRATEGY_TO_CATEGORY = {
    "Init": "Parameter Adaptation",
    "Explore": "Exploration Enhancement",
    "Exploit": "Exploitation Enhancement",
    "Balance": "Balance Mechanism",
    "Constraint": "Balance Mechanism",
    "MultiObj": "Multi-Objective Extension",
    "Distributed": "Multi-Objective Extension",
    "BinaryEncode": "Hybrid Algorithm",
    "None": "",
    "Uncertain": "",
}

# PrimarySection → Application_Domain
SECTION_TO_DOMAIN = {
    "§4.1": "Scheduling & Planning",
    "§4.2": "Scheduling & Planning",
    "§4.3": "Power & Energy",
    "§4.4": "Feature Selection",
    "§4.5": "Image Processing",
    "§4.6": "Wireless & IoT",
    "§4.7": "Other Engineering",
}

# Category keyword → Application_Domain refinements
CATEGORY_TO_DOMAIN = {
    "PathPlanning": "Scheduling & Planning",
    "UAV": "Scheduling & Planning",
    "Engineering": "Mechanical Engineering",
    "FeatureSelection": "Feature Selection",
    "ImageProcessing": "Image Processing",
    "Medical": "Feature Selection",
    "Wireless": "Wireless & IoT",
    "Scheduling": "Scheduling & Planning",
    "应用-能源": "Power & Energy",
    "应用-工程优化": "Mechanical Engineering",
}

# Further refine §4.3 based on Abstract_Key
def refine_application_domain(ps, cat, abstract):
    """Refine application domain based on section, category and abstract."""
    text = f"{cat} {abstract}".lower()
    
    # Direct category mapping first
    for kw, domain in CATEGORY_TO_DOMAIN.items():
        if kw.lower() in cat.lower():
            return domain
    
    # Section-based
    if ps in SECTION_TO_DOMAIN:
        domain = SECTION_TO_DOMAIN[ps]
        # Refine §4.3 based on content
        if ps == "§4.3":
            if any(kw in text for kw in ["photovoltaic", "pv", "solar", "fuel cell",
                                          "power", "energy", "agc", "thermoelectric",
                                          "microgrid", "wind", "mppt"]):
                return "Power & Energy"
            elif any(kw in text for kw in ["welded", "pressure vessel", "spring",
                                            "truss", "gear", "engineering design",
                                            "engineering optim"]):
                return "Mechanical Engineering"
            else:
                return "Other Engineering"
        return domain
    
    return ""


def extract_variant_name(title, abstract):
    """Extract RIME variant name from title."""
    # Look for known patterns: XXRIME, XX-RIME, etc.
    patterns = [
        r'\b([A-Z]{1,8}RIME)\b',
        r'\b(RIME-[A-Z]{1,8})\b',
        r'\b([A-Z]{1,8}-RIME)\b',
        r'\b(MORIME)\b',
        r'\b(DRIME)\b',
    ]
    for pat in patterns:
        m = re.search(pat, title)
        if m:
            return m.group(1)
    
    # Also check abstract
    for pat in patterns:
        m = re.search(pat, str(abstract))
        if m:
            return m.group(1)
    
    if "improved rime" in title.lower() or "enhanced rime" in title.lower():
        return "Improved RIME"
    if "modified rime" in title.lower():
        return "Modified RIME"
    
    return ""


def get_enhancement_category(strategies):
    """Map ImprovementStrategy tags to Enhancement_Category."""
    if not strategies or strategies in ("None", "nan", ""):
        return ""
    
    tags = [t.strip() for t in strategies.split("|")]
    categories = set()
    for tag in tags:
        if tag in STRATEGY_TO_CATEGORY and STRATEGY_TO_CATEGORY[tag]:
            categories.add(STRATEGY_TO_CATEGORY[tag])
    
    if not categories:
        return ""
    
    # Priority: Balance > Exploration > Exploitation > others
    priority = ["Balance Mechanism", "Exploration Enhancement", 
                "Exploitation Enhancement", "Hybrid Algorithm",
                "Multi-Objective Extension", "Parameter Adaptation"]
    for p in priority:
        if p in categories:
            return p
    return list(categories)[0]


def main():
    print("=" * 60)
    print("生成 literature_mapping_matrix")
    print("=" * 60)

    df = pd.read_csv("rime_survey_classified.csv")
    print(f"\n读取 {len(df)} 条文献")

    rows = []
    for idx, row in df.iterrows():
        title = str(row.get("Title", ""))
        author = str(row.get("FirstAuthor", ""))
        year = row.get("Year", "")
        journal = str(row.get("Journal", ""))
        doi = str(row.get("DOI", ""))
        cat = str(row.get("Category", ""))
        abstract = str(row.get("Abstract_Key", ""))
        ps = str(row.get("PrimarySection", ""))
        strategies = str(row.get("ImprovementStrategy", ""))
        tech = str(row.get("TechniqueDetail", ""))
        bench = str(row.get("TestBenchmark", ""))
        algos = str(row.get("ComparedAlgorithms", ""))
        contrib = str(row.get("KeyContribution", ""))

        variant = extract_variant_name(title, abstract)
        enh_cat = get_enhancement_category(strategies)
        sub_cat = tech if tech not in ("nan", "N/A", "") else ""
        app_domain = refine_application_domain(ps, cat, abstract)
        
        # Application detail from abstract
        app_detail = ""
        if app_domain:
            # Short description from abstract
            abs_short = abstract[:80] if abstract not in ("nan", "") else ""
            app_detail = abs_short

        bench_clean = bench if bench not in ("nan", "N/A", "") else ""
        algos_clean = algos if algos not in ("nan", "") else ""
        contrib_clean = contrib if contrib not in ("nan", "") else ""
        journal_clean = journal if journal not in ("nan", "") else ""
        doi_clean = doi if doi not in ("nan", "") else ""

        year_int = ""
        try:
            year_int = int(float(year))
        except (ValueError, TypeError):
            pass

        rows.append({
            "ID": idx + 1,
            "Year": year_int,
            "First_Author": author,
            "Title": title,
            "Variant_Name": variant,
            "Enhancement_Category": enh_cat,
            "Sub_Category": sub_cat,
            "Application_Domain": app_domain,
            "Application_Detail": app_detail,
            "Benchmark_Suite": bench_clean,
            "Dimensions_Tested": "",
            "Compared_Algorithms": algos_clean,
            "Best_Performance": "",
            "Key_Innovation": contrib_clean,
            "Publication_Venue": journal_clean,
            "DOI": doi_clean,
        })

    out_df = pd.DataFrame(rows)

    # Save CSV
    csv_path = os.path.join(WORK_DIR, "data", "literature_mapping_matrix.csv")
    out_df.to_csv(csv_path, index=False, encoding="utf-8-sig")
    print(f"\n输出 CSV: {csv_path} ({len(out_df)} 行 × {len(out_df.columns)} 列)")

    # Save XLSX
    xlsx_path = os.path.join(WORK_DIR, "data", "literature_mapping_matrix.xlsx")
    with pd.ExcelWriter(xlsx_path, engine="openpyxl") as writer:
        out_df.to_excel(writer, index=False, sheet_name="Mapping Matrix")
        
        # Auto-adjust column widths
        ws = writer.sheets["Mapping Matrix"]
        for col_idx, col in enumerate(out_df.columns, 1):
            max_len = max(len(str(col)), out_df[col].astype(str).str.len().max())
            max_len = min(max_len, 50)  # cap at 50
            ws.column_dimensions[ws.cell(row=1, column=col_idx).column_letter].width = max_len + 2
    print(f"输出 XLSX: {xlsx_path}")

    # Stats
    print(f"\n--- 统计 ---")
    print(f"Enhancement_Category 分布:")
    vc = out_df["Enhancement_Category"].value_counts()
    for cat, cnt in vc.items():
        if cat:
            print(f"  {cat}: {cnt}")
    print(f"  (空/无): {(out_df['Enhancement_Category'] == '').sum()}")

    print(f"\nApplication_Domain 分布:")
    vc2 = out_df["Application_Domain"].value_counts()
    for dom, cnt in vc2.items():
        if dom:
            print(f"  {dom}: {cnt}")
    print(f"  (空/无): {(out_df['Application_Domain'] == '').sum()}")

    print(f"\nVariant_Name (top 15):")
    vc3 = out_df[out_df["Variant_Name"] != ""]["Variant_Name"].value_counts()
    for v, cnt in vc3.head(15).items():
        print(f"  {v}: {cnt}")

    print(f"\n{'='*60}")
    print("完成!")
    print(f"{'='*60}")


if __name__ == "__main__":
    main()
