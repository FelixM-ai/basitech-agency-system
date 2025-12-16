def campaign_insights(campaign):
    insights = []

    if campaign.clicks > 0:
        conversion_rate = (campaign.conversions / campaign.clicks) * 100
    else:
        conversion_rate = 0

    if conversion_rate < 2:
        insights.append("Low conversion rate. Consider improving targeting or creatives.")
    elif conversion_rate >= 5:
        insights.append("High-performing campaign. Consider increasing budget.")

    if campaign.budget > 50000 and campaign.conversions < 10:
        insights.append("High spend with low returns. Review campaign strategy.")

    return insights
