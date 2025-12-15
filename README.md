# 🩺 혈당 계산기

음식 제품의 영양정보를 입력하면 인슐린 주입 총량을 자동으로 계산해주는 웹 애플리케이션입니다.

## ⚠️ 중요 안내

> **이 애플리케이션은 교육 및 참고 목적으로만 사용해야 합니다.**
> 
> 실제 인슐린 투여는 반드시 **의료 전문가와 상담** 후 결정하세요.

---

## 📋 기능

- 영양정보 입력 (탄수화물, 단백질, 지방 등)
- 인슐린 주입량 자동 계산
- 개인별 인슐린 비율 설정 가능
- 계산 히스토리 저장
- 모바일 친화적 UI

---

## 🚀 시작하기

### 필요 조건

- Python 3.8 이상
- pip (Python 패키지 관리자)

### 설치 방법

1. **저장소 클론 또는 다운로드**

```powershell
git clone https://github.com/your-username/blood-sugar-calculator.git
cd blood-sugar-calculator
```

2. **가상환경 생성 및 활성화**

```powershell
# 가상환경 생성
python -m venv venv

# 가상환경 활성화 (Windows PowerShell)
.\venv\Scripts\Activate.ps1
```

3. **의존성 설치**

```powershell
pip install -r requirements.txt
```

4. **애플리케이션 실행**

```powershell
streamlit run app.py
```

5. 브라우저에서 `http://localhost:8501` 접속

---

## 📁 프로젝트 구조

```
blood-sugar-calculator/
│
├── app.py                 # 메인 Streamlit 애플리케이션
├── calculator.py          # 인슐린 계산 로직
├── requirements.txt       # Python 의존성 패키지
├── .gitignore            # Git 제외 파일 목록
└── README.md             # 프로젝트 설명 (현재 파일)
```

---

## 🧮 계산 공식

기본 인슐린 계산 공식:

| 영양소 | 기본 비율 | 설명 |
|--------|-----------|------|
| 탄수화물 | 0.10 단위/g | 혈당에 가장 큰 영향 |
| 단백질 | 0.05 단위/g | 50% 흡수, 지연 효과 |
| 지방 | 0.05 단위/g | 지연 흡수 효과 |

**⚠️ 주의:** 위 비율은 예시이며, 실제 비율은 개인의 인슐린 민감도에 따라 다릅니다.

---

## ⚙️ 개인 설정

사이드바에서 개인의 인슐린 민감도에 맞게 비율을 조정할 수 있습니다:

- 탄수화물 비율: 0.05 ~ 0.20
- 단백질 비율: 0.00 ~ 0.10
- 지방 비율: 0.00 ~ 0.10

---

## 🌐 Streamlit Cloud 배포

1. GitHub에 저장소 푸시
2. [Streamlit Cloud](https://streamlit.io/cloud) 접속
3. GitHub 계정으로 로그인
4. "New app" → 저장소 선택 → "Deploy"

---

## 🧪 테스트

```powershell
# calculator.py 단위 테스트 실행
python calculator.py
```

### 테스트 체크리스트

- [ ] 모든 입력 필드가 정상적으로 작동하는가?
- [ ] 계산 결과가 정확하게 표시되는가?
- [ ] 경고 메시지가 명확하게 보이는가?
- [ ] 모바일 환경에서도 잘 작동하는가?
- [ ] 개인 설정 변경이 계산에 반영되는가?

---

## 📜 면책 조항

이 애플리케이션은 **교육 및 참고 목적**으로만 제공됩니다.

- 계산된 인슐린 양은 개인의 실제 필요량과 다를 수 있습니다.
- 실제 인슐린 투여는 반드시 의료 전문가의 지도 하에 이루어져야 합니다.
- 이 앱의 사용으로 인한 어떠한 건강 문제에 대해서도 책임지지 않습니다.
- 개인별 인슐린 대 탄수화물 비율은 의료 전문가와 상담하여 설정하세요.

---

## 📄 라이선스

MIT License

---

## 🤝 기여하기

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📞 문의

버그 리포트나 기능 요청은 GitHub Issues를 이용해주세요.

---

**항상 건강하세요! 🏥**

