import os
import pandas as pd
import numpy as np
import lightgbm as lgb
import warnings
import concurrent.futures
import config

# 프로젝트 내 모듈 임포트
from download_solar_data_KIER import download_target_annual_data, API_TYPE_SOLAR_ENERGY, API_TYPE_SOLAR_POWER
from download_asos_data_KMA import download_asos_data_by_station
from download_era5_data_ECMWF import download_era5_data
from example_estimation_solar_power import prepare_model_data, get_feature_columns
from solar_evaluation import calculate_advanced_metrics, print_evaluation_summary
from solar_visualization import plot_prediction_time_series, plot_prediction_scatter

warnings.filterwarnings('ignore')

def download_data_pipeline():
    """데이터 다운로드를 병렬로 수행합니다."""
    print("\n[Step 1] 설정 파일을 통한 병렬 데이터 다운로드 시작...")
    
    service_key = config.PUBLIC_DATA_SERVICE_KEY
    lat, lon = config.TARGET_LAT, config.TARGET_LON
    stn_id = config.ASOS_STN_ID

    def download_kier_energy():
        print("-> [KIER] 태양에너지(일사량) 다운로드 시작...")
        download_target_annual_data(API_TYPE_SOLAR_ENERGY, [2021, 2022], lat=lat, lon=lon)

    def download_kier_power():
        print("-> [KIER] 태양광 발전량 예측정보 다운로드 시작...")
        download_target_annual_data(API_TYPE_SOLAR_POWER, [2021], lat=lat, lon=lon)

    def download_kma_asos():
        print("-> [KMA] 기상청 ASOS 데이터 다운로드 시작...")
        download_asos_data_by_station(stn_id=stn_id, years=[2021, 2022])

    with concurrent.futures.ThreadPoolExecutor() as executor:
        executor.submit(download_kier_energy)
        executor.submit(download_kier_power)
        executor.submit(download_kma_asos)

def run_pipeline():
    print("="*60)
    print(" ☀️ 태양광 발전량 예측 엔드투엔드(End-to-End) 파이프라인")
    print("="*60)
    
    # 1. 실제 데이터 다운로드 수행
    download_data_pipeline()
    
    print("\n[Step 2] 데이터 준비 및 모델 학습 중...")
    full_df = prepare_model_data(2021, config.ASOS_STN_ID)
    
    if full_df.empty:
        print("\n[오류] 사용할 수 있는 데이터가 없습니다.")
        return
        
    feature_cols = get_feature_columns()
    full_df = full_df.dropna(subset=feature_cols + ['pvAmt']).copy()
    
    split_idx = int(len(full_df) * 0.8)
    train_df = full_df.iloc[:split_idx]
    test_df = full_df.iloc[split_idx:]
    
    X_train = train_df[feature_cols]
    y_train = train_df['pvAmt']
    X_test = test_df[feature_cols]
    y_test = test_df['pvAmt']
    
    print(f"\n[Step 3] LightGBM 모델 학습 중... (Train: {len(X_train)}행, Test: {len(X_test)}행)")
    
    lgb_model = lgb.LGBMRegressor(n_estimators=200, random_state=42)
    lgb_model.fit(X_train, y_train)
    y_pred = lgb_model.predict(X_test)
    y_pred = np.clip(y_pred, 0, None)
    
    print("\n[Step 4] 예측 성능 평가 (고급 지표 적용)")
    metrics = calculate_advanced_metrics(y_test.values, y_pred, capacity=1.0)
    print_evaluation_summary(metrics, model_name="LightGBM")
    
    print("\n[Step 5] 결과 시각화 생성 중...")
    plot_prediction_time_series(y_test.values, y_pred, model_name="LightGBM")
    plot_prediction_scatter(y_test.values, y_pred, model_name="LightGBM")

if __name__ == "__main__":
    run_pipeline()
