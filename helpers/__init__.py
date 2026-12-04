# __init__.py --> “helpers는 패키지다”라고 표시하는 역할

import os           # 운영체제 및 파일/폴더 제어
import glob as gl   # 특정 패턴의 파일 경로 검색
from matplotlib import font_manager as fm
from matplotlib import pyplot as plt
from pathlib import Path

# ------------------------------------------------------
# 내보낼 모듈 import
# ------------------------------------------------------
from . import my_qtcheck
from . import my_plot

# ------------------------------------------------------
# 한글 폰트 설정
# ------------------------------------------------------
# 모듈의 현재 위치
MODULE_DIR = Path(__file__).resolve().parent

# 한글을 지원하는 폰트 파일의 경로
fpath = f"{MODULE_DIR}/fonts"
font_files = gl.glob(os.path.join(fpath, "*.ttf"))  # 폰트 파일 검색

for f in font_files:
    fm.fontManager.addfont(f)               # 폰트 등록
    fprop = fm.FontProperties(fname = f)    # 폰트의 속성을 읽어옴
    fname = fprop.get_name()                # 해당 .ttf의 실제 폰트명 가져옴
    plt.rcParams['font.family'] = fname     # 기본 글꼴으로 설정

# ------------------------------------------------------
# 그래프 기본 설정
# ------------------------------------------------------
my_dpi = 200
plt.rcParams['font.size'] = 12
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['figure.dpi'] = my_dpi 
plt.rcParams['savefig.dpi'] = my_dpi
plt.rcParams['lines.linewidth'] = 2
plt.rcParams['axes.axisbelow'] = True
