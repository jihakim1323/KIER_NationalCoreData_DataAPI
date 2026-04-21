# ☀️ 태양광 발전량 예측 모델 파이프라인 (End-to-End)

> **Note:** 본 프로젝트는 [KIERREBD/KIER_NationalCoreData_DataAPI](https://github.com/KIERREBD/KIER_NationalCoreData_DataAPI) 저장소를 포크하여 연구 및 학습 목적으로 가공·수정한 버전입니다.


## 📖 프로젝트 개요
공공데이터 API와 위성 기상 데이터를 결합하여 태양광 발전량을 예측하는 시스템입니다. 대전 지역(좌표 36.349, 127.386)의 2021년 데이터를 기반으로 학습되었습니다.

## ⚙️ 설정 방법 (Config)
`config.py`에서 다음 항목을 관리합니다:
1. **Public Data API:** 공공데이터포털 인증키 및 지점 번호
2. **CDS API (ERA5):** ECMWF 데이터 다운로드를 위한 URL 및 API Key
3. **Location:** 대상 발전소의 위경도 좌표

## 📂 데이터 구조
- `solar_energy`: KIER 일사량 데이터 (GHI)
- `solar_power`: KIER 태양광 발전량 (Capacity 1.0으로 정규화됨)
- `ASOS`: 기상청 지상 관측 데이터 (기온, 풍속, 습도 등)

## 📈 모델 성능 (Baseline)
- **NRMSE:** 7.12%
- **nMAE:** 4.41%
- **R²:** 0.4896

## 🚀 실행
```bash
python config.py  # 초기 1회 (CDS API 설정용)
python main_pipeline.py
```

## 해당 프로젝트/한국 공공데이터의 아쉬운 점

1. 플랜트별 예측 - 반드시 그 플랜트에 대한 과거 데이터가 있어야 예측가능하다. 또는 플랜트 크로스 밸리데이션이 부족하다. 
2. 발전소에 대한 상세한 정보 부족 - 각 발전소의 경사각, 방위각, 수명(degradation Rate)등을 알지 못한다.
3. 시간 해상도 1시간 - 1시간 단위 데이터는 너무 거칠어 효율적인 발전량 예측을 위해서는 15분 또는 5분 단위 데이터가 필요하다.
4. 무엇보다 이건 예측은 아니다. 실시간 관측/재분석 데이터를 사용하므로 "하인드캐스트/백테스팅/시뮬레이션" 으로 부르는 게 맞을 것 같다. 
