import numpy as np
from IPython.display import display
from pandas import to_datetime, DataFrame, Series, ExcelWriter

# cast type function
def set_type(data, as_int=[], as_float=[], as_str=[], as_category=[], as_datetime=[]):
    """
    DataFrame의 컬럼 타입을 변경하고 
    변경된 df의 정보를 출력하는 함수

    Args:
        data (DataFrame): 타입을 변경할 DataFrame
        as_int (list, optional): int로 변경할 컬럼명 리스트
        as_float (list, optional): float로 변경할 컬럼명 리스트
        as_str (list, optional): str로 변경할 컬럼명 리스트
        as_category (list, optional): category로 변경할 컬럼명 리스트
        as_datetime (list, optional): datetime으로 변경할 컬럼명 리스트

    Returns:
        DataFrame: 타입이 변경된 df
    """
    df = data.copy()

    for col in as_int:
        df[col] = df[col].astype(int)
    for col in as_float:
        df[col] = df[col].astype(float)
    for col in as_str:
        df[col] = df[col].astype(str)
    for col in as_category:
        df[col] = df[col].astype('category')
    for col in as_datetime:
        df[col] = to_datetime(df[col])

    df.info()

    return df

# numerical variables - columns
def get_number_columns(data):
    """
    DataFrame에서 numerical variables의 컬럼명을 리스트로 반환하는 함수

    Args:
        data (DataFrame): 컬럼명을 추출할 df

    Returns:
        list: numerical variables의 컬럼명 리스트
    """
    return data.select_dtypes(include="number").columns.to_list()

# categorical variables - columns
def get_category_columns(data):
    """
    DataFrame에서 categorical variables의 컬럼명을 리스트로 반환하는 함수

    Args:
        data (DataFrame): 컬럼명을 추출할 df

    Returns:
        list: categorical variables의 컬럼명 리스트
    """
    return data.select_dtypes(include="category").columns.to_list()

# ckeck duplicated rows
def check_duplicates(data, drop=True):
    """
    DataFrame에서 행 단위 중복을 검사하고, 중복된 행을 제거하는 함수

    Args:
        data (pd.DataFrame): 중복을 검사할 df
        drop (bool, optional): 중복된 행을 제거할지 여부 (default: True)

    Returns:
        DataFrame: 중복이 제거된 df
    """
    df = data.copy()
    duplicated_rows = df.duplicated()
    num_duplicates = duplicated_rows.sum()
    print(f"Number of duplicated rows: {num_duplicates}")

    # drop=True이면 중복된 행 제거
    if drop: 
        df = df.drop_duplicates()
        print("Duplicated rows have been removed.")

    return df

# ckeck missing values
def check_missing_values(data):
    """
    DataFrame에서 컬럼별 결측치를 개수와 비율을 계산하여 DataFrame으로 반환하는 함수

    Args:
        data (pd.DataFrame): 결측치를 점검할 df

    Returns:
        DataFrame: 컬럼별 결측치 개수와 비율이 포함된 df
    """
    na_count = data.isna().sum()
    na_ratio = (na_count / len(data)) * 100

    return DataFrame({
        "Missing Count": na_count,
        "Missing Ratio (%)": na_ratio
    })

# categorical variables - value counts
def categorical_summary(data, columns=None, value_counts=True, save_path=None):
    """
    DataFrame의 categorical variables의 컬럼에 대한 요약 통계를 반환하는 함수

    Args:
        data (pd.DataFrame): 요약 통계를 출력할 df
        columns (list, optional): 요약 통계를 출력할 categorical 컬럼명 리스트
        value_counts (bool, optional): 각 categorical 컬럼의 value_count()를 출력할지 여부 (default: True)
        save_path (str, optional): 요약 통계 결과를 csv 파일로 저장할 경로 (default: None, 저장하지 않음)

    Returns:
        DataFrame: categorical variables의 요약 통계가 포함된 df
    """
    if columns is None:
        columns = get_category_columns(data)

    df = data[columns].copy()
    desc_df = df.describe(include="category")

    if save_path:
        desc_df.to_excel(save_path, sheet_name="Summary", index=True)

    if value_counts: 
        for col in columns:
            cdf = DataFrame(df[col].value_counts()) # 해당 컬럼의 값의 수를 세고, 그걸 표(DataFrame)으로 만들어서 cdf에 저장
            cdf.index.name = col                    # cdf의 인덱스를 해당 컬럼명으로 설정
            cdf.sort_index(inplace=True)            # 범주 값의 순서대로 정렬 ex) 남 -> 여, 1 -> 2 -> 3, A -> B -> C
            display(cdf)

            if save_path:
                with ExcelWriter(save_path, mode='a') as excel_writer:
                    cdf.to_excel(excel_writer, sheet_name=col, index=True)

    return desc_df

# numerical variables - descriptive statistics
def numerical_summary(data, columns=None, save_path=None):
    """
    DataFrame의 numerical variables의 컬럼에 대한 요약 통계를 반환하는 함수

    Args:
        data (pd.DataFrame): 요약 통계를 출력할 df
        columns (list, optional): 요약 통계를 출력할 numerical 컬럼명 리스트
        save_path (str, optional): 요약 통계 결과를 csv 파일로 저장할 경로 (default: None, 저장하지 않음)

    Returns:
        DataFrame: numerical variables의 요약 통계가 포함된 df
    """
    # 1. columns가 None이면 numerical variables의 컬럼명을 가져온다
    if columns is None: 
        columns = get_number_columns(data)

    desc_df = data[columns].describe().T  # transpose를 해야 각 통계량(mean, 50%, std 등)이 컬럼으로 변환됨

    # 2. central tendency(중심 결향)
    desc_df["rel_diff"] = abs(desc_df["mean"] - desc_df["50%"]) / desc_df["50%"]

    conditions = [(desc_df["rel_diff"] < 0.1), (desc_df["rel_diff"] < 0.5)]
    choices = ["similar", "diff"]
    desc_df["rel_diff_flag"] = np.select(conditions, choices, default="large diff")

    # 3. iqr, bounds
    desc_df["IQR"] = desc_df["75%"] - desc_df["25%"]
    desc_df["lower_bound"] = desc_df["25%"] - 1.5 * desc_df["IQR"]
    desc_df["upper_bound"] = desc_df["75%"] + 1.5 * desc_df["IQR"]

    # 4. outliers
    desc_df["upper_outliers"] = (data[columns] > desc_df["upper_bound"]).sum()
    desc_df["upper_outliers_ratio(%)"] = (desc_df["upper_outliers"] / data[columns].shape[0]) * 100

    desc_df["lower_outliers"] = (data[columns] < desc_df["lower_bound"]).sum()
    desc_df["lower_outliers_ratio(%)"] = (desc_df["lower_outliers"] / data[columns].shape[0]) * 100

    desc_df["outliers"] = desc_df["upper_outliers"] + desc_df["lower_outliers"]
    desc_df["outliers_ratio(%)"] = (desc_df["outliers"] / data[columns].shape[0]) * 100

    # 5. skewness
    df = data[columns].copy()

    desc_df["skew"] = df.skew()

    conditions_skew = [(desc_df["skew"] < -0.5), (desc_df["skew"] > 0.5)]
    choices_skew = ["left tail", "right tail"]
    desc_df["skew_interpret"] = np.select(conditions_skew, choices_skew, default="symmetric")

    # 6. kurtosis
    desc_df["kurt"] = df.kurt()

    conditions_kurt = [(desc_df["kurt"] < 0), (desc_df["kurt"] > 0)]
    choices_kurt = ["platykurtic", "leptokurtic"]
    desc_df["kurt_interpret"] = np.select(conditions_kurt, choices_kurt, default="mesokurtic")

    # 7. log transformation - necessity
    def judge_log_transform(skew, kurt, minv):
        right = skew >= 1 or (skew > 0.5 and kurt > 0)
        left = skew <= -1 or (skew < -0.5 and kurt > 0)

        if right: 
            if minv > 0:    return "log"
            if minv == 0:   return "log1p"
            return "none"
        if left:
            return "reverse log1p"
        return "none"

    # judge log transformation
    desc_df["log_need"] = desc_df.apply(lambda row: judge_log_transform(row["skew"], row["kurt"], row["min"]), axis=1)

    # save descriptive statistic dataframe
    if save_path:
        desc_df.to_excel(save_path, index=True)

    # return 
    return desc_df