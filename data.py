import os
import random
from pathlib import Path

import numpy as np
import pandas as pd


def generate_marketing_data(n_rows: int = 500, output_excel: bool = True) -> pd.DataFrame:
    """Generate realistic marketing campaign data and export it to Excel."""
    random.seed(42)
    np.random.seed(42)

    platforms = ["Meta", "Google", "LinkedIn"]
    audience_segments = [
        "Tech Bros 25-34",
        "Soccer Moms",
        "Eco-Conscious Shoppers",
        "Travel Deal Hunters",
        "Suburban Families",
        "Executive Decision Makers",
        "Fitness Enthusiasts",
        "Urban Creators",
        "Wellness Seekers",
        "Small Business Owners",
    ]
    creatives = [
        "Bold Value Pitch",
        "Story-Led Testimonial",
        "Limited-Time Offer",
        "Product Demo",
        "Lifestyle Moment",
    ]

    data = []
    bad_segments = {"Soccer Moms", "Travel Deal Hunters", "Executive Decision Makers"}

    for i in range(1, n_rows + 1):
        platform = random.choice(platforms)
        segment = random.choice(audience_segments)
        creative = random.choice(creatives)
        campaign_id = f"CMP-{1000 + i}"

        base_spend = random.uniform(400, 1800)
        impressions = int(random.uniform(8000, 90000))

        if segment in bad_segments:
            clicks = int(impressions * random.uniform(0.002, 0.005))
            conversions = max(1, int(clicks * random.uniform(0.02, 0.05)))
            spend = base_spend * random.uniform(0.9, 1.3)
        else:
            clicks = int(impressions * random.uniform(0.01, 0.07))
            conversions = max(1, int(clicks * random.uniform(0.07, 0.18)))
            spend = base_spend * random.uniform(0.8, 1.1)

        ctr = clicks / impressions if impressions else 0.0
        cpa = spend / conversions if conversions else float("inf")
        roas = conversions * random.uniform(2.0, 4.5) / spend if spend else 0.0

        data.append(
            {
                "Campaign ID": campaign_id,
                "Platform": platform,
                "Audience Segment": segment,
                "Ad Creative Name": creative,
                "Spend ($)": round(spend, 2),
                "Impressions": impressions,
                "Clicks": clicks,
                "Conversions": conversions,
                "CTR": round(ctr * 100, 2),
                "CPA ($)": round(cpa, 2),
                "ROAS": round(roas, 2),
            }
        )

    df = pd.DataFrame(data)

    if output_excel:
        output_path = Path("marketing_data.xlsx")
        df.to_excel(output_path, index=False)

    return df


def load_or_generate_data(excel_path: str = "marketing_data.xlsx") -> pd.DataFrame:
    """Load marketing data from Excel if present, otherwise generate new dummy data."""
    if os.path.exists(excel_path):
        return pd.read_excel(excel_path)
    return generate_marketing_data()
