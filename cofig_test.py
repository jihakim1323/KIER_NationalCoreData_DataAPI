import os

# ==========================================
# 1. 공공데이터포털 (KIER, 기상청 ASOS) 설정
# ==========================================
# 공공데이터포털(data.go.kr)에서 발급받은 'Encoding 인증키'를 입력하세요.
PUBLIC_DATA_SERVICE_KEY = "YOUR_PUBLIC_DATA_ENCODING_KEY_HERE"

# ==========================================
# 2. ECMWF ERA5 (CDS API) 설정
# ==========================================
# CDS(climate.copernicus.eu) API URL 및 Personal Access Token(UID:Key)을 입력하세요.
CDS_API_URL = 'https://cds.climate.copernicus.eu/api'
CDS_API_KEY = 'YOUR_CDS_API_KEY_HERE'

def setup_cds_api():
    """사용자 홈 디렉토리에 .cdsapirc 파일을 생성합니다."""
    rc_path = os.path.join(os.path.expanduser("~"), ".cdsapirc")
    content = f"url: {CDS_API_URL}\nkey: {CDS_API_KEY}"
    try:
        with open(rc_path, "w") as f:
            f.write(content)
        print(f"[Config] CDS API 설정 완료: {rc_path}")
    except Exception as e:
        print(f"[Config] CDS API 설정 실패: {e}")

# ==========================================
# 3. 프로젝트 위치 및 대상지 설정
# ==========================================
# 예측하고자 하는 발전소의 위치 정보와 기상청 지점 번호를 설정하세요.
TARGET_LAT = 36.349  # 예: 대전 위도
TARGET_LON = 127.386 # 예: 대전 경도
ASOS_STN_ID = 133    # 예: 대전 기상청 지점번호 (133)

DATA_DIR = "data"
RESULTS_DIR = "results"

# 필요한 디렉토리 생성
for d in [DATA_DIR, RESULTS_DIR]:
    os.makedirs(d, exist_ok=True)

if __name__ == "__main__":
    # 사용자가 직접 실행할 때만 CDS API 설정 파일을 생성합니다.
    print("API 키를 모두 입력한 후 실행해 주세요.")
    # setup_cds_api() 
