import matplotlib.pyplot as plt
import seaborn as sns
import os
import pandas as pd

# 한글 폰트 설정 (Mac 환경을 고려한 설정)
plt.rcParams['font.family'] = 'AppleGothic'
plt.rcParams['axes.unicode_minus'] = False

def create_results_dir(dir_name="results"):
    """결과 저장용 디렉토리를 생성합니다."""
    if not os.path.exists(dir_name):
        os.makedirs(dir_name)
    return dir_name

def plot_time_series(dates, y_true, y_pred, model_name="Model", save_dir="results", start_idx=0, end_idx=168):
    """
    시계열 비교 그래프를 그리고 저장합니다 (기본값: 일주일(168시간) 분량 확대).
    
    Args:
        dates: datetime 배열
        y_true: 실제 발전량
        y_pred: 예측 발전량
        model_name: 모델 이름
        save_dir: 저장할 디렉토리
        start_idx: 시각화 시작 인덱스
        end_idx: 시각화 종료 인덱스
    """
    create_results_dir(save_dir)
    
    # 데이터 크기에 맞춰 인덱스 조정
    if len(dates) < end_idx:
        end_idx = len(dates)
        
    dates_subset = dates[start_idx:end_idx]
    y_true_subset = y_true[start_idx:end_idx]
    y_pred_subset = y_pred[start_idx:end_idx]
    
    plt.figure(figsize=(15, 6))
    plt.plot(dates_subset, y_true_subset, label='실제 발전량 (Actual)', color='blue', alpha=0.7, linewidth=2)
    plt.plot(dates_subset, y_pred_subset, label=f'예측 발전량 ({model_name})', color='orange', alpha=0.9, linestyle='--', linewidth=2)
    
    plt.title(f'{model_name} - 태양광 발전량 예측 시계열 비교 (Sample)', fontsize=16)
    plt.xlabel('시간 (Time)', fontsize=12)
    plt.ylabel('발전량 (Power)', fontsize=12)
    plt.legend(fontsize=12)
    plt.grid(True, linestyle=':', alpha=0.6)
    plt.tight_layout()
    
    save_path = os.path.join(save_dir, f"{model_name}_timeseries.png")
    plt.savefig(save_path, dpi=300)
    plt.close()
    
    return save_path

def plot_scatter(y_true, y_pred, model_name="Model", save_dir="results"):
    """
    실제값과 예측값의 산점도를 그리고 저장합니다.
    """
    create_results_dir(save_dir)
    
    plt.figure(figsize=(8, 8))
    sns.scatterplot(x=y_true, y=y_pred, alpha=0.5, color='teal')
    
    # 기준선 (y=x)
    max_val = max(max(y_true), max(y_pred))
    min_val = min(min(y_true), min(y_pred))
    plt.plot([min_val, max_val], [min_val, max_val], 'r--', linewidth=2, label='완벽한 예측 (y=x)')
    
    plt.title(f'{model_name} - 실제 발전량 vs 예측 발전량 산점도', fontsize=16)
    plt.xlabel('실제 발전량 (Actual)', fontsize=12)
    plt.ylabel('예측 발전량 (Predicted)', fontsize=12)
    plt.legend(fontsize=12)
    plt.grid(True, linestyle=':', alpha=0.6)
    plt.tight_layout()
    
    save_path = os.path.join(save_dir, f"{model_name}_scatter.png")
    plt.savefig(save_path, dpi=300)
    plt.close()
    
    return save_path
