from matplotlib import pyplot as plt


# ----------------------------------------------------------------
def init(width=1280, height=640, rows=1, cols=1,
         title=None, xlabel=None, ylabel=None, grid=True, twinx=False):
        """
        그래프의 크기와 dpi를 설정하여 fig와 ax 객체를 반환하는 함수


        Parameters:
            - width: 그래프의 가로 크기
            - height: 그래프의 세로 크기
            - rows: 그래프의 행 수
            - cols: 그래프의 열 수
            - title: 그래프의 제목 (기본값: None)
            - xlabel: x축 레이블 (기본값: None)
            - ylabel: y축 레이블 (기본값: None)
            - grid: 그래프에 그리드를 표시할지 여부 (기본값: None)


        Returns:
            - fig: 생성된 Figure 객체
            - ax: 생성된 Axes 객체 또는 Axes 배열
        """


        my_figsize = ((width / 100) * cols, (height / 100) * rows)
        fig, ax = plt.subplots(rows, cols, figsize=my_figsize, dpi=200)


        if rows > 1 or cols > 1:
            ax = ax.flatten()   # 2차원 배열을 1차원으로 평탄화하여 반복 처리
            fig.suptitle(title, fontsize=32, fontweight=500)
            for a in ax:
                a.grid(grid, alpha=0.5)


        else:
            ax.grid(grid, alpha=0.5)
       
            if title:
                ax.set_title(title, fontsize=24, fontweight=500, pad=15)
            if xlabel:
                ax.set_xlabel(xlabel, fontsize=16, fontweight=400, labelpad=5)
            if ylabel:
                ax.set_ylabel(ylabel, fontsize=16, fontweight=400, labelpad=5)


        if twinx:
            ax_right = ax.twinx()
            ax = (ax, ax_right)


        return fig, ax


def show(save_path=None):
    """
    그래프를 화면에 표시하는 함수


    Parameters:
    - grid: 그리드를 표시할지 여부 (기본값: True)
    - save_path: 그래프를 지정할 파일 경로. None이면 저장하지 않음
    """
           
    if save_path:
       plt.savefig(save_path)


    plt.tight_layout()
    plt.show()
    plt.close()




import seaborn as sb


def lineplot(data=None, x=None, y=None, hue=None,
             title=None, xlabel=None, ylabel=None,
             color=None, linewidth=2.0, linestyle="-", palette=None,
             marker=None, markersize=None, markeredgewidth=None,
             markeredgecolor=None, markerfacecolor=None,
             width=1280, height=640, save_path=None,
             ax=None, **params):
    """
    선 그래프를 그린다.


    Args:
        data: 시각화할 데이터
        x: x축 컬럼명 혹은 x축 값 시퀀스
        y: y축 컬럼명 혹은 y축 값 시퀀스
        hue: 범주 구분 컬럼명
        title: 그래프 제목
        xlabel: x축 레이블
        ylabel: y축 레이블
        color: 선 색상
        linewidth: 선 굵기
        linestyle: 선 스타일
        palette: 색상 팔레트 이름
        marker: 마커 모양
        markersize: 마커 크기
        markeredgewidth: 마커 테두리 두께
        markeredgecolor: 마커 테두리 색상
        markerfacecolor: 마커 배경 색상
        width: 캔버스 가로 픽셀
        height: 캔버스 세로 픽셀
        save_path: 이미지 저장 경로
    """


    # 그래프 초기화
    fig = None
    if ax is None:
        fig, ax = init(width=width, height=height, title=title, xlabel=xlabel, ylabel=ylabel)


    # 선 그래프 그리기
    sb.lineplot(data=data, x=x, y=y, hue=hue, color=color,
                linewidth=linewidth, linestyle=linestyle,
                palette=palette, marker=marker, markersize=markersize,
                markeredgewidth=markeredgewidth, markeredgecolor=markeredgecolor,
                markerfacecolor=markerfacecolor,
                ax=ax, **params)


    # 그래프 표시
    if fig is not None:
        show(save_path=save_path)



def kdeplot(data=None, x=None, hue=None, meanline=False,
             title=None, xlabel=None, ylabel=None,
             fill=False, linewidth=2.0, palette=None,  
             width=1280, height=640, save_path=None,
             ax=None, **params):


    """
    단변량 커널 밀도 그래프를 그린다. 평균선은 hue가 설정된 경우 지원하지 않는다


    Args:
        data: 시각화할 데이터
        x: x축 컬럼명 혹은 x축 값 시퀀스
        hue: 범주형 변수 이름 (기본값 None)
        meanline: 평균선 표시 여부
        title: 그래프 제목
        xlabel: x축 레이블
        ylabel: y축 레이블
        fill: 면적 채우기 여부
        linewidth: 선 굵기
        palette: 색상 팔레트 이름
        width: 캔버스 가로 픽셀
        height: 캔버스 세로 픽셀
        save_path: 이미지 저장 경로
    """
    # 그래프 초기화
    fig = None
    if ax is None:
        fig, ax = init(width=width, height=height, title=title,
                   xlabel=xlabel, ylabel=ylabel)


    # 단변량 커널밀도 그래프 그리기
    sb.kdeplot(data=data, x=x, hue=hue, fill=fill, linewidth=linewidth,
               palette=palette, ax=ax, **params)


    # 평균선 표시
    if meanline:
        y_max = ax.get_ylim()[1]


        if hue is None:
            mv = data[x].mean()
            ax.axvline(x=mv, color="red", linestyle="--", linewidth=linewidth*0.5)
            ax.text(x=mv+0.05, y=y_max*0.95,
                    s=f"Mean: {mv:.2f}", color="red", fontsize=14, ha="center")
        else:
            # hue 범주별 평균선 표시 (kdeplot이 그린 라인의 색상과 일치시킴)
            categories = list(data[hue].unique())
            # 팔레트에서 범주의 수에 맞는 색상값 추출
            colors = sb.color_palette(palette, n_colors=len(categories))


            # 각 범주에 대해 평균선 표시
            for i, cat in enumerate(categories):
                mv = data.loc[data[hue] == cat, x].mean()
                ax.axvline(x=mv, color=colors[i], linestyle="--", linewidth=linewidth*0.5)
                ax.text(x=mv+0.05, y=y_max * (0.95 - i * 0.07),
                        s=f"{cat} Mean: {mv:.2f}", color=colors[i], fontsize=14, ha="center")


    # 그래프 표시
    if fig is not None:
        show(save_path=save_path)




import numpy as np


def histplot(data=None, x=None, bins="auto", hue=None,
             title=None, xlabel=None, ylabel=None,
             linewidth=2.0, palette=None, kde=False,
             width=1280, height=640, save_path=None,
             ax=None, **params):
    """
    히스토그램을 그린다


    Args:
        data: 시각화할 데이터
        x: 히스토그램 대상 컬럼명
        bins: 구간 수 또는 경계
        hue: 범주 컬럼명
        title: 그래프 제목
        xlabel: x축 레이블
        ylabel: y축 레이블
        linewidth: 선 굵기
        palette: 색상 팔레트 이름
        kde: 커널 밀도 그래프를 겹쳐 그릴지 여부
        width: 캔버스 가로 픽셀
        height: 캔버스 세로 픽셀
        save_path: 이미지 저장 경로
    """


    # 그래프 초기화
    fig = None
    if ax is None:
        fig, ax = init(width=width, height=height, title=title, xlabel=xlabel, ylabel=ylabel)


    # 구간 산정
    if isinstance(bins, int):
         hist, bins = np.histogram(data[x], bins=bins)
         bins = np.round(bins, 1)
         ax.set_xticks(bins, bins)
    elif isinstance(bins, (list, np.ndarray)):
         ax.set_xticks(bins, bins)


    # 히스토그램 그리기
    sb.histplot(data=data, x=x, hue=hue, linewidth=linewidth,
                palette=palette, kde=kde, bins=bins,
                ax=ax, **params)


    # 그래프 표시
    if fig is not None:
        show(save_path=save_path)




def _resolve_hue(cat_axis, hue=None, palette=None):
    """
    범주형 그래프 (boxplot, violinplot, barplot, countplot)의 hue 관련 인자를 결정한다


    범주축을 기준으로 다음 두 경우를 처리한다
    - hue 없이 palette만 지정: 범주축을 hue로 삼아 범주별 색상을 적용
    - hue가 범주축과 동이(중복): 외부에서 hue=x로 호출된 경우
    두 경우 모두 hue가 범주축과 같으므로, 그래프가 쪼개지지 않게 끄고 범례도 숨긴다


    Args:
        cat_axis: 범주축 컬럼명 (세로형이면 x, 가로형이면 y)
        hue: 범주 구분 컬럼명
        palette: 색상 팔레트 이름


    Returns:
        - hue: seaborn에 전달할 hue 값
        - dodge: seaborn에 전달할 dodge 값
        - legend: seaborn에 전달할 legend 값
    """
    if hue is None and palette is not None:
         return cat_axis, False, False


    if hue is not None and hue == cat_axis:
         return hue, False, False


    return hue, "auto", "auto"




def boxplot(data=None, x=None, y=None, hue=None, orient=None, palette=None,
            order=None, title=None, xlabel=None, ylabel=None,
            width=1280, height=640, save_path=None,
            ax=None, **params):
    """
    BoxPlot을 그린다


    Args:
        data: 시각화할 데이터
        x: x축 범주 컬럼명
        y: y축 값 컬럼명
        hue: 범주 구분 컬럼명
        orient: boxplot 방향 (None, 'v' or 'h')
        palette: 색상 팔레트 이름
        order: boxplot 순서를 의미하는 연속형 자료형
        title: 그래프 제목
        xlabel: x축 레이블
        ylabel: y축 레이블
        linewidth: 선 굵기
        width: 캔버스 가로 픽셀
        height: 캔버스 세로 픽셀
        save_path: 이미지 저장 경로
    """
    # 그래프 초기화
    fig = None
    if ax is None:
        fig, ax = init(width=width, height=height, title=title,
                   xlabel=xlabel, ylabel=ylabel)


    # 범주축과 hue가 겹치는 경우 상자가 쪼개지지 않도록 처리
    hue, dodge, legend = _resolve_hue(x if orient != 'h' else y,
                                      hue=hue, palette=palette)


    # boxplot 그리기
    sb.boxplot(data=data, x=x, y=y, hue=hue, orient=orient, palette=palette, order=order, dodge=dodge, legend=legend,
               ax=ax, **params)


    # 그래프 표시
    if fig is not None:
        show(save_path=save_path)




def violinPlot(data=None, x=None, y=None, hue=None, orient=None,
               palette=None, title=None, xlabel=None, ylabel=None,
               width=1280, height=640, save_path=None,
               ax=None, **params):
    """
    바이올린 플롯을 그린다


    Args:
        data: 시각화할 데이터
        x: x축 범주 컬럼명
        y: y축 값 컬럼명
        hue: 범주 구분 컬럼명 (categorical varibales)
        orient: violinplot 방향 (None, 'v' or 'h')
        palette: 색상 팔레트 이름
        title: 그래프 제목
        xlabel: x축 레이블
        ylabel: y축 레이블
        linewidth: 선 굵기
        width: 캔버스 가로 픽셀
        height: 캔버스 세로 픽셀
        save_path: 이미지 저장 경로
    """
    # 그래프 초기화
    fig = None
    if ax is None:
        fig, ax = init(width=width, height=height, title=title,
                   xlabel=xlabel, ylabel=ylabel)


    # 범주축과 hue가 겹치는 경우 막대가 쪼개지지 않도록 처리
    hue, dodge, legend = _resolve_hue(x if orient != 'h' else y, hue=hue, palette=palette)
                                    # if orient != 'h': orient를 가로형으로 지정하면
                                        # cat_axis = x  그래프도 가로형
                                    # else:  orient를 세로형으로 지정하거나 지정하지 않으면
                                        # cat_axis = y  그래프도 세로형


    # 바이올린 플롯 그리기
    sb.violinplot(data=data, x=x, y=y, hue=hue, orient=orient, palette=palette, dodge=dodge, legend=legend, ax=ax, **params)


    # 그래프 표시
    if fig is not None:
        show(save_path=save_path)




def heatmap(data=None, annot=True, fmt="0.2f", linewidth=0.5, palette=None,
            title=None, xlabel=None, ylabel=None,
            width=1280, height=640, save_path=None,
            ax=None, **params):
    """
    히트맵을 그린다


    Args:
        data: 시각화할 데이터 (2차원 배열 또는 DataFrame)
        annot: 셀에 값 표시 여부
        fmt: 셀에 표시할 값의 형식
        linewidth: 셀 간격 선 두께
        palette: 색상 팔레트 이름
        title: 그래프 제목
        xlabel: x축 레이블
        ylabel: y축 레이블
        width: 캔버스 가로 픽셀
        height: 캔버스 세로 픽셀
        save_path: 이미지 저장 경로
    """


    # 그래프 초기화
    fig = None
    if ax is None:
        fig, ax = init(width=width, height=height,
                   title=title, xlabel=xlabel, ylabel=ylabel)


    # 그리드 제거
    ax.grid(False)


    # 히트맵 그리기
    sb.heatmap(data=data, annot=annot, fmt=fmt, linewidth=linewidth, cmap=palette, ax=ax, **params)


    # 그래프 표시
    if fig is not None:
        show(save_path=save_path)




def barplot(data=None, x=None, y=None, hue=None, estimator=np.mean, order=None,
            palette=None, title=None, xlabel=None, ylabel=None,
            width=1280, height=640, save_path=None,
            ax=None, **params):
    """
    막대 그래프를 그린다


    Args:
        data: 시각화할 데이터 (2차원 배열 또는 DataFrame)
        x: x축 범주 컬럼명
        y: y축 값 컬럼명
        hue: 범주 구분 컬럼명 (categorical varibales)
        estimator: 막대 높이 계산 함수 (기본값: np.mean)
        order: 정렬순서를 의미하는 연속형 자료형
        palette: 색상 팔레트 이름
        title: 그래프 제목
        xlabel: x축 레이블
        ylabel: y축 레이블
        width: 캔버스 가로 픽셀
        height: 캔버스 세로 픽셀
        save_path: 이미지 저장 경로
    """


    # 그래프 초기화
    fig = None
    if ax is None:
        fig, ax = init(width=width, height=height,
                   title=title, xlabel=xlabel, ylabel=ylabel)


    # 범주축과 hue가 겹치는 경우 막대가 쪼개지지 않도록 처리
    hue, dodge, legend = _resolve_hue(x if x is not None else y, hue=hue, palette=palette)


    # barplot
    sb.barplot(data=data, x=x, y=y, hue=hue, estimator=estimator,
               order=order, palette=palette, dodge=dodge, legend=legend, ax=ax, **params)


    # 그래프 표시
    if fig is not None:
        show(save_path=save_path)




def countplot(data=None, x=None, y=None, hue=None, order=None,
            palette=None, title=None, xlabel=None, ylabel=None,
            width=1280, height=640, save_path=None,
            ax=None, **params):
    """
    빈도그래프를 그린다


    Args:
        data: 시각화할 데이터 (2차원 배열 또는 DataFrame)
        x: x축 범주 컬럼명
        y: y축 값 컬럼명
        hue: 범주 구분 컬럼명 (categorical varibales)
        order: 정렬순서를 의미하는 연속형 자료형
        palette: 색상 팔레트 이름
        title: 그래프 제목
        xlabel: x축 레이블
        ylabel: y축 레이블
        width: 캔버스 가로 픽셀
        height: 캔버스 세로 픽셀
        save_path: 이미지 저장 경로
    """
    # 그래프 초기화
    fig = None
    if ax is None:
        fig, ax = init(width=width, height=height,
                   title=title, xlabel=xlabel, ylabel=ylabel)


    # 범주축과 hue가 겹치는 경우 막대가 쪼개지지 않도록 처리
    hue, dodge, legend = _resolve_hue(x if x is not None else y, hue=hue, palette=palette)


    # 빈도 그래프 그리기
    sb.countplot(data=data, x=x, y=y, hue=hue, order=order,
                 palette=palette, dodge=dodge, legend=legend, ax=ax, **params)


    # 그래프 표시
    if fig is not None:
        show(save_path=save_path)




def pieplot(x, labels, autopct="%.1f%%", startangle=90, counterclock=False,
            explode=None, donutchart=False,
            wedge_width=0.7, wedge_color="#ffffff", wedge_linewidth=3,
            palette=None, title=None, xlabel=None, ylabel=None,
            width=1280, height=640, save_path=None,
            ax=None, **params):
    """
    pieplot or donutplot을 그린다


    Args:
        x: x축 범주 컬럼명
        labels: 파이 조각에 대한 라벨
        autopct: 퍼센트 표시 형식
        startangle: 시작 각도
        counterclock: 시계 반대 방향으로 그릴지 여부
        explode: 조각 간격            
        donutchart: 도넛 차트 여부
        wedge_width: 도넛 차트일 때 도넛 조각 크기 (값이 클수록 도넛 조각이 두꺼워지고, 값이 작을수록 가운데 구멍이 커짐)
        wedge_color: 도넛 차트일 때 조각 사이 경계선 색상
        wedge_linewidth: 도넛 차트일 때 조각 사이 경계선 굵기
        palette: 색상 팔레트 이름
        title: 그래프 제목
        xlabel: x축 레이블
        ylabel: y축 레이블
        width: 캔버스 가로 픽셀
        height: 캔버스 세로 픽셀
        save_path: 이미지 저장 경로
    """
    # 그래프 초기화
    fig = None
    if ax is None:
        fig, ax = init(width=width, height=height, title=title,
                   xlabel=xlabel, ylabel=ylabel)


    # 색상값을 팔레트로부터 추출
    color_list = None
    if palette:
        color_list = sb.color_palette(palette, n_colors=len(labels))


    # 도넛 그래프 그리기 옵션 생성
    wedgeprops = None
    if donutchart:
        wedgeprops={'width': wedge_width, 'edgecolor': wedge_color, 'linewidth': wedge_linewidth}


    # 파이 그래프 그리기
    ax.pie(x, labels=labels, autopct=autopct, startangle=startangle,
           counterclock=counterclock, explode=explode,
           colors=color_list, wedgeprops=wedgeprops, **params)


    # 그래프 표시
    if fig is not None:
        show(save_path=save_path)




from pandas import pivot_table


def stackplot(data, x, y, hue, aggfunc=np.sum, orient='v', ratio=False,
              text=True, text_color='#ffffff', text_fontsize=12,
              text_format=None,
              palette=None, title=None, xlabel=None, ylabel=None,
              width=1280, height=640, save_path=None,
              ax=None, **params):
    """
    누적 막대그래프를 그린다


    Args:
        data: 시각화할 데이터 (2차원 배열 또는 DataFrame)
        x: x축 범주 컬럼명
        y: y축 값 컬럼명
        hue: 범주 구분 컬럼명 (categorical varibales)
        aggfunc: 누적할 값 계산 함수 (기본값: np.sum)
        orient: 막대 방향 ('v' / 'h')
        ratio: 누적값을 비율로 표시할지 여부
        text: 누적값 텍스트 표시 여부
        text_color: 누적값 텍스트 색상
        text_fontsize: 누적값 텍스트 폰트 크기
        text_format: 누적값 텍스트 포맷
        palette: 색상 팔레트 이름
        title: 그래프 제목
        xlabel: x축 레이블
        ylabel: y축 레이블
        width: 캔버스 가로 픽셀
        height: 캔버스 세로 픽셀
        save_path: 이미지 저장 경로
    """
    # 그래프 초기화
    fig = None
    if ax is None:
        fig, ax = init(width=width, height=height, title=title, xlabel=xlabel, ylabel=ylabel)


    # 데이터 피벗팅 (fill_value=0 -> 결측치를 0으로 채움) 후 인덱스를 문자열 카테고리로 변환
    df = pivot_table(data=data, index=x, values=y, columns=hue, aggfunc=aggfunc,
                     fill_value=0, observed=True)
    df.index = df.index.astype('str').astype('category')


    # 누적값을 비율로 변환하는 경우
    ## 1. ratio가 있/없 -> textformat이 없다면 text 지정하고, 비율 구하기
    if ratio:
        if text_format is None:
            text_format = "{:.1f}%"
        df['sum'] = df.sum(axis=1)


        for col in df.columns:
            df[col] = df[col] / df['sum'] * 100


        df.drop(columns='sum', inplace=True)


        if orient == 'v':
            ax.set_ylim(0, 100)
        else:
            ax.set_xlim(0, 100)
    # 2. ratio가 없 -> textformat이 없다면 text 지정만
    else:
        if text_format is None:
            text_format = "{:.1f}%"


    # 텍스트 포맷이 없다면 강제 지정
    if text_format is None:
        text_format = "{:.1f}"
   
    # 색상값 생성하기
    color_list = None
    if palette is not None:
        color_list = sb.color_palette(palette, n_colors=len(df.columns))


    # 피벗테이블의 각 열에 대해 누적 막대그래프 그리기
    for i, col in enumerate(df.columns):
        color = None


        if color_list is not None:   # palette 지정 했으면
            color = color_list[i]    # 인덱스에 맞게 색상을 지정하자


        if orient == 'v':       # 그래프가 세로방향이면
            ax.bar(df.index, df[col], bottom=df.iloc[:, :i].sum(axis=1), color=color, label=col)
                                             # => 행별로 i까지의 값을 다 더하기


        else:                   # 그래프가 세로 방향이면
            ax.barh(df.index, df[col], left=df.iloc[:, :i].sum(axis=1), color=color, label=col)


        # 누적값 텍스트 표시
        if text:
            for j, val in enumerate(df[col]):
                if val == 0:
                    continue


                if orient == 'v':
                    ax.text(x=j, y=df.iloc[j, :i].sum() + val / 2,
                            s=text_format.format(val), ha='center', va='center',
                            color=text_color, fontsize=text_fontsize)
                else:
                    ax.text(x=df.iloc[j, :i].sum() + val / 2, y=j,
                            s=text_format.format(val), ha='center', va='center',
                            color=text_color, fontsize=text_fontsize)
    # 범례 표시
    ax.legend(bbox_to_anchor=(1, 1))


    # 그래프 표시
    if fig is not None:
        show(save_path=save_path)




def scatterplot(data, x, y, hue=None, marker="o", color=None, size=100,
                edgecolor="#ffffff", linewidth=1.5, alpha=1, palette=None,
                title=None, xlabel=None, ylabel=None,
                width=1280, height=640, outline=True, save_path=None,
                ax=None, **params):
    """
    산점도를 그린다


    Args:
        data: 시각화할 데이터 (2차원 배열 또는 DataFrame)
        x: x축 값 컬럼명
        y: y축 값 컬럼명
        hue: 범주 구분 컬럼명 (categorical varibales)
        marker: 마커 모양 (기본값: "o")
        color: 마커 색상 (hue가 None일 때 적용)
        size: 마커 크기 (기본값: 100)
        edgecolor: 마커 테두리 색상 (기본값: "#ffffff")
        linewidth: 마커 테두리 두께 (기본값: 1.5)
        alpha: 마커 투명도 (기본값: 1)
        palette: 색상 팔레트 이름
        title: 그래프 제목
        xlabel: x축 레이블
        ylabel: y축 레이블
        width: 캔버스 가로 픽셀
        height: 캔버스 세로 픽셀
        outline: ConvexHull로 외곽선 그릴지 여부. hue가 지정되었을 때만 작동 (default: True)
        save_path: 이미지 저장 경로        
    """
    # 그래프 초기화
    fig = None
    if ax is None:
        fig, ax = init(width=width, height=height, title=title,
                   xlabel=xlabel, ylabel=ylabel)


    # scatterplot 그리기
    sb.scatterplot(data=data, x=x, y=y,
                   hue=hue,
                   color=color,
                   palette=palette,
                   marker=marker,
                   s=size,
                   edgecolor=edgecolor,
                   linewidth=linewidth,
                   alpha=alpha,
                   ax=ax,
                   **params)


    # 외곽선 그리기
    if outline and hue is not None:
        plot_hull(data=data, x=x, y=y, hue=hue, palette=palette, ax=ax)


    # 그래프 표시
    if fig is not None:
        show(save_path=save_path)




from scipy.spatial import ConvexHull


def plot_hull(data, x, y, hue, palette, ax):
    """
    ConvexHull을 이용하여 각 군집의 외곽선을 그리는 함수


    Args:
        data: 시각화할 데이터
        x: x축 값 컬럼명
        y: y축 값 컬럼명
        hue: 범주 구분 컬럼명
        palette: 색상 팔레트 이름
        ax: ConvexHull로 외곽선을 그릴 Axes 객체
    """


    # 데이터의 군집 종류 얻기
    classes = sorted(list(data[hue].unique()))


    # 각 클래스에 대하여 반복 수행
    for i, v in enumerate(classes):
        # 현재 클래스에 해당하는 데이터 포인트 추출
        df_c = data.loc[data[hue] == v, [x, y]]


        # ConvexHull은 3개 이상의 점이 필요하므로, 데이터 포인트가 3개 미만인 경우 중단해야 함
        if len(df_c) < 3:
            continue


        hull = ConvexHull(df_c)
        points = np.append(hull.vertices, hull.vertices[0])


        # 현재 클래스에 적용될 색상값 생성
        color = sb.color_palette(palette)[i]


        # points를 index로 하는 데이터 포인트를 선과 면으로 표시
        ax.plot(df_c.iloc[points, 0], df_c.iloc[points, 1], linewidth=1, linestyle=":", color=color)
        ax.fill(df_c.iloc[points, 0], df_c.iloc[points, 1], alpha=0.2, color=color)


def lmplot(data, x, y, hue=None, palette=None, col=None, row=None,
           markers="o", scatter_edgecolor="#ffffff", scatter_linewidths=1, scatter_size=50, scatter_alpha=0.8,
           linestyle="-", linecolor=None, linewidth=2,
           title=None, xlabel=None, ylabel=None,
           width=1280, height=640, save_path=None,
           **params):
    """
    seaborn lmplot으로도 산점도 그래프와 회귀선을 시각화 한다


    Args:
        data: 시각화할 데이터 (2차원 배열 또는 DataFrame)
        x(str): 독립변수 컬럼
        y(str): 종속변수 컬럼
        hue (str|None): 범주 구분 컬럼명 (categorical varibales)
        palette (str|None): 색상 팔레트 이름
        col (str|None): 열 패싯 컬럼
        row (str|None): 행 패싯 컬럼
        marker (str|list[str]): 산점도 점 모양
        scatter_edgecolor (str|None): 산점도 점 외곽선 색상
        scatter_linewidths (float): 산점도 점 외곽선 굵기
        scatter_size (int): 산점도 점 크기
        scatter_alpha (float): 산점도 점 투명도
        linestyle (str): 회귀선 스타일
        linecolor (str|None): 회귀선 색상
        linewidth (float): 회귀선 굵기
        title (str|None): 그래프 제목
        xlabel (str|None): x축 레이블
        ylabel (str|None): y축 레이블
        width (int): 캔버스 가로 픽셀
        height (int): 캔버스 세로 픽셀
        save_path (str|None): 이미지 저장 경로. None이면 화면에 표시


    Returns:
        None      
    """
    # 1) 그래프 초기화
    w = width / 100
    h = height / 100
    my_dpi = 200


    # hue가 지정되지 않았는데 palette와 linecolor가 지정된 경우, 무의미하므로 None으로 설정
    if not hue and palette:
        palette=None
        linecolor=None


    # 2) lmplot 그리기 --> 사이즈를 지정하는 방식이 독특하다
    g = sb.lmplot(data=data, x=x, y=y,
                height=h,        # 그래프의 높이
                aspect=w/h,  # 그래프의 가로 세로 비율
                hue=hue,
                col=col, row=row,
                legend=False,         # 범례가 그래프와 겹치기 때문에 여기에서는 제거하고 나중에 수동 설정하기
                markers=markers,
                palette=palette,
                scatter_kws={
                    "edgecolor": scatter_edgecolor,
                    "linewidths": scatter_linewidths,
                    "s": scatter_size,
                    "alpha": scatter_alpha
                },
                line_kws={
                    "linestyle": linestyle,
                    "color": linecolor,
                    "linewidth": linewidth
                },
                **params)


    # 3) 그래프 설정
    g.fig.set_dpi(my_dpi)
    g.fig.set_tight_layout(True)    # 여백 제거


    if title:
        g.fig.suptitle(title, fontsize=24, fontweight=500, y=1)
   
    # 4) ax 객체 추출 --> 그래프가 2열로 분할되어 있기 때문에 ax[0]와 ax[1]에 각각 접근 (반복문 돌리기)
    for x in g.axes.flatten():
        x.grid(True, alpha=0.5)     # 개별 그래프에 격자
        x.set_axisbelow(True)       # 격자를 그래프 뒤로 이동


        if xlabel:
            x.set_xlabel(xlabel, fontsize=16, fontweight=400, labelpad=5)
        if ylabel:
            x.set_ylabel(ylabel, fontsize=16, fontweight=400, labelpad=5)


        if hue is not None:     # hue가 지정되었다면 범례 제목을 개별 그래프에 적용
            x.legend(bbox_to_anchor=(1, 1), loc='upper left')
        ## lmplot()에서 여러 그래프를 만들면 ax[0], ax[1], ax[2]가 각각 다른 그래프 칸을 가리키게 됨
        ## 근데 지금 그래프는 col, row 따로 지정을 안 했기 때문에 유일 axes임


    # 5) 그래프 출력
    show(save_path=save_path)


def pairplot(data, x=None, y=None, hue=None, palette=None, diag_kind='kde', reg=False,
           markers="o", scatter_size=20, scatter_alpha=0.8,
           linestyle="-", linecolor=None, linewidth=1.5,
           title=None, width=1280, height=640, save_path=None, **params):
    """
    산점도 행렬 시각화


    Args:
        data: 시각화할 데이터 (2차원 배열 또는 DataFrame)
        x(str|list[str]|None): 독립변수 컬럼
        y(str|list[str]|None): 종속변수 컬럼
        hue (str|None): 범주 구분 컬럼명 (categorical varibales)
        palette (str|None): 팔레트 이름
        diag_kind (str): 대각선에 표시할 그래프 종류. 'hist' 또는 'kde'
        reg (bool): 회귀선 표시 여부
        marker (str|list[str]): 산점도 점 모양
        scatter_size (int): 산점도 점 크기
        scatter_alpha (float): 산점도 점 투명도
        linestyle (str): 회귀선 스타일
        linecolor (str|None): 회귀선 색상
        linewidth (float): 회귀선 굵기
        title (str|None): 그래프 제목
        width (int): 캔버스 가로 픽셀
        height (int): 캔버스 세로 픽셀
        save_path (str|None): 이미지 저장 경로. None이면 화면에 표시        
    """
    # 1) 그래프 초기화
    figsize = (width/100, height/100)


    # hue가 지정되지 않았는데 palette와 linecolor가 지정된 경우, 무의미하므로 None으로 설정
    if not hue and palette:
        palette=None


    # 회귀선의 표시 여부에 따라서 plot_kws 분기
    if reg:
        plot_kws = {
            "scatter_kws":{"s": scatter_size, "alpha": scatter_alpha},
            "line_kws":{"color": linecolor, "linewidth": linewidth, "linestyle": linestyle}
        }
    else:
        plot_kws = {"s": scatter_size, "alpha": scatter_alpha}


    # 2) Pair Plot 그리기
    g = sb.pairplot(data=data, hue=hue, markers=markers, palette=palette,
                    kind='reg' if reg else "scatter",
                    diag_kind=diag_kind, plot_kws=plot_kws, **params)
   
    g.fig.set_dpi(200)
    g.fig.set_figwidth(figsize[0])
    g.fig.set_figheight(figsize[1])


    # 제목 추가
    if title:
        g.fig.suptitle(title, fontsize=24, fontweight="bold")


    # 3) 개별 그래프 설정
    for ax in g.axes.flatten():
        ax.set_axisbelow(True)
        ax.grid(True, alpha=0.5)


    # 4) 출력
    show(save_path=save_path)







