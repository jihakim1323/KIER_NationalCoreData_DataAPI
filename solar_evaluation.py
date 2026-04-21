import numpy as np
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

def calculate_advanced_metrics(y_true, y_pred, capacity=1000):
    """
    태양광 발전량 예측에 특화된 고급 평가 지표를 계산합니다.
    
    Args:
        y_true (array-like): 실제 발전량 배열
        y_pred (array-like): 예측 발전량 배열
        capacity (float): 태양광 발전소의 설비 용량 (kW). 기본값은 1000kW (1MW)
        
    Returns:
        dict: 다양한 평가 지표가 포함된 딕셔너리
    """
    # 기본 지표
    rmse = np.sqrt(mean_squared_error(y_true, y_pred))
    mae = mean_absolute_error(y_true, y_pred)
    r2 = r2_score(y_true, y_pred)
    
    # 태양광 특화 고급 지표
    # 1. NRMSE (Normalized RMSE): 설비 용량 대비 오차 (일반적으로 태양광 예측 성능 평가의 핵심 지표)
    nrmse = (rmse / capacity) * 100 if capacity > 0 else 0
    
    # 2. nMAE (Normalized MAE): 설비 용량 대비 절대 오차
    nmae = (mae / capacity) * 100 if capacity > 0 else 0
    
    # 3. MBE (Mean Bias Error): 예측 모델의 편향성. 양수면 과대예측, 음수면 과소예측을 의미
    mbe = np.mean(y_pred - y_true)
    
    # 4. CVRMSE (Coefficient of Variation of RMSE): RMSE를 실제값의 평균으로 나눈 값
    mean_true = np.mean(y_true)
    cvrmse = (rmse / mean_true) * 100 if mean_true > 0 else 0
    
    # 5. FS (Forecast Skill): Persistence 모델(간단한 과거값 사용 모델) 대비 성능 개선율
    # (여기서는 생략하고 핵심 지표에 집중)
    
    return {
        'RMSE': rmse,
        'MAE': mae,
        'R2': r2,
        'NRMSE(%)': nrmse,
        'nMAE(%)': nmae,
        'MBE': mbe,
        'CVRMSE(%)': cvrmse
    }

def print_evaluation_summary(metrics_dict, model_name="Model"):
    """
    평가 지표 결과를 깔끔하게 출력합니다.
    """
    print(f"\n{'-'*50}")
    print(f"[{model_name}] 태양광 발전 예측 성능 평가 결과")
    print(f"{'-'*50}")
    print(f"1. 기본 지표")
    print(f"   - RMSE : {metrics_dict['RMSE']:.4f}")
    print(f"   - MAE  : {metrics_dict['MAE']:.4f}")
    print(f"   - R²   : {metrics_dict['R2']:.4f}")
    print(f"2. 태양광 특화 고급 지표 (Capacity 기준)")
    print(f"   - NRMSE: {metrics_dict['NRMSE(%)']:.2f}% (설비 용량 대비 RMSE 오차율)")
    print(f"   - nMAE : {metrics_dict['nMAE(%)']:.2f}% (설비 용량 대비 MAE 오차율)")
    print(f"   - MBE  : {metrics_dict['MBE']:.4f} (양수: 과대예측, 음수: 과소예측 편향)")
    print(f"   - CVRMSE:{metrics_dict['CVRMSE(%)']:.2f}% (실제값 평균 대비 RMSE 오차율)")
    print(f"{'-'*50}\n")
