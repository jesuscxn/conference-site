
from datetime import datetime, timedelta

events = [
    {
        "id": 1,
        "title": "Keynote: The Future of Cloud Computing",
        "speakers": [
            {"first_name": "Sundar", "last_name": "Pichai", "linkedin": "https://www.linkedin.com/in/sundarpichai/"}
        ],
        "category": "Keynote",
        "description": "Join us for an inspiring keynote on how Google Cloud is shaping the future of technology.",
        "time": "09:00 AM"
    },
    {
        "id": 2,
        "title": "Mastering Kubernetes on GKE",
        "speakers": [
            {"first_name": "Alice", "last_name": "Johnson", "linkedin": "https://www.linkedin.com/in/alice-johnson"},
            {"first_name": "Bob", "last_name": "Smith", "linkedin": "https://www.linkedin.com/in/bob-smith"}
        ],
        "category": "Infrastructure",
        "description": "Deep dive into GKE features, best practices, and security configurations.",
        "time": "10:00 AM"
    },
    {
        "id": 3,
        "title": "Serverless Architectures with Cloud Run",
        "speakers": [
            {"first_name": "Charlie", "last_name": "Davis", "linkedin": "https://www.linkedin.com/in/charlie-davis"}
        ],
        "category": "Serverless",
        "description": "Learn how to build scalable and cost-effective applications using Cloud Run.",
        "time": "11:00 AM"
    },
    {
        "id": 4,
        "title": "BigQuery for Data Warehousing",
        "speakers": [
            {"first_name": "Diana", "last_name": "Evans", "linkedin": "https://www.linkedin.com/in/diana-evans"}
        ],
        "category": "Data & Analytics",
        "description": "Unlock insights from your data with BigQuery's powerful analytics capabilities.",
        "time": "12:00 PM"
    },
    {
        "id": "lunch",
        "title": "Lunch Break",
        "speakers": [],
        "category": "Break",
        "description": "Enjoy a delicious lunch and network with other attendees.",
        "time": "01:00 PM"
    },
    {
        "id": 5,
        "title": "AI & ML on Google Cloud using Vertex AI",
        "speakers": [
            {"first_name": "Evan", "last_name": "Foster", "linkedin": "https://www.linkedin.com/in/evan-foster"},
            {"first_name": "Fiona", "last_name": "Green", "linkedin": "https://www.linkedin.com/in/fiona-green"}
        ],
        "category": "AI/ML",
        "description": "Build, deploy, and scale machine learning models faster with Vertex AI.",
        "time": "02:00 PM"
    },
    {
        "id": 6,
        "title": "Securing Your Cloud Environment",
        "speakers": [
            {"first_name": "George", "last_name": "Harris", "linkedin": "https://www.linkedin.com/in/george-harris"}
        ],
        "category": "Security",
        "description": "Best practices for identity management, network security, and data protection.",
        "time": "03:00 PM"
    },
    {
        "id": 7,
        "title": "Modernizing Legacy Apps with Anthos",
        "speakers": [
            {"first_name": "Hannah", "last_name": "White", "linkedin": "https://www.linkedin.com/in/hannah-white"}
        ],
        "category": "Hybrid Cloud",
        "description": "Strategy for modernizing applications across on-premises and cloud environments.",
        "time": "04:00 PM"
    },
    {
        "id": 8,
        "title": "Closing Remarks & Networking",
        "speakers": [
            {"first_name": "Ian", "last_name": "King", "linkedin": "https://www.linkedin.com/in/ian-king"}
        ],
        "category": "Closing",
        "description": "Wrap up the day with closing thoughts and a networking session.",
        "time": "05:00 PM"
    }
]

conference_info = {
    "date": (datetime.now() + timedelta(days=30)).strftime("%B %d, %Y"),
    "location": "Moscone Center, San Francisco, CA"
}
