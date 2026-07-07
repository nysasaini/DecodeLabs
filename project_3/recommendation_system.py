# ==========================================
# AI Learning Resource Recommendation System
# Project 3 - DecodeLabs
# ==========================================

# Recommendation Database
resources = [
    {
        "title": "Python for Everybody",
        "level": "beginner",
        "domain": "ai",
        "style": "practice"
    },
    {
        "title": "Machine Learning Crash Course",
        "level": "beginner",
        "domain": "ai",
        "style": "videos"
    },
    {
        "title": "Deep Learning Specialization",
        "level": "advanced",
        "domain": "ai",
        "style": "videos"
    },
    {
        "title": "HTML & CSS Crash Course",
        "level": "beginner",
        "domain": "web",
        "style": "practice"
    },
    {
        "title": "JavaScript Complete Guide",
        "level": "intermediate",
        "domain": "web",
        "style": "practice"
    },
    {
        "title": "Pandas for Data Analysis",
        "level": "beginner",
        "domain": "data science",
        "style": "practice"
    },
    {
        "title": "Data Science Handbook",
        "level": "intermediate",
        "domain": "data science",
        "style": "books"
    },
    {
        "title": "Cyber Security Fundamentals",
        "level": "beginner",
        "domain": "cyber security",
        "style": "videos"
    },
    {
        "title": "Ethical Hacking Bootcamp",
        "level": "advanced",
        "domain": "cyber security",
        "style": "practice"
    }
]

print("=" * 60)
print("      AI LEARNING RESOURCE RECOMMENDATION SYSTEM")
print("=" * 60)

while True:

    print("\nChoose your preferences:")

    level = input("Skill Level (Beginner/Intermediate/Advanced): ").lower()
    domain = input("Domain (AI/Web/Data Science/Cyber Security): ").lower()
    style = input("Learning Style (Videos/Books/Practice): ").lower()

    best_score = 0
    best_resources = []

    # Compare user preferences with every resource
    for resource in resources:

        score = 0

        if resource["level"] == level:
            score += 1

        if resource["domain"] == domain:
            score += 1

        if resource["style"] == style:
            score += 1

        # Keep only the highest matching resources
        if score > best_score:
            best_score = score
            best_resources = [resource]

        elif score == best_score:
            best_resources.append(resource)

    print("\n" + "=" * 60)

    if best_score == 0:
        print("No matching recommendations found.")
    else:
        print("Recommended Learning Resources:\n")

        for item in best_resources:
            print(f"📘 {item['title']}")

        print(f"\nSimilarity Score: {best_score}/3")

    print("=" * 60)

    again = input("\nDo you want another recommendation? (yes/no): ").lower()

    if again != "yes":
        print("\nThank you for using the Recommendation System!")
        break