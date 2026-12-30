document = """
ABC Tech는 2026년 서울에서
생성형 AI 기반 문서 분석 서비스를 출시했다.

이 서비스는 LLM을 활용하여
기업 문서를 자동으로 요약하고
주요 정보를 추출한다.
"""

summary_prompt = f"""
다음 문서를 3문장으로 요약하세요.

문서:
{document}
"""

keyword_prompt = f"""
다음 문서에서 핵심 키워드 3개를 추출하세요.
키워드만 출력하세요.

문서:
{document}
"""

title_prompt = f"""
다음 문서에 적합한 제목을 하나 생성하세요.
제목만 출력하세요.

문서:
{document}
"""

extraction_prompt = f"""
다음 문서에서 회사명, 지역, 기술을 추출하세요.

문서:
{document}
"""

