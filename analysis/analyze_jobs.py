import pandas as pd


def main():
    df = pd.read_csv('data/final/jobs.csv')

    print('Total jobs:', len(df))

    # Top skills
    skills = df['required_skills'].dropna().str.lower().str.split(',')
    skills = skills.explode().str.strip()
    top_skills = skills.value_counts().head(15)
    print('\nTop skills:')
    print(top_skills)

    print('\nTop locations:')
    print(df['location'].fillna('Unknown').str.strip().value_counts().head(15))

    print('\nTop companies:')
    print(df['company_name'].fillna('Unknown').str.strip().value_counts().head(15))

    entry_level = df[df['job_title'].str.contains('intern|junior|entry', case=False, na=False)]
    print(f'\nEntry-level / intern related roles: {len(entry_level)}')

    print('\nMost common job titles:')
    print(df['job_title'].str.strip().value_counts().head(20))


if __name__ == '__main__':
    main()
