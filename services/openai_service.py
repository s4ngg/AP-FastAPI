def get_recommendations(categories: list, wishlist: list):
    # Mock 데이터 (추후 OpenAI API 연동 예정)
    mock_result = {
        "recommendedCategories": categories,
        "keywords": ["스킨케어", "보습", "인테리어"] if "뷰티" in categories else ["트렌디", "캐주얼"],
        "reason": f"{', '.join(categories)} 카테고리 기반 맞춤 추천입니다."
    }
    return mock_result