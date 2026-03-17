def recommend_jobs(scores, jobs_df):
    results = []

    for i, score in enumerate(scores):
        results.append((jobs_df.iloc[i]['job_title'], score))

    results = sorted(results, key=lambda x: x[1], reverse=True)

    return results[:5]