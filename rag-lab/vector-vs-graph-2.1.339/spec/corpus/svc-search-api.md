# 검색 API (search-api)
최종 수정: 2026-05-28

검색 API(`search-api`)는 검색어를 받아 상품 목록을 돌려준다. 검색추천팀이 소유한다.

검색 결과는 `search-cluster`에서 조회한다. 성인 인증이 필요한 상품을 거르기 위해 회원 인증(`member-auth`)을 호출한다.
