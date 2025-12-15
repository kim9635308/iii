"""
혈당 계산기 - 인슐린 계산 모듈
================================
영양소 정보를 기반으로 인슐린 주입량을 계산합니다.

⚠️ 주의: 이 계산기는 참고용입니다. 
실제 인슐린 투여는 반드시 의료 전문가와 상담하세요.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class InsulinResult:
    """인슐린 계산 결과를 담는 데이터 클래스"""
    total: float
    from_carb: float
    from_protein: float
    from_fat: float


def calculate_insulin(
    carbohydrate: float,
    protein: float,
    fat: float,
    carb_ratio: float = 0.1,
    protein_ratio: float = 0.05,
    fat_ratio: float = 0.05
) -> InsulinResult:
    """
    영양소를 기반으로 인슐린 단위 계산
    
    Parameters
    ----------
    carbohydrate : float
        탄수화물 양 (g)
    protein : float
        단백질 양 (g)
    fat : float
        지방 양 (g)
    carb_ratio : float, optional
        탄수화물 1g당 인슐린 단위 (기본값: 0.1)
    protein_ratio : float, optional
        단백질 1g당 인슐린 단위 (기본값: 0.05)
    fat_ratio : float, optional
        지방 1g당 인슐린 단위 (기본값: 0.05)
    
    Returns
    -------
    InsulinResult
        계산된 인슐린 단위 (총량 및 각 영양소별 기여량)
    
    Raises
    ------
    ValueError
        음수 값이 입력된 경우
    
    Examples
    --------
    >>> result = calculate_insulin(30, 10, 5)
    >>> print(result.total)
    3.75
    """
    # 입력값 검증
    if carbohydrate < 0 or protein < 0 or fat < 0:
        raise ValueError("영양소 값은 0 이상이어야 합니다.")
    
    if carb_ratio < 0 or protein_ratio < 0 or fat_ratio < 0:
        raise ValueError("비율 값은 0 이상이어야 합니다.")
    
    # 각 영양소별 인슐린 계산
    insulin_from_carb = carbohydrate * carb_ratio
    insulin_from_protein = protein * protein_ratio
    insulin_from_fat = fat * fat_ratio
    
    # 총 인슐린
    total_insulin = insulin_from_carb + insulin_from_protein + insulin_from_fat
    
    return InsulinResult(
        total=round(total_insulin, 2),
        from_carb=round(insulin_from_carb, 2),
        from_protein=round(insulin_from_protein, 2),
        from_fat=round(insulin_from_fat, 2)
    )


def validate_nutrition_input(
    total_content: float,
    carbohydrate: float,
    sugar: float,
    protein: float,
    fat: float,
    trans_fat: float,
    saturated_fat: float
) -> Optional[str]:
    """
    영양정보 입력값의 논리적 타당성 검증
    
    Returns
    -------
    Optional[str]
        오류 메시지 (문제가 없으면 None)
    """
    # 당류는 탄수화물의 일부
    if sugar > carbohydrate:
        return "당류는 탄수화물보다 클 수 없습니다."
    
    # 트랜스지방과 포화지방은 지방의 일부
    if trans_fat + saturated_fat > fat:
        return "트랜스지방 + 포화지방은 총 지방보다 클 수 없습니다."
    
    # 영양소 합이 총 내용량보다 클 수 없음 (대략적 검증)
    total_nutrients = carbohydrate + protein + fat
    if total_nutrients > total_content * 1.1:  # 10% 여유
        return "영양소 합이 총 내용량을 초과합니다. 입력값을 확인해주세요."
    
    return None


# 테스트 코드
if __name__ == "__main__":
    # 기본 테스트
    result = calculate_insulin(30, 10, 5)
    print(f"테스트 결과:")
    print(f"  - 탄수화물 30g, 단백질 10g, 지방 5g")
    print(f"  - 총 인슐린: {result.total} 단위")
    print(f"  - 탄수화물 기반: {result.from_carb} 단위")
    print(f"  - 단백질 기반: {result.from_protein} 단위")
    print(f"  - 지방 기반: {result.from_fat} 단위")
    
    # 사용자 정의 비율 테스트
    custom_result = calculate_insulin(30, 10, 5, carb_ratio=0.15)
    print(f"\n사용자 정의 비율 테스트 (탄수화물 비율 0.15):")
    print(f"  - 총 인슐린: {custom_result.total} 단위")

